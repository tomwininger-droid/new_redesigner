from flask import Flask, render_template, jsonify, send_from_directory, request
import base64
import json
import mimetypes
import os
import re
import threading
import time
import urllib.request
import uuid
from app import graph, load_github_skills
from nodes import safe_invoke
from openai import OpenAI
from werkzeug.utils import secure_filename

app = Flask(__name__, static_folder='.', template_folder='.')

PROSPECTS_FILE = 'prospects.json'
CANCELLED_TASKS = set()
EDITOR_IMAGE_DIR = 'editor_images'
ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg'}

SECTION_REGEN_SYSTEM = "You are a senior frontend engineer and art director. Output raw HTML only."
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def strip_code_fences(content):
    content = (content or "").strip()
    if "```html" in content:
        content = content.split("```html", 1)[1].split("```", 1)[0]
    elif "```" in content:
        content = content.split("```", 1)[1].split("```", 1)[0]
    return content.strip()


def extract_single_section(content):
    content = strip_code_fences(content)
    matches = re.findall(r"<section\b[\s\S]*?</section>", content, flags=re.IGNORECASE)
    if len(matches) > 1:
        raise ValueError("Model returned multiple sections")
    if len(matches) == 1:
        return matches[0].strip()
    return content


def preserve_section_id(section_html, section_id):
    if not section_id:
        return section_html
    opening_match = re.match(r"<section\b[^>]*>", section_html, flags=re.IGNORECASE)
    if not opening_match:
        return section_html
    opening = opening_match.group(0)
    escaped_id = section_id.replace('"', '&quot;')
    if re.search(r"\sid\s*=", opening, flags=re.IGNORECASE):
        new_opening = re.sub(r"\sid\s*=\s*(['\"])[\s\S]*?\1", f' id="{escaped_id}"', opening, count=1, flags=re.IGNORECASE)
    else:
        new_opening = opening[:-1] + f' id="{escaped_id}">'
    return new_opening + section_html[opening_match.end():]


def sanitize_generated_section(section_html):
    section_html = re.sub(r"<script\b[\s\S]*?</script>", "", section_html, flags=re.IGNORECASE)
    section_html = re.sub(r"<style\b[\s\S]*?</style>", "", section_html, flags=re.IGNORECASE)
    section_html = re.sub(r"<link\b[^>]*>", "", section_html, flags=re.IGNORECASE)
    return section_html.strip()


def first_heading_signature(section_html):
    match = re.search(r"<(h[1-3])\b([^>]*)>[\s\S]*?</\1>", section_html, flags=re.IGNORECASE)
    if not match:
        return "No h1/h2/h3 heading found in the current section."
    tag = match.group(1).lower()
    attrs = match.group(2).strip()
    text = re.sub(r"<[^>]+>", "", match.group(0)).strip()
    return f"First heading: <{tag} {attrs}> with text `{text[:120]}`"


def preserve_primary_heading_attributes(generated_html, source_html):
    source_match = re.search(r"<(h[1-3])\b([^>]*)>([\s\S]*?)</\1>", source_html, flags=re.IGNORECASE)
    generated_match = re.search(r"<(h[1-3])\b[^>]*>([\s\S]*?)</\1>", generated_html, flags=re.IGNORECASE)
    if not source_match or not generated_match:
        return generated_html

    source_tag = source_match.group(1).lower()
    source_attrs = source_match.group(2)
    generated_inner = generated_match.group(2)
    replacement = f"<{source_tag}{source_attrs}>{generated_inner}</{source_tag}>"
    return generated_html[:generated_match.start()] + replacement + generated_html[generated_match.end():]


def section_by_id_pattern(section_id):
    return re.compile(
        r'<section\b(?=[^>]*\sid\s*=\s*([\'"])' + re.escape(section_id) + r'\1)[^>]*>[\s\S]*?</section>',
        flags=re.IGNORECASE
    )


def generate_section_id(instruction):
    words = re.findall(r"[a-zA-Z0-9]+", instruction.lower())[:4]
    slug = "-".join(words) or "section"
    return f"generated-{slug}-{int(time.time())}-{uuid.uuid4().hex[:6]}"


def apply_section_visibility(section_html, hidden):
    opening_match = re.match(r"<section\b[^>]*>", section_html, flags=re.IGNORECASE)
    if not opening_match:
        return section_html

    opening = opening_match.group(0)
    rest = section_html[opening_match.end():]

    opening = re.sub(r"\sdata-editor-hidden\s*=\s*(['\"])[\s\S]*?\1", "", opening, flags=re.IGNORECASE)
    opening = re.sub(r"\shidden\b", "", opening, flags=re.IGNORECASE)

    style_match = re.search(r"\sstyle\s*=\s*(['\"])([\s\S]*?)\1", opening, flags=re.IGNORECASE)
    if style_match:
        quote = style_match.group(1)
        style_value = style_match.group(2)
        style_value = re.sub(r"(^|;)\s*display\s*:\s*none\s*!important\s*;?", ";", style_value, flags=re.IGNORECASE)
        style_value = re.sub(r"(^|;)\s*display\s*:\s*none\s*;?", ";", style_value, flags=re.IGNORECASE)
        style_value = "; ".join(part.strip() for part in style_value.split(";") if part.strip())
        if hidden:
            style_value = f"{style_value}; display: none !important" if style_value else "display: none !important"
        if style_value:
            opening = opening[:style_match.start()] + f' style={quote}{style_value}{quote}' + opening[style_match.end():]
        else:
            opening = opening[:style_match.start()] + opening[style_match.end():]
    elif hidden:
        opening = opening[:-1] + ' style="display: none !important">'

    if hidden:
        opening = opening[:-1] + ' data-editor-hidden="true">'

    return opening + rest


def is_allowed_image_filename(filename):
    return os.path.splitext(filename.lower())[1] in ALLOWED_IMAGE_EXTENSIONS


def save_editor_image_bytes(image_bytes, extension='.png'):
    os.makedirs(EDITOR_IMAGE_DIR, exist_ok=True)
    if not extension.startswith('.'):
        extension = f'.{extension}'
    filename = f"{int(time.time())}_{uuid.uuid4().hex[:10]}{extension.lower()}"
    path = os.path.join(EDITOR_IMAGE_DIR, filename)
    with open(path, 'wb') as f:
        f.write(image_bytes)
    return f"/{path}"


def generate_openai_image(prompt):
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to your environment to generate ChatGPT images.")

    model = os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1")
    size = os.getenv("OPENAI_IMAGE_SIZE", "1024x1024")
    quality = os.getenv("OPENAI_IMAGE_QUALITY", "auto")
    response = openai_client.images.generate(
        model=model,
        prompt=prompt,
        size=size,
        quality=quality,
        n=1,
    )

    image = response.data[0]
    if getattr(image, "b64_json", None):
        return save_editor_image_bytes(base64.b64decode(image.b64_json), ".png")

    image_url = getattr(image, "url", None)
    if image_url:
        with urllib.request.urlopen(image_url, timeout=180) as remote:
            content_type = remote.headers.get("Content-Type", "image/png").split(";")[0]
            extension = mimetypes.guess_extension(content_type) or ".png"
            return save_editor_image_bytes(remote.read(), extension)

    raise RuntimeError("OpenAI image generation did not return image data.")


@app.after_request
def add_dev_cors_headers(response):
    response.headers.setdefault("Access-Control-Allow-Origin", "*")
    response.headers.setdefault("Access-Control-Allow-Headers", "Content-Type")
    response.headers.setdefault("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
    return response

@app.route('/')
def index():
    return send_from_directory('.', 'internal_agency.html')

@app.route('/internal_agency')
def internal_agency():
    return send_from_directory('.', 'internal_agency.html')

@app.route('/api/prospects', methods=['GET', 'POST'])
def handle_prospects():
    if request.method == 'GET':
        if not os.path.exists(PROSPECTS_FILE):
            return jsonify([])
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            return jsonify(json.load(f))
    
    elif request.method == 'POST':
        new_data = request.json
        urls = new_data.get('urls', [])
        reference_urls = new_data.get('reference_urls', [])
        if isinstance(reference_urls, str):
            reference_urls = [u.strip() for u in reference_urls.replace(',', '\n').splitlines() if u.strip()]
        
        if not urls:
            return jsonify({"error": "No URLs provided"}), 400
            
        prospects = []
        if os.path.exists(PROSPECTS_FILE):
            with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
                prospects = json.load(f)
        
        from urllib.parse import urlparse
        import datetime

        added_count = 0
        for url in urls:
            if not url.strip(): continue
            
            # Basic validation/cleanup
            clean_url = url.strip().rstrip('/')
            if not clean_url.startswith('http'):
                clean_url = 'https://' + clean_url
            
            parsed = urlparse(clean_url)
            domain = parsed.netloc.replace("www.", "")
            
            # Check if already exists
            existing_index = next((i for i, p in enumerate(prospects) if p['url'] == clean_url), -1)
            
            if existing_index != -1:
                # Move to top and RESET status to pending
                prospect = prospects.pop(existing_index)
                prospect['timestamp'] = datetime.datetime.now().isoformat()
                prospect['status'] = 'pending'
                prospect['problems'] = 'Pending re-analysis...'
                prospect['current_step'] = 'Starting'
                prospect['progress_percentage'] = 0
                if reference_urls:
                    prospect['reference_urls'] = reference_urls
                prospects.insert(0, prospect)
                added_count += 1
                continue
                
            new_prospect = {
                "id": domain or clean_url,
                "url": clean_url,
                "timestamp": datetime.datetime.now().isoformat(),
                "status": "pending",
                "screenshot": "https://via.placeholder.com/400x300?text=Pending+Crawl",
                "problems": "Pending analysis...",
                "full_audit": "Pending...",
                "full_brief": "Pending...",
                "brand_identity": "Pending...",
                "reference_urls": reference_urls
            }
            prospects.insert(0, new_prospect)
            added_count += 1
            
        with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(prospects, f, indent=4, ensure_ascii=False)
            
        return jsonify({"message": f"Added {added_count} prospects", "count": added_count})

@app.route('/api/prospects/redesign', methods=['POST'])
def redesign_prospect():
    data = request.json
    prospect_id = data.get('id')
    tweak_mode = data.get('tweak_mode', 'full') # Default to 'full' redesign
    tweak_instruction = data.get('tweak_instruction', '')
    reference_urls = data.get('reference_urls', [])
    if isinstance(reference_urls, str):
        reference_urls = [u.strip() for u in reference_urls.replace(',', '\n').splitlines() if u.strip()]
    
    if not prospect_id:
        return jsonify({"error": "No ID provided"}), 400
        
    # Find the prospect
    prospects = []
    if os.path.exists(PROSPECTS_FILE):
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            prospects = json.load(f)
            
    prospect = next((p for p in prospects if p['id'] == prospect_id), None)
    if not prospect:
        return jsonify({"error": "Prospect not found"}), 404
        
    # Update status to processing
    prospect['status'] = 'processing'
    prospect['progress_percentage'] = 5
    with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)
        
    # Start redesign in a separate thread
    def run_agent_task(p_url, t_mode, t_instruction, refs):
        print(f"🧵 Starting background task for {p_url} | Mode: {t_mode} | Instruction: {t_instruction}")
        
        # Load existing assets if tweaking to maintain continuity
        existing_code = ""
        redesign_file = prospect.get('redesign_file', '')
        if redesign_file and os.path.exists(redesign_file):
            try:
                with open(redesign_file, 'r', encoding='utf-8') as f:
                    existing_code = f.read()
            except Exception as e:
                print(f"⚠️ Error reading existing redesign file: {e}")
                
        inputs = {
            "target_url": p_url,
            "redesign_url": "",
            "available_skills": load_github_skills(),
            "messages": [],
            "scraped_content": "", # Scraper will fetch or use cache in state
            "creative_brief": prospect.get('full_brief', ''),
            "generated_code": existing_code,
            "generated_images": [],
            "video_path": prospect.get('video_path', ''),
            "email_draft": prospect.get('email_draft', ''),
            "current_style_guide": prospect.get('current_style_guide', ''),
            "redesign_file": redesign_file,
            "cms": prospect.get('cms', ''),
            "screenshot_url": prospect.get('screenshot', ''),
            "critic_feedback": None,
            "retry_count": 0,
            "tweak_mode": t_mode,
            "tweak_instruction": t_instruction,
            "reference_urls": refs or prospect.get('reference_urls', []),
            "designer_brain": prospect.get('designer_brain', ''),
            "designer_brain_file": prospect.get('designer_brain_file', '')
        }
        
        # If we have existing creative brief and style guide, and are only tweaking style/sections,
        # we can skip the scraper/analyzer/copywriter nodes and go straight to designer!
        if t_mode in ['local_sections', 'global_styles'] and existing_code:
            steps = ["designer", "critic", "writer", "recording", "spreadsheet"]
        else:
            steps = ["scraper", "analyzer", "designer_brain", "copywriter", "designer", "critic", "writer", "recording", "spreadsheet"]
        
        try:
            # Run the full graph
            for output in graph.stream(inputs):
                # Check for cancellation request
                if p_url in CANCELLED_TASKS:
                    print(f"🛑 Task cancellation detected for {p_url}")
                    try:
                        CANCELLED_TASKS.remove(p_url)
                    except KeyError:
                        pass
                    
                    if os.path.exists(PROSPECTS_FILE):
                        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
                            prospects_list = json.load(f)
                        for p in prospects_list:
                            if p['url'] == p_url:
                                p['status'] = 'open'
                                p['current_step'] = 'Cancelled'
                                p['progress_percentage'] = 0
                        with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
                            json.dump(prospects_list, f, indent=4, ensure_ascii=False)
                    return

                # LangGraph output can have multiple keys or internal keys
                node_name = list(output.keys())[0]
                print(f"✅ Node '{node_name}' finished.")
                
                # Update progress in file
                if os.path.exists(PROSPECTS_FILE):
                    with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
                        prospects_list = json.load(f)
                    
                    found = False
                    for p in prospects_list:
                        if p['url'] == p_url:
                            # Robust index finding
                            if node_name in steps:
                                step_index = steps.index(node_name) + 1
                            elif node_name == "__metadata__":
                                continue # Skip metadata updates
                            else:
                                # Default to whatever we were at or a fallback
                                step_index = 0
                            
                            p['current_step'] = node_name
                            if step_index > 0:
                                p['progress_percentage'] = int((step_index / len(steps)) * 100)
                            
                            p['status'] = 'processing'
                            found = True
                            break
                    
                    if found:
                        with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
                            json.dump(prospects_list, f, indent=4, ensure_ascii=False)
                            
            print(f"🏁 Redesign workflow complete for {p_url}")
            
            # Final update to status
            if os.path.exists(PROSPECTS_FILE):
                with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
                    prospects_list = json.load(f)
                for p in prospects_list:
                    if p['url'] == p_url:
                        p['status'] = 'open'
                        p['progress_percentage'] = 100
                with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
                    json.dump(prospects_list, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error in background task: {e}")
            # Reset status on failure
            if os.path.exists(PROSPECTS_FILE):
                with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
                    prospects_list = json.load(f)
                for p in prospects_list:
                    if p['url'] == p_url:
                        p['status'] = 'error'
                        p['error_message'] = str(e)
                with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
                    json.dump(prospects_list, f, indent=4, ensure_ascii=False)

    thread = threading.Thread(target=run_agent_task, args=(prospect['url'], tweak_mode, tweak_instruction, reference_urls))
    thread.start()
    
    return jsonify({"message": "Redesign process started", "status": "processing"})

@app.route('/api/prospects/update_status', methods=['POST'])
def update_prospect_status():
    data = request.json
    prospect_id = data.get('id')
    new_status = data.get('status')
    
    if not prospect_id or not new_status:
        return jsonify({"error": "ID and status are required"}), 400
        
    prospects = []
    if os.path.exists(PROSPECTS_FILE):
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            prospects = json.load(f)
            
    found = False
    for p in prospects:
        if p['id'] == prospect_id:
            p['status'] = new_status
            found = True
            break
            
    if not found:
        return jsonify({"error": "Prospect not found"}), 404
        
    with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)
        
    return jsonify({"message": "Status updated successfully"})


@app.route('/api/prospects/toggle_favorite', methods=['POST'])
def toggle_prospect_favorite():
    data = request.json
    prospect_id = data.get('id')
    
    if not prospect_id:
        return jsonify({"error": "ID is required"}), 400
        
    prospects = []
    if os.path.exists(PROSPECTS_FILE):
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            prospects = json.load(f)
            
    found = False
    new_fav_state = False
    for p in prospects:
        if p['id'] == prospect_id:
            p['favorite'] = not p.get('favorite', False)
            new_fav_state = p['favorite']
            found = True
            break
            
    if not found:
        return jsonify({"error": "Prospect not found"}), 404
        
    with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)
        
    return jsonify({"message": "Favorite toggled successfully", "favorite": new_fav_state})


@app.route('/api/prospects/cancel', methods=['POST'])
def cancel_prospect_task():
    data = request.json
    prospect_id = data.get('id')
    if not prospect_id:
        return jsonify({"error": "ID is required"}), 400
        
    prospects = []
    if os.path.exists(PROSPECTS_FILE):
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            prospects = json.load(f)
            
    prospect = next((p for p in prospects if p['id'] == prospect_id), None)
    if not prospect:
        return jsonify({"error": "Prospect not found"}), 404
        
    p_url = prospect['url']
    CANCELLED_TASKS.add(p_url)
    print(f"🛑 Cancellation registered for {p_url}")
    
    # Fast feedback: set status to 'open' and current step immediately
    prospect['status'] = 'open'
    prospect['current_step'] = 'Cancelling'
    prospect['progress_percentage'] = 0
    
    with open(PROSPECTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)
        
    return jsonify({"message": "Cancellation registered successfully"})


@app.route('/api/save_html', methods=['POST'])
def save_html():
    data = request.json
    filename = data.get('filename')
    content = data.get('content')
    
    if not filename or not content:
        return jsonify({"error": "Filename and content required"}), 400
    
    # Security: Ensure filename is just a filename in the current directory
    filename = os.path.basename(filename)
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return jsonify({"message": "File saved successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/save_section', methods=['POST'])
def save_section():
    data = request.json or {}
    filename = os.path.basename(data.get('filename') or '')
    section_id = (data.get('section_id') or '').strip()
    section_html = (data.get('section_html') or '').strip()

    if not filename or not section_id or not section_html:
        return jsonify({"error": "filename, section_id and section_html are required"}), 400
    if not os.path.exists(filename):
        return jsonify({"error": "Source HTML file not found"}), 404

    section_html = preserve_section_id(sanitize_generated_section(extract_single_section(section_html)), section_id)
    pattern = section_by_id_pattern(section_id)

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    matches = list(pattern.finditer(content))
    if len(matches) != 1:
        return jsonify({"error": f"Expected one source section with id '{section_id}', found {len(matches)}"}), 409

    updated = content[:matches[0].start()] + section_html + content[matches[0].end():]
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(updated)

    return jsonify({"message": "Section saved successfully", "section_id": section_id})


@app.route('/api/insert_section', methods=['POST'])
def insert_section():
    data = request.json or {}
    filename = os.path.basename(data.get('filename') or '')
    anchor_section_id = (data.get('anchor_section_id') or '').strip()
    position = (data.get('position') or '').strip()
    section_id = (data.get('section_id') or '').strip()
    section_html = (data.get('section_html') or '').strip()

    if not filename or not anchor_section_id or position not in {"before", "after"} or not section_id or not section_html:
        return jsonify({"error": "filename, anchor_section_id, position, section_id and section_html are required"}), 400
    if not os.path.exists(filename):
        return jsonify({"error": "Source HTML file not found"}), 404

    section_html = preserve_section_id(sanitize_generated_section(extract_single_section(section_html)), section_id)
    if not re.match(r"^<section\b", section_html, flags=re.IGNORECASE) or "</section>" not in section_html.lower():
        return jsonify({"error": "section_html must be one complete section"}), 400

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    if list(section_by_id_pattern(section_id).finditer(content)):
        return jsonify({"error": f"Section id '{section_id}' already exists in the file"}), 409

    anchor_matches = list(section_by_id_pattern(anchor_section_id).finditer(content))
    if len(anchor_matches) != 1:
        return jsonify({"error": f"Expected one anchor section with id '{anchor_section_id}', found {len(anchor_matches)}"}), 409

    anchor = anchor_matches[0]
    insert_at = anchor.start() if position == "before" else anchor.end()
    updated = content[:insert_at] + "\n" + section_html + "\n" + content[insert_at:]
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(updated)

    return jsonify({"message": "Section inserted successfully", "section_id": section_id})


@app.route('/api/set_section_visibility', methods=['POST'])
def set_section_visibility():
    data = request.json or {}
    filename = os.path.basename(data.get('filename') or '')
    section_id = (data.get('section_id') or '').strip()
    hidden = data.get('hidden')

    if not filename or not section_id or not isinstance(hidden, bool):
        return jsonify({"error": "filename, section_id and boolean hidden are required"}), 400
    if not os.path.exists(filename):
        return jsonify({"error": "Source HTML file not found"}), 404

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    matches = list(section_by_id_pattern(section_id).finditer(content))
    if len(matches) != 1:
        return jsonify({"error": f"Expected one source section with id '{section_id}', found {len(matches)}"}), 409

    section_html = apply_section_visibility(matches[0].group(0), hidden)
    updated = content[:matches[0].start()] + section_html + content[matches[0].end():]
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(updated)

    return jsonify({"message": "Section visibility updated", "section_id": section_id, "hidden": hidden})


@app.route('/api/upload_image', methods=['POST'])
def upload_image():
    uploaded = request.files.get('image')
    if not uploaded or not uploaded.filename:
        return jsonify({"error": "image file is required"}), 400

    safe_name = secure_filename(uploaded.filename)
    if not is_allowed_image_filename(safe_name):
        return jsonify({"error": "Unsupported image file type"}), 400

    extension = os.path.splitext(safe_name)[1].lower()
    image_url = save_editor_image_bytes(uploaded.read(), extension)
    return jsonify({"image_url": image_url})


@app.route('/api/generate_image', methods=['POST'])
def generate_image():
    data = request.json or {}
    prompt = (data.get('prompt') or '').strip()
    if not prompt:
        return jsonify({"error": "prompt is required"}), 400
    try:
        return jsonify({"image_url": generate_openai_image(prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/regenerate_section', methods=['POST'])
def regenerate_section():
    data = request.json or {}
    filename = os.path.basename(data.get('filename') or '')
    section_id = (data.get('section_id') or '').strip()
    section_html = (data.get('section_html') or '').strip()
    instruction = (data.get('instruction') or '').strip()
    page_title = (data.get('page_title') or '').strip()
    page_context = (data.get('page_context') or '').strip()

    if not filename or not section_html or not instruction:
        return jsonify({"error": "filename, section_html and instruction are required"}), 400

    if filename and not os.path.exists(filename):
        return jsonify({"error": "Source HTML file not found"}), 404

    existing_page_excerpt = ""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            existing_page_excerpt = f.read()[:22000]
    except Exception:
        existing_page_excerpt = ""

    prompt = f"""
Regenerate exactly one website section.

Page title:
{page_title or filename}

Target section id:
{section_id or "no id"}

User instruction:
{instruction}

Current section HTML:
{section_html[:18000]}

Nearby page text/context:
{page_context[:5000]}

Existing full page excerpt for visual continuity:
{existing_page_excerpt}

Typography lock:
{first_heading_signature(section_html)}

Requirements:
1. Return one complete raw `<section>` element only. Do not return nav, footer, html, head, body, scripts, markdown, commentary, or multiple sections.
2. Preserve the original section id when it exists: `{section_id}`.
3. Preserve the site's language, direction, real brand content, CTA URLs, phone numbers, addresses, and image URLs unless the instruction explicitly asks to change them.
4. Match the page's existing design system, CSS variables, utility classes, motion classes, and responsive style.
5. Keep all tags closed and keep the result production-ready on mobile and desktop.
6. Do not add external dependencies or inline scripts.
7. Do not output `<style>`, `<script>`, `<link>`, global CSS selectors, body/html changes, nav changes, footer changes, or any markup outside the selected section.
8. The primary heading must keep the same tag, class list, inline style, font family, weight, line height, and responsive size as the current section's primary heading. Change only the text if requested.
"""

    try:
        generated = safe_invoke(prompt, SECTION_REGEN_SYSTEM)
        generated_section = preserve_primary_heading_attributes(
            preserve_section_id(sanitize_generated_section(extract_single_section(generated)), section_id),
            section_html
        )
        if not re.match(r"^<section\b", generated_section, flags=re.IGNORECASE) or "</section>" not in generated_section.lower():
            return jsonify({"error": "Model did not return a complete section"}), 502
        return jsonify({"section_html": generated_section})
    except ValueError as e:
        return jsonify({"error": str(e)}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/generate_new_section', methods=['POST'])
def generate_new_section():
    data = request.json or {}
    filename = os.path.basename(data.get('filename') or '')
    anchor_section_id = (data.get('anchor_section_id') or '').strip()
    position = (data.get('position') or '').strip()
    anchor_section_html = (data.get('anchor_section_html') or '').strip()
    instruction = (data.get('instruction') or '').strip()
    page_title = (data.get('page_title') or '').strip()
    page_context = (data.get('page_context') or '').strip()

    if not filename or not anchor_section_id or position not in {"before", "after"} or not anchor_section_html or not instruction:
        return jsonify({"error": "filename, anchor_section_id, position, anchor_section_html and instruction are required"}), 400
    if not os.path.exists(filename):
        return jsonify({"error": "Source HTML file not found"}), 404

    existing_page_excerpt = ""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            existing_page_excerpt = f.read()[:22000]
    except Exception:
        existing_page_excerpt = ""

    new_section_id = generate_section_id(instruction)
    prompt = f"""
Create exactly one new website section to insert {position} the anchor section.

Page title:
{page_title or filename}

New section id to use:
{new_section_id}

Anchor section id:
{anchor_section_id}

User instruction for the new section:
{instruction}

Anchor section HTML:
{anchor_section_html[:16000]}

Nearby page text/context:
{page_context[:6000]}

Existing full page excerpt for visual continuity:
{existing_page_excerpt}

Nearby typography reference:
{first_heading_signature(anchor_section_html)}

Requirements:
1. Return one complete raw `<section>` element only. Do not return nav, footer, html, head, body, scripts, markdown, commentary, or multiple sections.
2. Use this exact id on the section: `{new_section_id}`.
3. Match the page's existing design system, CSS variables, utility classes, grid rhythm, spacing, motion classes, heading scale, and responsive behavior.
4. Preserve the site's language and direction. Use real-looking content only where the instruction asks for new content.
5. Do not add external dependencies or inline scripts.
6. Do not output `<style>`, `<script>`, `<link>`, global CSS selectors, body/html changes, nav changes, footer changes, or any markup outside the new section.
7. The primary heading must use the same visual size system as neighboring sections, including class patterns, font weight, line height, and responsive heading scale.
"""

    try:
        generated = safe_invoke(prompt, SECTION_REGEN_SYSTEM)
        generated_section = preserve_primary_heading_attributes(
            preserve_section_id(sanitize_generated_section(extract_single_section(generated)), new_section_id),
            anchor_section_html
        )
        if not re.match(r"^<section\b", generated_section, flags=re.IGNORECASE) or "</section>" not in generated_section.lower():
            return jsonify({"error": "Model did not return a complete section"}), 502
        return jsonify({"section_id": new_section_id, "section_html": generated_section})
    except ValueError as e:
        return jsonify({"error": str(e)}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    print("🚀 Internal Agency Server starting at http://localhost:5001")
    app.run(debug=True, port=5001)
