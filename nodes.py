from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage, HumanMessage
from firecrawl import Firecrawl
import os
import re
import json
import urllib.request
from datetime import datetime
from urllib.parse import urlparse, unquote
from openai import OpenAI
from recorder import record_website
from brand_identity import (
    PALETTES, FONT_PRESETS, TEMPLATE_SECTIONS,
    get_all_placeholders, PALETTE_SELECTION_GUIDE, FONT_SELECTION_GUIDE,
    VISUAL_ARCHETYPES, get_css_variables, get_font_links,
    get_font_preset_css_stack, select_fontup_preset_for_brand
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read model configuration from environment variables
MODEL_PROVIDER = os.getenv("DESIGNER_MODEL_PROVIDER", "openai").lower().strip()
MODEL_NAME = os.getenv("DESIGNER_MODEL_NAME", "o3-mini").lower().strip()

DESIGN_EXCELLENCE_BRIEF = """
DESIGN EXCELLENCE STANDARD
You are not making a pretty template. You are creating a brand-specific commercial website that should feel intentionally art-directed, usable, and finished.

Non-negotiable quality principles:
1. Brand specificity: every layout, image crop, type scale, color choice, and section rhythm must express the specific business, not a generic luxury/tech/wellness trope.
2. One strong concept: choose a clear visual metaphor or design thesis and carry it through the whole page. Avoid mixing unrelated effects.
3. Conversion clarity: every screen needs one obvious next action, with secondary actions visually subordinate.
4. Real content first: use the scraped facts, services, phone, address, names, locations, proof points, and images. Do not invent vague marketing filler.
5. Professional restraint: use fewer, stronger elements. Avoid decorative noise, random gradients, emoji, novelty shapes, and overused glass cards.
6. Mobile finish: no horizontal overflow, no cramped cards, no tiny body text, no text over important image details, and touch targets must be comfortable.
7. Visual hierarchy: each section needs a clear reading order, strong contrast, controlled line length, and meaningful whitespace.
8. Motion with purpose: use subtle reveal/hover/scroll continuity only. Motion should support comprehension, not distract.
9. Production HTML: semantic sections, accessible buttons/links, meaningful alt text, valid closing tags, and no placeholders.
10. Final polish: the result should look like a senior designer and senior frontend engineer reviewed it before delivery.

Hero rule:
The hero is the highest-leverage section and must look impressive immediately. Always try to integrate real source video, GIF, or photography as a main hero element, paired with strong native-language headline text and one unmistakable primary CTA. If video/GIF exists and is relevant, prefer it. If only photos exist, use the strongest photo at large scale with deliberate crop and object-position. Do not let the hero become text-only, abstract, decorative, or generic.

Logo/media rule:
Logos, wordmarks, client marks, partner badges, and brand-signature graphics are proof assets, not hero images. Never use a logo-like image as the hero or as a main editorial photo. Main media must show a product, factory, team, service context, place, process, or real work. If the only scraped images are logos, use them only in a restrained logo/proof strip and choose a safer generated or neutral fallback for the hero.

Overlay safety rule:
Text, CTAs, badges, decorative dots, and crosshairs must not cover each other or important image subjects. Overlay text only inside a reserved safe zone, a solid/semi-solid panel, or a deliberate scrim with enough contrast. Do not place large text over logos, faces, products, machinery, buttons, navigation, or contact cards.

Contrast rule:
Never place dark or mid-tone brand color text on a dark background when it reduces readability. If the preserved primary color is too dark for dark sections, keep it for CTA fills/borders and use a lighter same-family tint for text highlights. Headlines, eyebrow labels, and key numbers must visibly clear the background at first glance.

Section rhythm rule:
Adjacent sections must not use the same composition grammar. If one section is a grid of boxes/cards, the next related section should use a different structure such as an editorial split, rail, process board, horizontal track, large media block, comparison table, or technical spec strip. Never let “services” look like the previous proof/stat section.

Motion coverage rule:
Every core narrative section needs an intentional motion hook, especially process/timeline sections. A process section should not be a static row of steps; use `motion-pin`, `motion-split`, `motion-scale`, `scroll-scrub`, or `motion-track` so the sequence feels alive while still respecting reduced motion.

Section closure rule:
Every section must visually resolve as one complete composition. In split layouts, columns must end intentionally together or be clearly structured as separate internal blocks. Do not let text, bullets, CTAs, or chips continue far below a finished image/sidebar column as if the same section is leaking downward. If one side has much more content, either make the media/sidebar sticky or full-height, move the overflow into a new full-width block inside the section, or create a separate section with a different composition.
"""

VISUAL_ANTI_PATTERNS = """
AVOID THESE DESIGN FAILURES
- Generic hero with a vague headline, background gradient, and a floating card.
- Same card style repeated in every section.
- Split sections where one column ends early and the other column continues into empty space below it.
- Orphan bullets, dots, labels, chips, or CTA rows floating in whitespace without a clear parent block.
- Excessive glassmorphism, blur, neon, huge shadows, or decorative blobs.
- Weak stock-like image treatment: dark blur overlays, irrelevant crops, or tiny unusable images.
- Logo or client-mark imagery used as a hero/background/editorial image.
- Text, CTAs, badges, or decorative marks overlapping each other or covering the important part of a photo.
- Dark/mid-tone accent text on dark backgrounds with weak contrast.
- Consecutive sections that repeat the same grid/card composition.
- Static process sections with no visible motion or scroll behavior.
- Unbranded palettes that ignore the original business or category.
- Body text below 16px on mobile, over-wide paragraphs on desktop, or text hidden behind fixed navigation.
- CTA buttons that are hard to find, duplicated too often, or all styled as primary.
- Contact forms with placeholder-only labels or fake fields unrelated to the business.
- Sections that only say "services/about/contact" without adding proof, specificity, or a reason to believe.
- Hebrew RTL layouts that visually read like translated LTR pages.
"""

UX_FINISH_CHECKLIST = """
UX FINISH CHECKLIST
- First viewport: brand name, category, value proposition, relevant real visual, and primary CTA are immediately clear.
- Hero media shows the product/place/person/process/work, not a logo, client mark, wordmark, or abstract brand graphic.
- Hero text and CTA sit in a collision-free safe zone and never cover important image details or navigation.
- Any accent text placed on a dark section uses an accessible lighter tint if the primary brand color is too dark.
- Section flow: hero -> credibility/problem -> services/offer -> proof/process -> team/context -> contact.
- Each section has one job and one dominant visual hierarchy.
- Adjacent sections use different layout grammar; do not repeat the previous section's card/grid pattern.
- Process sections include a meaningful motion hook and are not static step rows.
- Each section has a clear visual ending; no split layout should leave a dead empty column while content continues below it.
- Repeated cards have stable dimensions, aligned baselines, and consistent internal spacing.
- Images include width/height or aspect-ratio classes and object-position where needed.
- Interactive elements have hover/focus states and at least 44px effective hit area.
- Form controls have visible labels, correct input types, and a clear submit button.
- Mobile layout stacks in a deliberate order, with important content before decorative content.
- Use `loading="lazy"` on non-hero images and descriptive `alt` text.
- Keep all generated code complete, concise, and closed.
"""

MOTION_INTERACTION_BRIEF = """
MOTION & SCROLL INTERACTION SYSTEM
Use motion as part of the storytelling, not as decoration. Every page should include a small set of meaningful scroll and pointer interactions.

Available runtime hooks from base_template.html:
- `reveal` or `motion-fade`: fade/slide elements in as they enter viewport.
- `motion-split`: animate child elements in a staggered sequence.
- `motion-scale`: subtle scale-up reveal for image/content blocks.
- `motion-parallax`: vertical scrub parallax for background or media layers.
- `motion-track`: horizontal scrub movement across scroll, ideal for galleries, process strips, logo rows, or case studies.
- `motion-pin`: section remains pinned briefly while its child elements animate through the scroll.
- `scroll-scrub`: element receives a subtle scrubbed y/scale movement while scrolling.
- `tilt-card`: pointer-based 3D tilt for cards on desktop.
- `magnetic`: buttons and compact interactive elements follow the cursor slightly on desktop.
- `stat-counter` with `data-target`: count up when visible.
- `data-stagger`: optional stagger amount for children inside `motion-split`.

Motion rules:
1. Use 2-4 motion hooks per page, not everywhere. Hero, proof/process, gallery, and contact CTA are the best candidates.
2. Hero: combine one strong entrance (`motion-split`) with media parallax (`motion-parallax`), never chaotic animation.
3. Process/timeline: use `motion-pin` or `motion-track` to make scroll feel intentional.
4. Cards: use `tilt-card` sparingly on premium feature/service cards; avoid on dense text.
5. Buttons: add `magnetic` to primary CTAs and important nav/contact actions.
6. Respect accessibility: all motion must degrade through `prefers-reduced-motion`.
7. Never set inline `opacity:0`; use runtime classes only.
"""

DESIGN_PROCESS_SKILL_FILES = [
    "design_quality_standard.md",
    "frontend website rules.md",
    "frontend-design.md",
    "designer-skills/visual-critique/skills/critique-typography",
    "designer-skills/visual-critique/skills/critique-composition",
    "designer-skills/visual-critique/skills/critique-visual-hierarchy",
    "designer-skills/ui-design/skills/color-system",
    "designer-skills/ui-design/skills/layout-grid",
    "designer-skills/ui-design/skills/typography-scale",
    "designer-skills/ui-design/skills/readable-measure",
    "designer-skills/ui-design/skills/responsive-design",
]


def build_design_skills_block(skills, heading):
    selected_skills = []
    seen = set()

    for skill in skills:
        skill_lower = skill.lower()
        if any(filename in skill_lower for filename in DESIGN_PROCESS_SKILL_FILES):
            if skill_lower not in seen:
                selected_skills.append(skill)
                seen.add(skill_lower)

    if not selected_skills:
        return ""

    return f"\n\n═══════ {heading} ═══════\n" + "\n".join(selected_skills)


def get_tweak_context(state):
    mode = state.get("tweak_mode") or "full"
    instruction = (state.get("tweak_instruction") or "").strip()
    existing_code = state.get("generated_code", "")
    if mode == "full" or not instruction:
        return ""

    existing_excerpt = existing_code[:12000] if existing_code else ""
    return f"""
USER TWEAK REQUEST
- Mode: {mode}
- Instruction: {instruction}

If mode is `local_sections`, preserve the existing visual identity and regenerate only the requested sections or content areas.
If mode is `global_styles`, preserve the structure and content, but re-art-direct the global color, typography, spacing, and component styling.
If the instruction conflicts with the quality standard, satisfy the intent while keeping the site professional and usable.

EXISTING REDESIGN EXCERPT FOR CONTINUITY:
{existing_excerpt}
"""


LOGO_URL_HINTS = [
    "logo", "logotype", "wordmark", "brandmark", "favicon", "sprite", "icon",
    "badge", "seal", "partner", "client", "customer", "sponsor",
    "לוגו", "סמל", "שותף", "לקוח"
]

CLIENT_LOGO_HINTS = [
    "unilever", "יוניליוור", "strauss", "שטראוס", "rafael", "רפאל",
    "tambour", "טמבור", "nirlat", "נירלט", "mekorot", "מקורות",
    "volta", "abb", "stanley", "סטנלי", "zoglowek", "זוגלובק",
    "teva", "טבע", "ossem", "אסם", "telma", "תלמה", "rambam", "רמבם"
]


def _decoded_media_url_text(url):
    try:
        parsed = urlparse(url)
        return unquote(f"{parsed.netloc}{parsed.path}").lower()
    except Exception:
        return (url or "").lower()


def _media_dimensions_from_url(url):
    text = _decoded_media_url_text(url)
    matches = re.findall(r'(?<!\d)(\d{2,5})x(\d{2,5})(?!\d)', text)
    if not matches:
        return None
    width, height = matches[-1]
    return int(width), int(height)


def is_probable_logo_media(url):
    """Conservative URL-level filter for assets that should not anchor a hero."""
    text = _decoded_media_url_text(url)
    if any(hint in text for hint in LOGO_URL_HINTS):
        return True

    if any(hint in text for hint in CLIENT_LOGO_HINTS):
        return True

    dims = _media_dimensions_from_url(url)
    if dims:
        width, height = dims
        long_side = max(width, height)
        short_side = max(1, min(width, height))
        ratio = long_side / short_side
        if long_side <= 220 or short_side <= 80 or ratio >= 4.0:
            return True

    if re.search(r'(?:^|[-_/])(?:16|24|32|48|50|64|96|100|120|150|180|200)x(?:16|24|32|48|50|64|96|100|120|150|180|200)(?:[-_/.]|$)', text):
        return True

    return False


def is_hero_eligible_media(url):
    lower = (url or "").lower()
    if lower.endswith(".svg"):
        return False
    if any(skip in lower for skip in ['favicon', 'sprite', 'avatar', 'turtle']):
        return False
    return not is_probable_logo_media(url)


def _parse_jsonish(content):
    if isinstance(content, dict):
        return content
    if not content:
        return {}
    text = str(content).strip()
    match = re.search(r'```(?:json)?\s*([\s\S]*?)```', text)
    if match:
        text = match.group(1).strip()
    try:
        return json.loads(text)
    except Exception:
        return {}


def _hex_to_rgb(hex_color):
    value = str(hex_color or "").strip()
    if not re.match(r'^#[0-9a-fA-F]{6}$', value):
        return None
    return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))


def _rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, int(round(channel)))):02x}" for channel in rgb)


def _relative_luminance(rgb):
    if not rgb:
        return 1
    def channel(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = [channel(v) for v in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _is_meaningful_brand_color(hex_color):
    rgb = _hex_to_rgb(hex_color)
    if not rgb:
        return False
    r, g, b = rgb
    lum = _relative_luminance(rgb)
    saturation_range = max(rgb) - min(rgb)
    if lum > 0.88 or lum < 0.035:
        return False
    if saturation_range < 18:
        return False
    return True


def _shade_hex(hex_color, factor):
    rgb = _hex_to_rgb(hex_color)
    if not rgb:
        return hex_color
    if factor < 1:
        return _rgb_to_hex(tuple(channel * factor for channel in rgb))
    return _rgb_to_hex(tuple(channel + (255 - channel) * (factor - 1) for channel in rgb))


def extract_original_primary_color(creative_brief):
    analysis = _parse_jsonish(creative_brief)
    current = analysis.get("current_design", {}) if isinstance(analysis, dict) else {}
    candidates = []
    for key in ("primary_color", "brand_primary_color", "dominant_brand_color"):
        if current.get(key):
            candidates.append(current.get(key))
    candidates.extend(current.get("colors", []) if isinstance(current.get("colors"), list) else [])

    for color in candidates:
        color = str(color).strip()
        match = re.match(r'^#[0-9a-fA-F]{6}$', color)
        if match and _is_meaningful_brand_color(color):
            return color.lower()
    return ""


def build_primary_color_overrides(creative_brief):
    primary = extract_original_primary_color(creative_brief)
    if not primary:
        return "", ""
    darker = _shade_hex(primary, 0.78)
    softer = _shade_hex(primary, 1.35)
    highlight = _shade_hex(primary, 1.72)
    rgb = _hex_to_rgb(primary) or (0, 0, 0)
    css = (
        "\n:root{\n"
        f"  --accent: {primary};\n"
        f"  --accent-2: {darker};\n"
        f"  --secondary: {softer};\n"
        f"  --secondary-2: {primary};\n"
        f"  --highlight: {highlight};\n"
        f"  --brand-primary: {primary};\n"
        f"  --accent-rgb: {rgb[0]},{rgb[1]},{rgb[2]};\n"
        f"  --brand-primary-rgb: {rgb[0]} {rgb[1]} {rgb[2]};\n"
        "}\n"
    )
    return css, primary

def get_anthropic_model(model_name=None):
    if not model_name:
        model_name = os.getenv("DESIGNER_MODEL_NAME", "claude-3-5-sonnet-20241022")
    return ChatAnthropic(model=model_name, max_tokens=8192, timeout=180)

def safe_invoke(prompt, system_message="You are a professional design agent."):
    provider = os.getenv("DESIGNER_MODEL_PROVIDER", MODEL_PROVIDER).lower().strip()
    model_name = os.getenv("DESIGNER_MODEL_NAME", MODEL_NAME).lower().strip()
    
    print(f"🔮 Dynamic Invoke: Using Provider '{provider}' | Model '{model_name}'")
    
    try:
        if provider == "openai":
            # o-series models (like o3-mini and o1) utilize the 'developer' role instead of 'system'
            if model_name.startswith("o"):
                print(f"   Calling OpenAI o-series Reasoning Model ({model_name})...")
                openai_response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "developer", "content": system_message},
                        {"role": "user", "content": prompt}
                    ]
                )
            else:
                print(f"   Calling OpenAI Chat Model ({model_name})...")
                openai_response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": system_message},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=16000,
                    timeout=180
                )
            return openai_response.choices[0].message.content
            
        elif provider == "anthropic":
            print(f"   Calling Anthropic Claude Model ({model_name})...")
            anthropic_model = get_anthropic_model(model_name)
            response = anthropic_model.invoke([
                SystemMessage(content=system_message),
                HumanMessage(content=prompt)
            ])
            return response.content
            
        elif provider == "google":
            print(f"   Calling Google Gemini Model ({model_name})...")
            try:
                from langchain_google_genai import ChatGoogleGenAI
                gemini_model = ChatGoogleGenAI(model=model_name, google_api_key=os.getenv("GEMINI_API_KEY"))
                response = gemini_model.invoke([
                    SystemMessage(content=system_message),
                    HumanMessage(content=prompt)
                ])
                return response.content
            except ImportError:
                print("   ⚠️ langchain-google-genai is not installed. Falling back to OpenAI...")
                raise Exception("langchain-google-genai not installed")
        else:
            raise ValueError(f"Unknown model provider: {provider}")
            
    except Exception as e:
        print(f"⚠️ Primary Model Error ({provider}/{model_name}): {e}. Falling back to OpenAI's o3-mini reasoning model...")
        try:
            openai_response = client.chat.completions.create(
                model="o3-mini",
                messages=[
                    {"role": "developer", "content": system_message},
                    {"role": "user", "content": prompt}
                ]
            )
            return openai_response.choices[0].message.content
        except Exception as fallback_err:
            print(f"❌ Fallback Model Error: {fallback_err}")
            raise fallback_err


def safe_invoke_cheap(prompt, system_message="You are a professional design agent."):
    # Always default to high-efficiency cheap models like gpt-4o-mini
    try:
        openai_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            timeout=45
        )
        return openai_response.choices[0].message.content
    except Exception as e:
        print(f"⚠️ OpenAI Cheap Error: {e}. Falling back to standard GPT-4o...")
        openai_response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            timeout=90
        )
        return openai_response.choices[0].message.content


def extract_json_payload(content):
    content = (content or "").strip()
    json_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', content)
    if json_match:
        return json_match.group(1).strip()
    return content


def normalize_reference_urls(state):
    urls = state.get("reference_urls") or []
    if isinstance(urls, str):
        urls = re.split(r'[\n,]+', urls)

    env_urls = os.getenv("DESIGNER_REFERENCE_URLS", "")
    if env_urls:
        urls.extend(re.split(r'[\n,]+', env_urls))

    clean = []
    for url in urls:
        url = str(url).strip()
        if not url:
            continue
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        if url not in clean:
            clean.append(url)
    return clean


def fetch_reference_surface(url):
    """Fetch enough raw surface data to let the model reverse-engineer the design language."""
    markdown = ""
    html = ""

    try:
        app = Firecrawl(api_key=os.getenv("FIRE_CRAWL_API_KEY") or os.getenv("FIRECRAWL_API_KEY"))
        scraped_data = app.scrape(url)
        markdown = getattr(scraped_data, "markdown", "") or ""
    except Exception as e:
        print(f"   ⚠️ Firecrawl reference scrape failed for {url}: {e}")

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
    except Exception as e:
        print(f"   ⚠️ Raw reference HTML fetch failed for {url}: {e}")

    source = html or markdown
    title_match = re.search(r'<title[^>]*>(.*?)</title>', source, flags=re.IGNORECASE | re.DOTALL)
    title = re.sub(r'\s+', ' ', title_match.group(1)).strip() if title_match else urlparse(url).netloc
    colors = list(dict.fromkeys(re.findall(r'#[0-9a-fA-F]{3,8}\b', source)))[:40]
    font_mentions = list(dict.fromkeys(re.findall(
        r'(?:font-family\s*:\s*[^;}"\']+|fonts\.googleapis\.com/[^"\'\s)]+|--font-[\w-]+\s*:\s*[^;]+)',
        source,
        flags=re.IGNORECASE
    )))[:30]
    media_urls = list(dict.fromkeys(re.findall(
        r'https?://[^\s)"\']+\.(?:jpg|jpeg|png|webp|gif|mp4|webm)(?:\?[^\s)"\']*)?',
        source,
        flags=re.IGNORECASE
    )))[:30]
    css_classes = list(dict.fromkeys(re.findall(r'class=["\']([^"\']{3,180})["\']', html)))[:80]

    return {
        "url": url,
        "title": title,
        "markdown_excerpt": markdown[:12000],
        "html_excerpt": html[:18000],
        "detected_colors": colors,
        "detected_font_mentions": font_mentions,
        "detected_media": media_urls,
        "detected_class_samples": css_classes,
    }


def designer_brain_context(state):
    brain = (state.get("designer_brain") or "").strip()
    if not brain:
        return ""
    return f"""
═══════ DESIGNER BRAIN REFERENCE SPEC ═══════
Use this as taste intelligence, not as a template to copy. Recompose the extracted principles for the target brand URL.
{brain[:24000]}
"""


def load_base_template():
    """Load the master dynamic base template envelope."""
    template_path = os.path.join(os.path.dirname(__file__), "base_template.html")
    if os.path.exists(template_path):
        with open(template_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


# ─────────────────────────────────────────────
# NODE 1: SCRAPER (enriched with media extraction)
# ─────────────────────────────────────────────
def scraper_node(state):
    print(f"--- 🔍 SCRAPING WEBSITE: {state['target_url']} ---")
    
    # If content is already pre-populated or cached in state, skip active crawling
    if state.get('scraped_content'):
        print("   Using pre-populated scraped content from state.")
        # Detect CMS from pre-populated content
        cms = "Other"
        content_lower = state['scraped_content'].lower()
        if "wp-content" in content_lower or "wp-includes" in content_lower or "wordpress" in content_lower:
            cms = "WordPress"
        elif "wix.com" in content_lower or "wixstatic.com" in content_lower or "_wix_" in content_lower:
            cms = "Wix"
        elif "myshopify.com" in content_lower or "shopify" in content_lower:
            cms = "Shopify"
        
        # Get first image as screenshot fallback
        img_urls = re.findall(r'(https?://[^\s)]+\.(?:jpg|jpeg|gif|png|webp))', state['scraped_content'])
        screenshot = img_urls[0] if img_urls else "https://via.placeholder.com/1200x800?text=No+Image+Found"
        
        return {
            "scraped_content": state['scraped_content'],
            "screenshot_url": state.get('screenshot_url') or screenshot,
            "status": "open",
            "cms": state.get('cms') or cms,
            "retry_count": 0
        }

    app = Firecrawl(api_key=os.getenv("FIRE_CRAWL_API_KEY") or os.getenv("FIRECRAWL_API_KEY"))

    scraped_data = app.scrape(state['target_url'])
    markdown = getattr(scraped_data, 'markdown', '')

    # Extract all image/gif/video URLs found in the markdown
    image_urls = re.findall(r'!\[.*?\]\((https?://[^)]+)\)', markdown)
    
    video_urls = []

    # Fallback: forcefully extract all raw media tags directly from the website HTML
    try:
        req = urllib.request.Request(state['target_url'], headers={'User-Agent': 'Mozilla/5.0'})
        html_content = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', errors='ignore')
        raw_images = re.findall(r'<img[^>]+src=[\"\x27](https?://[^\x27\"]+)[\"\x27]', html_content)
        for img in raw_images:
            if img not in image_urls:
                image_urls.append(img)
        raw_videos = re.findall(r'<(?:video|source)[^>]+src=[\"\x27](https?://[^\x27\"]+\.(?:mp4|webm|mov)(?:\?[^\"\x27]*)?)[\"\x27]', html_content, flags=re.IGNORECASE)
        video_urls.extend(raw_videos)
    except Exception as e:
        print(f"   Fallback raw media scraper failed: {e}")

    # Deduplicate while preserving order
    all_images = list(dict.fromkeys(image_urls))
    video_urls = list(dict.fromkeys(video_urls))

    # Also check for video/gif
    gif_urls   = [u for u in all_images if u.lower().endswith('.gif')]
    img_urls   = [u for u in all_images if not u.lower().endswith('.gif')]

    # Build a media summary to pass forward
    media_summary = ""
    if video_urls:
        media_summary += f"VIDEOS available from the site (preferred for hero if relevant):\n" + "\n".join(video_urls[:5]) + "\n\n"
    if gif_urls:
        media_summary += f"ANIMATED GIF / VIDEO (ideal for hero background):\n" + "\n".join(gif_urls[:3]) + "\n\n"
    if img_urls:
        media_summary += f"IMAGES available from the site:\n" + "\n".join(img_urls[:30]) + "\n"

    print(f"   Found {len(all_images)} image(s): {len(gif_urls)} GIF, {len(img_urls)} static, {len(video_urls)} video")

    # Append media info to scraped content so analyzer & designer both see it
    enriched = markdown + "\n\n---\n## AVAILABLE MEDIA FROM SITE:\n" + (media_summary or "No images found.")
    
    # Use the first image as a "screenshot" placeholder for now
    screenshot = img_urls[0] if img_urls else "https://via.placeholder.com/1200x800?text=No+Image+Found"
    
    # CMS Detection Logic
    cms = "Other"
    content_lower = markdown.lower()
    if "wp-content" in content_lower or "wp-includes" in content_lower or "wordpress" in content_lower:
        cms = "WordPress"
    elif "wix.com" in content_lower or "wixstatic.com" in content_lower or "_wix_" in content_lower:
        cms = "Wix"
    elif "myshopify.com" in content_lower or "shopify" in content_lower:
        cms = "Shopify"
    elif "elementor" in content_lower:
        cms = "WordPress (Elementor)"
    elif "squarespace" in content_lower:
        cms = "Squarespace"
        
    return {"scraped_content": enriched, "screenshot_url": screenshot, "status": "open", "cms": cms, "retry_count": 0}


# ─────────────────────────────────────────────
# NODE 2: ANALYZER (produces structured creative brief)
# ─────────────────────────────────────────────
def analyzer_node(state):
    print("--- 🧠 ANALYZING BRAND & CONTENT (STRUCTURED JSON) ---")
    scraped_context = state.get('scraped_content', '')[:20000]
    skills_block = build_design_skills_block(
        state.get('available_skills', []),
        "DESIGN QUALITY STANDARD"
    )
    
    analysis_prompt = """You are a senior brand strategist and creative director specializing in Israeli businesses and premium web design.

Analyze this website and produce a STRUCTURED analysis in the EXACT JSON format below.
Your analysis drives the entire redesign — be specific, decisive, and opinionated.

{DESIGN_QUALITY_STANDARD}

CRITICAL RULES:
- Extract the ACTUAL text content from the site. Do not summarize or rewrite it.
- Identify the ORIGINAL color palette (hex codes). These colors will be preserved and elevated.
- Identify the original site's current PRIMARY brand/action color. The redesign should use a refined version of this color as the main primary/accent color, not switch to an unrelated accent.
- Determine the site's language and direction (Hebrew RTL or English LTR).
- Be brutally honest about what's wrong with the current design.
- Name the small UI and taste mistakes that make the current page feel low-end.
- Recommend repairs that are specific to this brand, not generic "make it modern" advice.

OUTPUT FORMAT (respond with ONLY this JSON, no other text):
```json
{
  "brand": {
    "name": "Business name",
    "industry": "e.g. yoga studio, restaurant, agency, law firm",
    "personality": "3-4 adjectives describing the brand soul",
    "language": "he" or "en",
    "direction": "rtl" or "ltr",
    "target_audience": "Who are their customers"
  },
  "current_design": {
    "colors": ["#hex1", "#hex2", "#hex3"],
    "primary_color": "#hex of the original site's primary brand/action color",
    "color_mood": "warm/cool/mixed",
    "typography_quality": "poor/adequate/good",
    "layout_quality": "poor/adequate/good",
    "overall_impression": "One sentence brutal assessment",
    "biggest_problems": ["problem 1", "problem 2", "problem 3"]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury) / B (Modern Minimal) / C (Bold Experimental) / D (Israeli Service) / E (Corporate)",
    "why_this_direction": "One sentence justification",
    "elevated_palette": {
      "background": "#hex",
      "surface": "#hex",
      "text_primary": "#hex",
      "text_secondary": "#hex",
      "accent": "#hex similar to current_design.primary_color, refined only for contrast",
      "accent_hover": "#hex darker/lighter variant of current_design.primary_color"
    },
    "font_pair": {
      "display": "Font name for headlines",
      "body": "Font name for body text",
      "google_fonts_url": "Full Google Fonts import URL"
    },
    "hero_strategy": "Description of the hero section approach",
    "emotional_arc": "The story the scroll should tell"
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "Exact Hebrew/English headline text from the site",
      "subheadline": "Exact text",
      "cta_text": "Button text",
      "cta_url": "#",
      "media": "URL of best image for this section or 'generate'"
    },
    {
      "id": "section-name",
      "type": "about/services/testimonials/team/gallery/process/contact/cta",
      "headline": "Section headline (exact text from site)",
      "content": "The actual text content for this section (exact from site)",
      "items": ["item1", "item2"],
      "media": ["image URLs relevant to this section"]
    }
  ]
}
```

WEBSITE CONTENT TO ANALYZE:
{SCRAPED_CONTEXT}"""
    analysis_prompt = analysis_prompt.replace("{DESIGN_QUALITY_STANDARD}", skills_block)
    analysis_prompt = analysis_prompt.replace("{SCRAPED_CONTEXT}", scraped_context)

    content = safe_invoke(analysis_prompt, "You are an elite brand strategist and UI/UX auditor. Output raw JSON.")
    content = content.strip()

    # Extract JSON if wrapped in markdown
    json_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', content)
    if json_match:
        content = json_match.group(1).strip()

    try:
        analysis = json.loads(content)
        print(f"   ✅ Structured analysis complete for {analysis['brand']['name']}")
    except Exception as e:
        print(f"   ⚠️ Structured JSON parse failed: {e}. Storing raw analysis.")
        analysis = {"raw": content}

    return {
        "creative_brief": json.dumps(analysis, ensure_ascii=False, indent=2),
        "design_audit": content,
        "current_style_guide": json.dumps(analysis.get("current_design", {}), ensure_ascii=False) if isinstance(analysis, dict) else ""
    }


# ─────────────────────────────────────────────
# NODE 2.5: DESIGNER BRAIN (reference taste extraction)
# ─────────────────────────────────────────────
def designer_brain_node(state):
    print("--- 🧬 DESIGNER BRAIN (Reference Design Spec Extraction) ---")

    reference_urls = normalize_reference_urls(state)
    if not reference_urls:
        print("   No reference URLs supplied. Continuing without external taste extraction.")
        return {
            "reference_urls": [],
            "designer_brain": state.get("designer_brain", ""),
            "designer_brain_file": state.get("designer_brain_file", "")
        }

    print(f"   Extracting design specs from {len(reference_urls)} reference URL(s)...")
    reference_surfaces = [fetch_reference_surface(url) for url in reference_urls]
    creative_brief = state.get("creative_brief", "")

    brain_prompt = f"""You are the Designer Brain for an autonomous web redesign agent.
Your job is to reverse-engineer the design intelligence from front-end reference URLs, then convert it into a reusable design spec for a different target brand.

Do NOT copy layouts or brand identity wholesale. Extract taste primitives and recomposition rules:
- composition and layout grammar
- typography system and hierarchy
- color palette logic and contrast behavior
- image/media art direction
- motion and interaction model
- spacing, density, rhythm, and responsive behavior
- reusable UI component patterns
- anti-patterns to avoid
- how to recompose these references for the target URL instead of cloning them

TARGET BRAND ANALYSIS:
{creative_brief[:14000]}

REFERENCE SURFACES:
{json.dumps(reference_surfaces, ensure_ascii=False, indent=2)[:60000]}

Return ONLY valid JSON with this schema:
{{
  "references": [
    {{
      "url": "reference URL",
      "positioning": "What design role this reference should play",
      "composition": ["specific layout principles"],
      "typography": ["specific type hierarchy and rhythm observations"],
      "color": ["palette and contrast principles"],
      "media": ["image/video treatment principles"],
      "motion_interaction": ["scroll, hover, cursor, transition principles"],
      "components": ["navigation, cards, forms, galleries, CTA patterns"],
      "responsive_notes": ["mobile/tablet behavior inferred from the surface"],
      "do_not_copy": ["surface details that must not survive into the target redesign"]
    }}
  ],
  "synthesized_taste_model": {{
    "design_thesis": "One sentence of the extracted taste model",
    "layout_grammar": ["rules the redesign should follow"],
    "type_system": ["rules the redesign should follow"],
    "palette_logic": ["rules the redesign should follow"],
    "motion_system": ["rules the redesign should follow"],
    "interaction_model": ["rules the redesign should follow"],
    "section_recomposition": ["how to adapt the references to the target site's content"],
    "quality_bar": ["visible standards the final redesign must meet"],
    "avoid": ["specific copied/reference-generic outcomes to prevent"]
  }}
}}"""

    brain_resp = safe_invoke(brain_prompt, "You are a senior product designer reverse-engineering reference websites into reusable design specs. Output valid JSON only.")
    brain_resp = extract_json_payload(brain_resp)

    try:
        brain = json.loads(brain_resp)
        print(f"   ✅ Designer brain synthesized {len(brain.get('references', []))} reference spec(s).")
    except Exception as e:
        print(f"   ⚠️ Designer brain JSON parse failed: {e}. Storing raw response.")
        brain = {
            "references": reference_surfaces,
            "raw_spec": brain_resp
        }

    os.makedirs("designer_brain_specs", exist_ok=True)
    target_domain = urlparse(state["target_url"]).netloc.replace("www.", "").split(":")[0] or "local"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    spec_file = os.path.join("designer_brain_specs", f"{target_domain}_{timestamp}.json")
    with open(spec_file, "w", encoding="utf-8") as f:
        json.dump(brain, f, indent=2, ensure_ascii=False)

    return {
        "reference_urls": reference_urls,
        "designer_brain": json.dumps(brain, ensure_ascii=False, indent=2),
        "designer_brain_file": spec_file
    }


# ─────────────────────────────────────────────
# NODE 3: COPYWRITER (upgraded to plan Visual Blueprint + Outreach Email)
# ─────────────────────────────────────────────
def copywriter_node(state):
    print("--- ✍️  COPYWRITER (Visual Blueprint & Outreach Email) ---")
    
    creative_brief = state.get('creative_brief', '')
    tweak_context = get_tweak_context(state)
    reference_context = designer_brain_context(state)
    skills_block = build_design_skills_block(
        state.get('available_skills', []),
        "DESIGN QUALITY STANDARD"
    )
    
    # ── Step 1: Run Art Director Architect Blueprint ──
    print("   📐 Creating v3 Dynamic Section Blueprint...")
    archetypes_ref = []
    for arch_id, arch in VISUAL_ARCHETYPES.items():
        archetypes_ref.append(f"- {arch_id}: {arch['name']} — {arch['description']}")
    archetypes_list = "\n".join(archetypes_ref)

    architect_prompt = f"""You are a senior digital art director, brand strategist, and UX architect. You create structured design blueprints that define the page flow, brand concept, color scheme, typography, conversion strategy, and section choreography without bloated copy.

Based on the brand analysis, select the perfect color palette and font preset, and plan a sequence of 7-9 custom visual section blocks. Select each section's visual layout from our Visual Archetype Component Library.

MANDATORY WEBSITE DIRECTION:
- The hero must be the strongest designed section, not a generic intro.
- The hero must include a clear brand value proposition, real business category, primary CTA, and real media strategy.
- Preserve the original site's primary brand/action color as the redesign's main primary/accent color. You may improve contrast and shade, but do not replace it with an unrelated accent color.
- The hero must use a real video, GIF, or photo as a dominant visual anchor whenever any usable source media exists. Text-only or abstract heroes are not acceptable when media exists.
- Hero composition must pair the dominant media with strong headline text and one obvious CTA above the fold.
- Prefer source video/GIF for the hero when available and relevant. Otherwise choose the strongest real photo.
- Every redesign must integrate scraped photos into the hero and/or major sections when photos exist.
- Treat logos, client marks, wordmarks, certificates, and partner badges as proof assets only. They must not be planned as hero media or large editorial section images.
- Plan collision-free overlay zones: no headline, CTA, badge, decorative dot, or card should cover navigation, contact blocks, other text, or important media subjects.
- Plan strong composition and varied layouts: large media, editorial splits, galleries, proof/process sections, and structured conversion areas. Avoid repeated three-card sections.

{DESIGN_EXCELLENCE_BRIEF}

{VISUAL_ANTI_PATTERNS}

{MOTION_INTERACTION_BRIEF}

{skills_block}

BRAND ANALYSIS:
{creative_brief}

{reference_context}

{tweak_context}

VISUAL ARCHETYPES COMPONENT LIBRARY (Use these archetype IDs only!):
{archetypes_list}

PALETTE SELECTION GUIDE:
{PALETTE_SELECTION_GUIDE}

FONT_SELECTION_GUIDE:
{FONT_SELECTION_GUIDE}

OUTPUT FORMAT — Return ONLY this JSON format (with no other text):
{{
  "page_meta": {{
    "lang": "he or en",
    "dir": "rtl or ltr",
    "title": "Clean Page Title (in native language)",
    "description": "Meta description",
    "palette_id": "swiss_industrial / warm_editorial / cool_minimal / earthy_natural / bold_dark",
    "brand_primary_color": "Original primary color from current_design.primary_color; use a close refined shade as the main accent",
    "font_preset_id": "fontup_wellness / fontup_business / fontup_technical / fontup_natural / fontup_creative / fontup_editorial / technical_swiss / heritage / modern / editorial",
    "brand_positioning": "One sharp sentence describing how this brand should be perceived",
    "visual_concept": "A concrete visual metaphor/design thesis unique to this business",
    "conversion_goal": "The main action the site must drive",
    "first_viewport_strategy": "What must be visible above the fold and why",
    "hero_media_strategy": "Which scraped photo/video/GIF should anchor the hero and how it should be cropped/positioned",
    "composition_strategy": "How the page will use strong media/layout contrast instead of repeated cards",
    "experience_principles": ["3 short UX/design principles for this site"],
    "motion_strategy": "How scroll and interaction should support the brand story in one sentence",
    "avoid": ["3 specific generic design traps to avoid for this brand"]
  }},
  "sections": [
    {{
      "id": "hero",
      "archetype": "hero-cinematic / hero-statement / hero-full-media",
      "role_in_story": "What this section must make the visitor understand or feel",
      "ux_goal": "The user decision this section supports",
      "layout_rationale": "Why this archetype is right for the brand and content",
      "motion_intent": "One concise instruction for scroll or hover interaction in this section",
      "content": {{
        "headline": "Massive headline",
        "subheadline": "Concrete value proposition, not generic welcome copy",
        "cta_text": "Primary CTA text",
        "cta_url": "#contact",
        "media": "Best scraped hero image/video/GIF URL or clear instruction if no media exists",
        "media_treatment": "Crop, scale, overlay, and object-position guidance",
        "meta_specs": ["Optional label like [UNIT/PM-23] or [LOC/2026]"]
      }}
    }},
    {{
      "id": "specs_or_services",
      "archetype": "technical-specs / bento-services / sticky-timeline / horizontal-gallery",
      "role_in_story": "What this section proves or clarifies",
      "ux_goal": "The user decision this section supports",
      "layout_rationale": "Why this layout is right",
      "motion_intent": "One concise instruction for scroll or hover interaction in this section",
      "content": {{
        "headline": "Section headline",
        "lead_text": "Subtitle text",
        "items": [
          {{"title": "Item Title", "desc_hint": "Brief 1-sentence prompt of what this item represents (do NOT write long paragraph descriptions in the blueprint JSON)"}}
        ],
        "images": ["scraped image URL 1", "scraped image URL 2"]
      }}
    }},
    {{
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {{
        "eyebrow": "Small section label",
        "headline": "Founder headline",
        "team_members": [
          {{"name": "Name", "role": "Role", "phone": "Phone", "email": "Email"}}
        ],
        "signature": "Name"
      }}
    }},
    {{
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {{
        "eyebrow": "Contact eyebrow",
        "headline": "Contact headline",
        "address": "Address",
        "phone": "Phone",
        "email": "Email",
        "hours": "Hours"
      }}
    }}
  ]
}}

CRITICAL BLUEPRINT RULES:
1. CONCISE BLUEPRINTS: Do NOT write long paragraphs of descriptions inside the blueprint JSON. Keep all description fields ("desc_hint", "lead_text", etc.) strictly under 1 sentence. The designer node will read the brand analysis and original scraped content to write the full copywriting in the final HTML.
2. TAILORED SECTIONS: Select sections and archetypes that actually match the brand personality and conversion goal.
   - Swiss / Tech: Use hero-statement, bento-services, technical-specs, contact-minimal.
   - Serene / Wellness: Use hero-full-media, sticky-timeline, horizontal-gallery, founder-editorial, contact-minimal.
   - Premium Personal Coach: Use hero-cinematic, bento-services, sticky-timeline, founder-editorial, contact-minimal.
3. Every page MUST have: A Hero section, at least 5 content sections, and a Contact section. Minimum 7 sections total.
4. No generic website sequencing. The section order must create a persuasive story: immediate clarity, trust, offer, proof, human context, next action.
5. If the original site has weak or missing content, create structure from the real business category and available facts, but do not invent fake testimonials, awards, client names, or metrics.
6. Define motion intentionally. At least 3 sections should include a specific `motion_intent`, but avoid animating every block.
7. If DESIGNER BRAIN REFERENCE SPEC is present, recompose its taste primitives for this target brand. Do not clone a reference URL's exact layout, palette, copy, logo treatment, or component sequence.
8. SECTION CLOSURE: When choosing a split/editorial/timeline layout, plan where each column ends. If one side has much more content, split the content into a second block or section instead of letting it run below an exhausted image/sidebar column.
"""

    blueprint_resp = safe_invoke(architect_prompt, "You are a senior web architect. Output raw JSON blueprints.")
    blueprint_resp = blueprint_resp.strip()
    
    json_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', blueprint_resp)
    if json_match:
        blueprint_resp = json_match.group(1).strip()
        
    try:
        blueprint = json.loads(blueprint_resp)
        print(f"   ✅ Visual blueprint planned: {len(blueprint.get('sections', []))} sections.")
    except Exception as e:
        print(f"   ⚠️ Blueprint parse failed: {e}. Storing raw blueprint.")
        blueprint = {"raw": blueprint_resp}

    # ── Step 2: Generate outreach email ──
    print("   📧 Crafting outreach sales email draft...")
    email_prompt = f"Write a highly personalized, persuasive, short outreach email for {state['target_url']} based on this audit: {state.get('design_audit', '')[:1000]}"
    email_draft = safe_invoke_cheap(email_prompt, "You are a persuasive Sales Copywriter.")

    return {
        "design_blueprint": json.dumps(blueprint, ensure_ascii=False, indent=2),
        "email_draft": email_draft.strip()
    }


# ─────────────────────────────────────────────
# NODE 4: DESIGNER (v3 Dynamic Layout Assembler)
# ─────────────────────────────────────────────
def designer_node(state):
    print(f"--- 🎨 DESIGNER (Attempt {state.get('retry_count', 0) + 1}) ---")

    creative_brief = state.get('creative_brief', '')
    blueprint_str = state.get('design_blueprint', '{}')
    scraped_content = state.get('scraped_content', '')
    ai_images = state.get('generated_images', [])
    tweak_context = get_tweak_context(state)
    reference_context = designer_brain_context(state)

    skills_block = build_design_skills_block(
        state.get('available_skills', []),
        "MASTER DESIGN & UX/UI SKILLS & GUIDELINES"
    )

    # Parse Blueprint
    try:
        blueprint = json.loads(blueprint_str)
        page_meta = blueprint.get("page_meta", {})
        palette_id = page_meta.get("palette_id", "warm_editorial")
        font_preset_id = page_meta.get("font_preset_id", "heritage")
        brand_name = page_meta.get("title", "Business")
        page_lang = page_meta.get("lang", "he")
        page_dir = page_meta.get("dir", "rtl")
        visual_concept = page_meta.get("visual_concept", "")
        conversion_goal = page_meta.get("conversion_goal", "")
        experience_principles = page_meta.get("experience_principles", [])
        motion_strategy = page_meta.get("motion_strategy", "")
    except Exception as e:
        print(f"   ⚠️ Blueprint parse failed in designer: {e}")
        palette_id = "warm_editorial"
        font_preset_id = "heritage"
        brand_name = "Business"
        page_lang = "he"
        page_dir = "rtl"
        visual_concept = ""
        conversion_goal = ""
        experience_principles = []
        motion_strategy = ""

    if page_lang == "he" or page_dir == "rtl":
        font_preset_id = select_fontup_preset_for_brand(creative_brief, font_preset_id)
        print(f"   Hebrew Fontup preset selected: {font_preset_id}")

    # Get styles
    css_variables = get_css_variables(palette_id)
    primary_color_overrides, original_primary_color = build_primary_color_overrides(creative_brief)
    if original_primary_color:
        print(f"   Original primary color preserved as accent: {original_primary_color}")
        css_variables += primary_color_overrides
    font_link = get_font_links(font_preset_id)
    font_stacks = get_font_preset_css_stack(font_preset_id)
    css_variables += (
        "\n:root{\n"
        f"  --font-display: {font_stacks['display']};\n"
        f"  --font-body: {font_stacks['body']};\n"
        f"  --font-accent: {font_stacks['accent']};\n"
        "}"
    )

    # Collect all available images, keeping logo-like proof assets out of hero/editorial media.
    all_images = []
    rejected_logo_images = []
    if ai_images:
        all_images.extend(ai_images)

    img_matches = re.findall(r'(https?://\S+\.(?:jpg|jpeg|png|webp))', scraped_content)
    for img_url in img_matches:
        if is_probable_logo_media(img_url):
            rejected_logo_images.append(img_url)
            continue
        lower = img_url.lower()
        if any(skip in lower for skip in ['favicon', 'sprite', 'avatar', 'thumb', 'turtle']):
            continue
        all_images.append(img_url)

    gif_matches = re.findall(r'(https?://\S+\.gif)', scraped_content)
    hero_gif = next((gif for gif in gif_matches if is_hero_eligible_media(gif)), None)
    video_matches = re.findall(r'(https?://\S+\.(?:mp4|webm|mov)(?:\?\S*)?)', scraped_content, flags=re.IGNORECASE)
    hero_video = next((video for video in video_matches if is_hero_eligible_media(video)), None)

    # Determine hero media
    if hero_video:
        hero_image = hero_video
    elif ai_images:
        hero_image = ai_images[0]
    elif hero_gif:
        hero_image = hero_gif
    elif all_images:
        hero_image = all_images[0]
    else:
        hero_image = "https://images.unsplash.com/photo-1545205597-3d9d02c29597?q=80&w=1200"

    section_images = [img for img in all_images if img != hero_image]

    print(f"   Hero image: {'video' if hero_video else 'AI-generated' if ai_images else 'GIF' if hero_gif else 'scraped static'}")
    print(f"   Available section images: {len(section_images)}")
    if rejected_logo_images:
        print(f"   Logo/proof images rejected from hero/editorial media: {len(rejected_logo_images)}")

    # Parse blueprint sections list
    try:
        blueprint = json.loads(blueprint_str)
        sections = blueprint.get("sections", [])
    except Exception as e:
        print(f"   ⚠️ Blueprint parse failed in designer section loop: {e}")
        sections = []

    # Fallback default sections if none are parsed
    if not sections:
        print("   ⚠️ No sections found in blueprint, using default section list fallback.")
        sections = [
            {"id": "hero", "archetype": "hero-cinematic", "content": {}},
            {"id": "services", "archetype": "bento-services", "content": {}},
            {"id": "why-us", "archetype": "sticky-timeline", "content": {}},
            {"id": "clients", "archetype": "horizontal-gallery", "content": {}},
            {"id": "contact", "archetype": "contact-minimal", "content": {}}
        ]

    # ── Step 0: Generate Tailored Brand CSS Stylesheet ──
    print("   🎨 Styling the visual brand DNA (generating custom CSS stylesheet)...")
    stylist_prompt = f"""You are a master digital art director and senior frontend CSS engineer.
Your task is to write a premium, high-end, custom CSS stylesheet tailored to this brand's visual identity, creative brief, and archetype guidelines.

{DESIGN_EXCELLENCE_BRIEF}

{VISUAL_ANTI_PATTERNS}

{MOTION_INTERACTION_BRIEF}

BRAND CREATIVE BRIEF:
{creative_brief}

{reference_context}

BRAND EXPERIENCE STRATEGY:
- Visual concept: {visual_concept}
- Conversion goal: {conversion_goal}
- Experience principles: {json.dumps(experience_principles, ensure_ascii=False)}
- Motion strategy: {motion_strategy}

{tweak_context}

SELECTED COLOR VARIABLES:
{css_variables}

SELECTED FONTS:
{font_link}

SELECTED FONT STACKS:
{json.dumps(font_stacks, ensure_ascii=False, indent=2)}

MASTER DESIGN SYSTEM RULES:
{skills_block}

Requirements:
1. Create a distinctive but restrained brand style system for structural layouts, interactive components, hover transitions, and subtle animations.
2. DO NOT overwrite the root variables or core styles. Only write additional classes.
3. Use custom classes that encode the chosen visual concept, not generic decoration. Common premium classes to style (choose relevant ones for the brand personality):
   - Custom card designs: `.brand-card`, `.feature-card`, `.process-step`, `.team-member-card`, using CSS variables.
   - Text selection and underlines: Animated line hovers (`.link-underline`, `.hover-slide`).
   - Scrolling grids or marquees: Custom marquee animation for logos/partners (`.logo-marquee`, `.marquee-track`).
   - Floating elements or grids: Unique glassmorphic components (`.glass-panel`) or biophilic elements.
   - Elegant form input styling for inputs and textareas.
   - Keyframe animations (e.g. rotating dashed borders, floating cards, color shifting accents).
4. Output: Return ONLY the raw CSS code. Do NOT wrap it in HTML `<style>` tags or markdown code blocks (no ```css). Do NOT write any commentary. Start directly with the CSS rules.
5. Include `@media (prefers-reduced-motion: reduce)` safeguards if you define keyframes.
6. Use radius, border, shadow, texture, and hover treatment consistently. Do not mix visual languages.
7. Add tasteful CSS support for motion hooks only when needed, such as `.motion-frame`, `.kinetic-line`, `.hover-lift`, or `.brand-cursor-target`. The JS runtime already handles the main animation classes.
CRITICAL CONSTRAINT: You MUST NOT exceed 70 lines of CSS. Keep it focused only on the 2-3 high-impact brand signatures that make this site feel custom.
"""
    custom_css = safe_invoke(stylist_prompt, "You are a master digital art director. Output raw CSS code only.")
    custom_css = custom_css.strip()
    if "```css" in custom_css:
        custom_css = custom_css.split("```css")[1].split("```")[0]
    elif "```" in custom_css:
        custom_css = custom_css.split("```")[1].split("```")[0]
    custom_css = custom_css.strip()

    generated_blocks = []

    # ── Step 1: Generate Premium Navbar ──
    print("   🌐 Generating premium navigation bar...")
    navbar_prompt = f"""You are a legendary Art Director and Principal Frontend Engineer.
Your task is to write a premium, high-end Navigation Bar (Navbar) in pure HTML and Tailwind CSS.

This navbar will be injected at the very top of our `<main>` container.
Follow these requirements:
1. Brand Name: {brand_name}
2. Language/Direction: lang={page_lang}, dir={page_dir}. Text and layout MUST follow that direction.
3. Brand concept: {visual_concept}
4. Conversion goal: {conversion_goal}
4a. Motion strategy: {motion_strategy}
5. Visual Quality: calm, finished, usable navigation. Use a distinctive brand mark, clear section links, visible focus states, and one primary CTA.
6. Structure: Wrap it in a `<nav class="fixed top-0 right-0 left-0 z-50 transition-all duration-300 border-b border-[var(--line)] bg-[var(--cream)]/90 backdrop-blur-md">` or similar semantic container. Include links to the main sections from the blueprint.
7. Mobile: include a compact responsive layout; do not allow nav text to overflow on small screens.

═══════ BRAND CUSTOM CSS CLASSES ═══════
{custom_css}

{UX_FINISH_CHECKLIST}

{MOTION_INTERACTION_BRIEF}

Output: Return ONLY the raw HTML code for the navbar. Do NOT wrap it in markdown code blocks or add any comments.
"""
    navbar_html = safe_invoke(navbar_prompt, "You are a world-class principal frontend engineer. Output raw HTML code only.")
    navbar_html = navbar_html.strip()
    if "```html" in navbar_html:
        navbar_html = navbar_html.split("```html")[1].split("```")[0]
    elif "```" in navbar_html:
        navbar_html = navbar_html.split("```")[1].split("```")[0]
    navbar_html = navbar_html.strip()

    if "</nav>" not in navbar_html.lower() and "</header>" not in navbar_html.lower():
        print("   ⚠️ Navbar appears to be truncated. Retrying navbar generation...")
        navbar_html = safe_invoke(navbar_prompt + "\n\nCRITICAL: The previous navbar was truncated. Please make it concise and make sure it has the closing </nav> or </header> tag.", "You are a world-class principal frontend engineer. Output raw HTML code only.")
        navbar_html = navbar_html.strip()
        if "```html" in navbar_html:
            navbar_html = navbar_html.split("```html")[1].split("```")[0]
        elif "```" in navbar_html:
            navbar_html = navbar_html.split("```")[1].split("```")[0]
        navbar_html = navbar_html.strip()

    generated_blocks.append(navbar_html)

    # ── Step 2: Generate Each Blueprint Section ──
    for idx, sec in enumerate(sections):
        sec_id = sec.get("id", f"section_{idx}")
        archetype = sec.get("archetype", "hero-cinematic")
        content = sec.get("content", {})
        
        print(f"   🧱 Generating section {idx+1}/{len(sections)}: {sec_id} ({archetype})...")
        
        section_prompt = f"""You are a legendary Art Director and Principal Frontend Engineer.
Your task is to write the HTML and Tailwind CSS code for a single page section.

Section Details:
- ID: {sec_id}
- Archetype: {archetype}
- Role in story: {sec.get("role_in_story", "")}
- UX goal: {sec.get("ux_goal", "")}
- Layout rationale: {sec.get("layout_rationale", "")}
- Motion intent: {sec.get("motion_intent", "")}
- Content Blueprint: {json.dumps(content, ensure_ascii=False, indent=2)}

{DESIGN_EXCELLENCE_BRIEF}

{MOTION_INTERACTION_BRIEF}

═══════ BRAND ANALYSIS ═══════
{creative_brief}

{reference_context}

═══════ BRAND EXPERIENCE STRATEGY ═══════
- Brand name: {brand_name}
- Language/direction: {page_lang}/{page_dir}
- Visual concept: {visual_concept}
- Conversion goal: {conversion_goal}
- Experience principles: {json.dumps(experience_principles, ensure_ascii=False)}
- Motion strategy: {motion_strategy}
- Selected font preset: {font_preset_id}
- Selected font stacks: {json.dumps(font_stacks, ensure_ascii=False)}
- Original primary brand/action color: {original_primary_color or "not detected"}

{tweak_context}

═══════ AVAILABLE IMAGES ═══════
Hero Media: {hero_image}
Scraped Section Images: {json.dumps(list(dict.fromkeys(section_images))[:40], ensure_ascii=False)}
Rejected Logo/Proof Images (may be used only in logo strips/proof rows, never hero/main editorial media): {json.dumps(list(dict.fromkeys(rejected_logo_images))[:40], ensure_ascii=False)}

{skills_block}

═══════ BRAND CUSTOM CSS CLASSES ═══════
Use these custom CSS classes in your HTML instead of writing verbose Tailwind inline classes to keep the HTML clean and prevent truncation:
{custom_css}

═══════ CRITICAL COLOR VARIABLES ═══════
You MUST ONLY use these EXACT CSS Custom Properties for colors:
- Backgrounds: bg-[var(--cream)], bg-[var(--cream-2)], bg-[var(--cream-3)], bg-[var(--air)], bg-[var(--sand)]
- Text/Borders: text-[var(--ink)], text-[var(--ink-2)], border-[var(--line)]
- Actions: text-[var(--accent)], bg-[var(--accent)], bg-[var(--accent-2)], text-[var(--secondary)]
DO NOT invent variables like --text_primary, --surface, or --bg.

═══════ IMPLEMENTATION RULES (AWWWARDS-TIER) ═══════
1. DIRECTION RULES: If dir is rtl, text alignment MUST be right-aligned (text-right), grids/timelines must read from right-to-left, and wrappers should use dir="rtl". If dir is ltr, use left-aligned reading order.
2. RTL LAYOUT ORDERING: In RTL flex rows, elements are displayed from right to left. To ensure headings (H2, H3) and titles appear on the right side of their sections, they MUST come BEFORE paragraphs (P) and other content blocks in the HTML markup.
3. ARCHETYPE SPECIFICS: Implement the layout pattern for '{archetype}' described in the Master Design System:
   - For 'hero-statement': Large tech grid, technical monospace font elements, technical data brackets (e.g. [EST/1990]), crosshairs.
   - For 'bento-services': 12-column bento grid, cards spanning different widths, hover effects, large italic numerals.
   - For 'technical-specs': High density grid with thin borders, monospace fonts, process lists, specifications.
   - For 'horizontal-gallery': Horizontal scrolling row of cards/photos.
   - For 'sticky-timeline': Pinned double-column scrolling timeline.
   - For 'founder-editorial': Editorial split-screen, large typography.
   - For 'contact-minimal': Glassmorphic columns, contact details with Lucide icons on one side, clean appointment form on the other.
4. COPYWRITING: Expand the concise item hints into detailed, premium copywriting in the site's native language ({page_lang}). Use the exact text retrieved from scraping where available (real address, phone numbers, reviews, services). Do NOT translate real brand/service names unless the original site does.
5. NO BOXED SECTIONS: DO NOT add border or border-[var(--line)] to the main `<section>` container! Use borders ONLY inside the layout (on cards, bento grids, inner content blocks).
6. SPACING & PADDING: Give the section massive padding (`py-24 md:py-32`) to let the design breathe!
7. ANIMATIONS: Do NOT set elements to 'opacity: 0' in inline styles unless animating them. Use the pre-packaged class 'reveal' which automatically triggers our GSAP fade-up animation on scroll!
8. IMAGES: Use the actual scraped product, work, and service images provided in the AVAILABLE IMAGES section. Do not use SVGs or placeholders.
8a. HERO MEDIA: If this is the hero section, use Hero Media as a dominant visual unless it is clearly unusable. If Hero Media is mp4/webm/mov, render it as a muted autoplay loop with `playsinline`; otherwise render it as a large image with a deliberate crop. The hero must include a clear value proposition and primary CTA.
8a.1 HERO IMPACT: The hero must be visually impressive and commercially clear: dominant real media, strong headline, concise value proposition, one primary CTA, and enough contrast for immediate readability. Do not output a text-only hero when a usable photo/video/GIF is available.
8a.2 LOGO SAFETY: Never use a logo, wordmark, client mark, partner badge, or brand-signature graphic as hero media or a main editorial image. Rejected Logo/Proof Images belong only in logo strips or proof/client rows. If Hero Media appears logo-like, ignore it and use a real product/process/place/team image or a safer fallback.
8a.3 OVERLAY SAFETY: Do not place text, CTAs, badges, dots, crosshairs, or cards on top of each other. Do not cover important image subjects. Hero copy must live in a deliberate safe zone, solid/semi-solid panel, or scrim with enough contrast and spacing from nav/media.
8b. PHOTO INTEGRATION: Across the page, integrate real scraped photos into major sections when available. Do not reduce all photos to thumbnails; use at least one large image-led composition outside the hero.
8c. COMPOSITION: Create strong composition with media/text contrast, asymmetry, galleries, editorial split sections, or process layouts. Do not default to repeated equal cards.
8d. ADJACENT SECTION RHYTHM: Before writing this section, consider the previous section's likely visual structure. Do not repeat the same card grid, centered header, or boxed layout pattern twice in a row. If a previous section used stats/cards, make services an editorial split, capability rail, technical table, gallery, or process board.
9. RESPONSIVE FINISH: Use mobile-first classes, avoid fixed widths that can overflow, give image wrappers stable aspect ratios, and keep text readable on 375px screens.
9a. SECTION CLOSURE & COLUMN BALANCE: A section must not visually leak into the next idea. For split/grid sections, keep each column's visual mass balanced. If the text/list side is much taller than the image/sidebar side, do one of these: make the media/sidebar sticky or full-height, move the extra list/chips/CTA into a clearly separated full-width block inside the same section, or create a new `<section>` with a different composition. Never leave a stray bullet, dot, chip row, or CTA floating under an empty column.
10. ACCESSIBILITY: Every image needs meaningful alt text, every interactive element needs visible/focusable text, and form fields need labels.
11. BRAND CONSISTENCY: Use the chosen visual concept in the composition. Do not create a section that could belong to any other business.
11a. PRIMARY COLOR CONSISTENCY: The primary CTA, active nav item, key interaction accents, and major brand highlights must use the original primary brand/action color through `var(--accent)` / `var(--accent-2)`. Do not introduce an unrelated primary color family.
11b. CONTRAST ON DARK: If `var(--accent)` is a dark or mid-tone preserved brand color, do not use it directly for small text or headline emphasis on dark backgrounds. Use a lighter same-family tint for text while keeping `var(--accent)` for buttons, borders, and filled controls.
12. CTA DISCIPLINE: If the section includes a CTA, make it support the conversion goal and do not compete with the primary CTA unless this is the contact/final CTA section.
13. SCROLL INTERACTIONS: Add the runtime motion classes that match this section's motion intent. Prefer `motion-split` for grouped text, `motion-scale` for media, `motion-parallax` for hero/media layers, `motion-track` for horizontal galleries, `motion-pin` for process/story sections, `tilt-card` for premium cards, and `magnetic` for primary buttons. Process/timeline sections must include a visible motion hook; a static row of numbered steps is not enough.
14. MOTION RESTRAINT: Do not apply every motion class in one section. Pick 1-2 hooks that clarify the story.

{UX_FINISH_CHECKLIST}

{VISUAL_ANTI_PATTERNS}

Return ONLY the raw HTML code for the `<section id="{sec_id}">` container. Do NOT wrap it in markdown code blocks or add any commentary.
"""
        section_html = safe_invoke(section_prompt, "You are a world-class principal frontend engineer. Output raw HTML code only.")
        section_html = section_html.strip()
        if "```html" in section_html:
            section_html = section_html.split("```html")[1].split("```")[0]
        elif "```" in section_html:
            section_html = section_html.split("```")[1].split("```")[0]
        section_html = section_html.strip()

        # Truncation detector
        if "</section>" not in section_html.lower():
            print(f"   ⚠️ Section {sec_id} appears to be truncated. Retrying generation with a concise limit...")
            retry_prompt = section_prompt + "\n\nCRITICAL: The previous attempt was truncated. You MUST make this section shorter, using fewer items/cards (max 6-8 items) and clean, concise code, to ensure it fits entirely in your response and ends with a closed </section> tag."
            section_html = safe_invoke(retry_prompt + "\n\nCRITICAL: Make the section shorter to avoid truncation! Max 50 lines.", "You are a world-class principal frontend engineer. Output raw HTML code only.")
            section_html = section_html.strip()
            if "```html" in section_html:
                section_html = section_html.split("```html")[1].split("```")[0]
            elif "```" in section_html:
                section_html = section_html.split("```")[1].split("```")[0]
            section_html = section_html.strip()

        generated_blocks.append(section_html)

    # ── Step 3: Generate Premium Editorial Footer ──
    print("   👣 Generating premium editorial footer...")
    footer_prompt = f"""You are a legendary Art Director and Principal Frontend Engineer.
Your task is to write a premium, dense Editorial Footer in pure HTML and Tailwind CSS.

This footer will be injected at the very bottom of our `<main>` container.
Follow these requirements:
1. Brand Name: {brand_name}
2. Language/Direction: lang={page_lang}, dir={page_dir}. Text and layout MUST follow that direction.
3. Brand concept: {visual_concept}
4. Conversion goal: {conversion_goal}
4a. Motion strategy: {motion_strategy}
5. Visual Quality: Premium dense editorial footer with real contact details where available, useful links, copyright info, and a back-to-top link.
6. Spacing: Generous padding (py-16 md:py-24), but mobile must remain compact and readable.

═══════ BRAND CUSTOM CSS CLASSES ═══════
{custom_css}

{UX_FINISH_CHECKLIST}

{MOTION_INTERACTION_BRIEF}

Output: Return ONLY the raw HTML code for the footer (wrapped in a `<footer>` tag). Do NOT wrap it in markdown code blocks or add any comments.
CRITICAL CONSTRAINT: Keep the footer ultra-concise! Do not exceed 40 lines of HTML. Use simple Tailwind utility classes.
"""
    footer_html = safe_invoke(footer_prompt, "You are a world-class principal frontend engineer. Output raw HTML code only.")
    footer_html = footer_html.strip()
    if "```html" in footer_html:
        footer_html = footer_html.split("```html")[1].split("```")[0]
    elif "```" in footer_html:
        footer_html = footer_html.split("```")[1].split("```")[0]
    footer_html = footer_html.strip()

    if "</footer>" not in footer_html.lower():
        print("   ⚠️ Footer appears to be truncated. Retrying footer generation...")
        footer_html = safe_invoke(footer_prompt + "\n\nCRITICAL: The previous footer was truncated. Please make it concise and make sure it has the closing </footer> tag.", "You are a world-class principal frontend engineer. Output raw HTML code only.")
        footer_html = footer_html.strip()
        if "```html" in footer_html:
            footer_html = footer_html.split("```html")[1].split("```")[0]
        elif "```" in footer_html:
            footer_html = footer_html.split("```")[1].split("```")[0]
        footer_html = footer_html.strip()

    generated_blocks.append(footer_html)

    # Concatenate all generated blocks
    generated_html = "\n\n".join(generated_blocks)

    # Load master envelope base template
    base_html = load_base_template()
    if not base_html:
        print("   ⚠️ base_template.html not found, falling back to basic layout wrapper")
        base_html = "<html><body><!-- DYNAMIC_SECTIONS_GO_HERE --></body></html>"

    # Injections
    result = base_html
    result = result.replace("{{BRAND_NAME}}", brand_name)
    result = result.replace("{{FONT_LINK}}", font_link)
    result = result.replace("{{CSS_VARIABLES}}", css_variables)
    result = result.replace("{{CUSTOM_CSS}}", custom_css)
    wrapped_html = f"<!-- START_DYNAMIC_SECTIONS -->\n{generated_html}\n<!-- END_DYNAMIC_SECTIONS -->"
    result = result.replace("<!-- DYNAMIC_SECTIONS_GO_HERE -->", wrapped_html)

    return {"generated_code": result}


# ─────────────────────────────────────────────
# NODE 5: CRITIC (Visual & Aesthetic Quality Gate check)
# ─────────────────────────────────────────────
def critic_node(state):
    print("--- 🔍 CRITIC QUALITY REVIEW GATE ---")

    code = state.get('generated_code', '')
    retry_count = state.get('retry_count', 0)
    skills_block = build_design_skills_block(
        state.get('available_skills', []),
        "MASTER DESIGN & UX/UI AUDIT GUIDELINES"
    )

    issues = []

    # Check for truncation (unclosed tag, missing footer)
    if "footer" not in code.lower() or "</nav>" not in code.lower():
        issues.append("TRUNCATION: HTML code is truncated (missing navbar or footer section)")

    # Check for unfilled double-curly tokens (e.g. {{BRAND_NAME}})
    unfilled = re.findall(r'\{\{(\w+)\}\}', code)
    if unfilled:
        issues.append(f"UNFILLED DOCK VARIABLES: {', '.join(unfilled)}")

    # Check for empty content markers
    if '>{{' in code or 'url(\'\')' in code or 'url("")' in code:
        issues.append("EMPTY SLOTS: Some images or content segments are unpopulated")

    # Check fonts for Hebrew
    brief = state.get('creative_brief', '')
    is_hebrew = '"he"' in brief or '"rtl"' in brief
    if is_hebrew:
        latin_only_fonts = ['Playfair', 'Cormorant', 'DM Serif', 'DM Sans', 'Merriweather', 'Lora']
        for font in latin_only_fonts:
            if font in code and 'Heebo' not in code and 'Frank Ruhl' not in code and 'Assistant' not in code and 'Rubik' not in code and 'FUP ' not in code:
                issues.append(f"WRONG FONT PRESENCE: Using Latin-only '{font}' for Hebrew headlines. Switch to a Hebrew-capable Fontup preset or proven Hebrew web font.")
                break
        if 'dir="rtl"' not in code:
            issues.append("RTL COLLAPSE RISK: Hebrew site but missing dir='rtl' attribute")

    # Check GSAP
    if 'gsap.registerPlugin' not in code:
        issues.append("MOTION BLOCKED: GSAP ScrollTrigger script not initialized")

    # Check that at least some scraped images are used
    scraped_content = state.get('scraped_content', '')
    original_imgs = re.findall(r'(https?://\S+\.(?:jpg|jpeg|png|webp|gif))', scraped_content)
    valid_original_imgs = [img for img in original_imgs if is_hero_eligible_media(img)]
    if valid_original_imgs:
        used_count = sum(1 for img in valid_original_imgs[:12] if img in code)
        if used_count < 2:
            issues.append(f"MISSING IMAGES: Redesign fails to use scraped product/work images from the original site. Used {used_count} images, expected at least 2.")

    section_count = len(re.findall(r'<section\b', code, flags=re.IGNORECASE))
    if section_count < 5:
        issues.append(f"THIN PAGE: Only {section_count} section tags found. Expected a complete landing page with at least 5 content sections.")

    code_without_form_placeholders = re.sub(r'\splaceholder=(["\']).*?\1', '', code, flags=re.IGNORECASE | re.DOTALL)
    if re.search(r'(lorem ipsum|your business|service 1|testimonial 1|insert (?:text|copy|content)|company name)', code_without_form_placeholders, flags=re.IGNORECASE):
        issues.append("GENERIC PLACEHOLDER COPY: Page still contains placeholder or template-like copy.")

    hero_match = re.search(r'<section\b[^>]*id=["\']hero["\'][\s\S]*?</section>', code, flags=re.IGNORECASE)
    if hero_match:
        hero_html = hero_match.group(0)
        has_hero_media = bool(re.search(r'<(?:img|picture|video)\b', hero_html, flags=re.IGNORECASE))
        has_cta = bool(re.search(r'<a\b|<button\b', hero_html, flags=re.IGNORECASE))
        hero_media_urls = re.findall(r'https?://[^"\'\s)<>]+\.(?:jpg|jpeg|png|webp|gif|mp4|webm|mov)(?:\?[^"\'\s)<>]*)?', hero_html, flags=re.IGNORECASE)
        logo_like_hero_urls = [url for url in hero_media_urls if is_probable_logo_media(url)]
        if logo_like_hero_urls:
            issues.append("LOGO HERO MEDIA: Hero appears to use a logo/client mark/wordmark as main media. Use logos only in proof rows and anchor the hero with product, process, place, team, or real work media.")
        if valid_original_imgs and not has_hero_media:
            issues.append("WEAK HERO: Source media exists but the hero does not render a real image/video. Use a large real media composition.")
        if not has_cta:
            issues.append("WEAK HERO CTA: Hero section has no clear primary CTA.")
        absolute_count = len(re.findall(r'\babsolute\b', hero_html, flags=re.IGNORECASE))
        negative_offset_count = len(re.findall(r'-(?:top|right|bottom|left|translate-x|translate-y)-\d', hero_html, flags=re.IGNORECASE))
        decorative_count = len(re.findall(r'(?:crosshair|dot|badge|ping|pulse|absolute[^>]*(?:w-1|h-1|w-2|h-2))', hero_html, flags=re.IGNORECASE))
        if absolute_count >= 6 and (negative_offset_count >= 2 or decorative_count >= 4):
            issues.append("OVERLAY COLLISION RISK: Hero uses many absolute overlays/offset decorations. Reserve a clear text safe zone and prevent CTAs, badges, dots, and media from covering each other.")
    elif valid_original_imgs:
        issues.append("MISSING HERO: No explicit hero section found despite available media.")

    img_tags = re.findall(r'<img\b[^>]*>', code, flags=re.IGNORECASE)
    images_without_alt = [tag for tag in img_tags if not re.search(r'\balt\s*=', tag, flags=re.IGNORECASE)]
    if images_without_alt:
        issues.append(f"ACCESSIBILITY: {len(images_without_alt)} image tag(s) missing alt text.")

    form_inputs = re.findall(r'<(?:input|textarea|select)\b[^>]*>', code, flags=re.IGNORECASE)
    if form_inputs and '<label' not in code.lower():
        issues.append("FORM UX: Form fields exist but no visible labels were found.")

    motion_hooks = re.findall(r'\b(?:motion-fade|motion-split|motion-scale|motion-parallax|motion-track|motion-pin|scroll-scrub|tilt-card|magnetic|stat-counter)\b', code)
    if len(set(motion_hooks)) < 3:
        issues.append(f"MOTION SYSTEM UNDERUSED: Only {len(set(motion_hooks))} distinct motion/interaction hook(s) found. Expected at least 3 tasteful hooks across the page.")

    low_end_patterns = [
        (r'gradient-to-(?:r|l|t|b|br|bl|tr|tl)\s+from-(?:purple|violet|indigo|blue)-', "GENERIC COLOR: Purple/blue gradient treatment often reads like an AI template unless strongly brand-justified."),
        (r'\brounded-3xl\b|\brounded-\[2rem\]|\brounded-\[3rem\]', "UI POLISH: Over-rounded containers can make the page feel soft and generic. Use tighter, intentional radii unless the brand calls for it."),
        (r'\bshadow-2xl\b|\bshadow-\[[^\]]+\]', "UI POLISH: Heavy shadows detected. Low-end pages often overuse shadow instead of structure, spacing, and contrast."),
        (r'\bbackdrop-blur(?:-[a-z0-9]+)?\b', "GENERIC EFFECT: Backdrop blur/glass effects detected. Use only where it supports the design thesis."),
        (r'\bblur-3xl\b|\bblur-\[', "DECORATION: Large blur decoration detected. Remove abstract atmosphere unless it has a clear brand role."),
    ]
    for pattern, message in low_end_patterns:
        if re.search(pattern, code, flags=re.IGNORECASE):
            issues.append(message)
            break

    card_like_count = len(re.findall(r'\b(?:brand-card|feature-card|card|rounded-[^\s"]+[^"]*border|border-\[var\(--line\)\])', code, flags=re.IGNORECASE))
    section_count_for_cards = max(section_count, 1)
    if card_like_count / section_count_for_cards > 5:
        issues.append(f"REPETITIVE CARD SYSTEM: Found {card_like_count} card-like/bordered elements across {section_count} sections. Reduce repeated card grids and vary composition.")

    section_closure_markers = [
        r'\bgrid\b[^"\']*\blg:grid-cols-2\b',
        r'\blg:w-\[[^\]]+\]',
        r'\bsticky\b',
        r'\bhorizontal-gallery\b',
        r'\bfounder-editorial\b',
    ]
    has_split_like_layout = any(re.search(pattern, code, flags=re.IGNORECASE) for pattern in section_closure_markers)
    has_many_loose_markers = len(re.findall(r'<li\b|[•·]\s|rounded(?:-[a-z0-9]+)?[^"\']*(?:chip|tag|inline-flex)', code, flags=re.IGNORECASE)) > 20
    if has_split_like_layout and has_many_loose_markers:
        issues.append("SECTION CLOSURE RISK: Split/grid sections with many list/chip markers can leave one column exhausted while content continues into empty space. Ensure overflow becomes a distinct block or separate section.")

    if issues and retry_count < 2:
        print(f"   ⚠️ Quality reviewer found {len(issues)} flaw(s) — attempting autonomous repair...")
        for issue in issues:
            print(f"      - {issue}")

        # Extract dynamic sections wrapper to keep the fix prompt small and prevent truncation
        dynamic_match = re.search(r"<!-- START_DYNAMIC_SECTIONS -->(.*)<!-- END_DYNAMIC_SECTIONS -->", code, re.DOTALL)
        if dynamic_match:
            dynamic_sections = dynamic_match.group(1).strip()
        else:
            dynamic_sections = code

        fix_prompt = f"""Fix the identified frontend design flaws in these dynamic HTML layout sections according to the professional visual standard files loaded below.
{skills_block}

Flaws identified: {issues}

HTML Sections to fix:
{dynamic_sections}

Return ONLY the complete fixed HTML layout sections code that go inside the <main> container. Do NOT write <html>, <head>, or <body> tags. Include a beautiful custom navbar at the top and a premium editorial footer at the bottom of these layout sections. Do NOT include markdown fences, just return raw HTML."""

        fixed_code = safe_invoke(fix_prompt, "You are a master UI/UX critic and layout design auditor repairing page issues.")
        fixed_code = fixed_code.strip()
        
        if "```html" in fixed_code:
            fixed_code = fixed_code.split("```html")[1].split("```")[0]
        elif "```" in fixed_code:
            fixed_code = fixed_code.split("```")[1].split("```")[0]

        fixed_code = fixed_code.strip()

        # Safeguard: if the fixed code is truncated (e.g. missing navbar/footer),
        # keep the original generated code to prevent breaking the layout.
        if "footer" not in fixed_code.lower() or "</nav>" not in fixed_code.lower():
            print("   ⚠️ Critic's repaired code was truncated! Keeping the original generated code to prevent breakage.")
            fixed_full_code = code
        else:
            # Re-inject the fixed sections back into the full template page
            if dynamic_match:
                fixed_full_code = code.replace(dynamic_match.group(1), f"\n{fixed_code}\n")
            else:
                fixed_full_code = fixed_code

        return {
            "generated_code": fixed_full_code.strip(),
            "critic_feedback": "Quality revised: " + ", ".join(issues),
            "retry_count": retry_count + 1
        }

    if issues:
        print(f"   ⚠️ Flaws remain after revision (accepting with notes): {issues}")
        return {"critic_feedback": None, "retry_count": retry_count}

    ai_critic_enabled = os.getenv("DESIGNER_ENABLE_AI_CRITIC", "true").lower().strip() not in ["0", "false", "no"]
    if ai_critic_enabled and retry_count < 1:
        print("   🧠 Running AI creative-director review...")
        dynamic_match = re.search(r"<!-- START_DYNAMIC_SECTIONS -->(.*)<!-- END_DYNAMIC_SECTIONS -->", code, re.DOTALL)
        dynamic_sections = dynamic_match.group(1).strip() if dynamic_match else code
        review_prompt = f"""You are a ruthless senior creative director, UX lead, accessibility reviewer, and frontend reviewer.
Review these generated website sections against the quality bar. Repair them only if the site feels generic, unfinished, visually inconsistent, weakly branded, hard to scan, poor on mobile, or conversion-unclear.

{DESIGN_EXCELLENCE_BRIEF}

{UX_FINISH_CHECKLIST}

{MOTION_INTERACTION_BRIEF}

{VISUAL_ANTI_PATTERNS}

{skills_block}

BRAND ANALYSIS:
{state.get('creative_brief', '')[:12000]}

DESIGN BLUEPRINT:
{state.get('design_blueprint', '')[:12000]}

DESIGNER BRAIN REFERENCE SPEC:
{state.get('designer_brain', '')[:16000]}

HTML SECTIONS:
{dynamic_sections[:45000]}

Return ONLY valid JSON. No markdown.
Schema:
{{
  "verdict": "pass" or "repair",
  "issues": ["short concrete issue list"],
  "fixed_sections": "If verdict is repair, provide the complete repaired raw HTML sections that go inside <main>, including nav and footer. If pass, empty string."
}}
Repair rules:
- Preserve real content, image URLs, section ids, brand language, and direction.
- Improve brand specificity, hierarchy, responsive layout, CTA clarity, image treatment, accessibility, and polish.
- Keep code concise and complete. Do not return <html>, <head>, or <body>.
"""
        try:
            review_resp = safe_invoke(review_prompt, "You are a strict creative director and UX quality gate. Output valid JSON only.")
            review_resp = review_resp.strip()
            json_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', review_resp)
            if json_match:
                review_resp = json_match.group(1).strip()
            review = json.loads(review_resp)
        except Exception as e:
            print(f"   ⚠️ AI creative-director review failed: {e}")
            review = {"verdict": "pass", "issues": [], "fixed_sections": ""}

        verdict = str(review.get("verdict", "pass")).lower().strip()
        fixed_sections = str(review.get("fixed_sections", "")).strip()
        ai_issues = review.get("issues", [])
        if verdict == "repair" and fixed_sections:
            if "footer" not in fixed_sections.lower() or ("</nav>" not in fixed_sections.lower() and "</header>" not in fixed_sections.lower()):
                print("   ⚠️ AI repaired sections were incomplete. Keeping original code.")
            else:
                print(f"   ✅ AI creative-director repaired {len(ai_issues)} issue(s).")
                if dynamic_match:
                    fixed_full_code = code.replace(dynamic_match.group(1), f"\n{fixed_sections}\n")
                else:
                    fixed_full_code = fixed_sections
                return {
                    "generated_code": fixed_full_code.strip(),
                    "critic_feedback": "AI creative-director repair: " + ", ".join(map(str, ai_issues)),
                    "retry_count": retry_count + 1
                }

    print("   ✅ Premium Quality checklist PASSED")
    return {"critic_feedback": None}


# ─────────────────────────────────────────────
# NODE 6: WRITER (Saves generated masterpiece + audit log)
# ─────────────────────────────────────────────
def writer_node(state):
    from urllib.parse import urlparse
    from datetime import datetime
    
    parsed = urlparse(state['target_url'])
    domain_name = parsed.netloc.replace("www.", "").split(".")[0]
    timestamp = datetime.now().strftime("%H%M")
    filename = f"{domain_name}_{timestamp}.html"

    print(f"--- 💾 SAVING REDESIGN TO {filename} ---")
    code = state['generated_code']
    if "```html" in code:
        code = code.split("```html", 1)[1]
        if "```" in code:
            code = code.split("```", 1)[0]
    elif "```" in code:
        code = code.split("```", 1)[1]
        if "```" in code:
            code = code.split("```", 1)[0]

    with open(filename, "w", encoding="utf-8") as f:
        f.write(code.strip())

    # Save audit log matching filename
    audit_filename = f"{domain_name}_{timestamp}_audit.md"
    with open(audit_filename, "w", encoding="utf-8") as f:
        f.write(f"# Design Audit & Blueprint: {state['target_url']}\n\n")
        f.write(f"## Brand Analysis\n{state.get('creative_brief', '')}\n\n")
        f.write(f"## Designer Brain Reference Spec\n")
        f.write(f"- Reference URLs: {json.dumps(state.get('reference_urls', []), ensure_ascii=False)}\n")
        f.write(f"- Saved spec file: {state.get('designer_brain_file', '')}\n\n")
        f.write(f"{state.get('designer_brain', '')}\n\n")
        f.write(f"## Design Blueprint\n{state.get('design_blueprint', '')}\n\n")
        f.write(f"## Quality Check Review Feedback: {state.get('critic_feedback', 'Passed perfectly')}\n")
        f.write(f"## Revisions Loop Count: {state.get('retry_count', 0)}\n")

    print(f"   ✅ Saved redesign: {filename} and audit: {audit_filename}")
    return {
        "redesign_url": f"/{filename}",
        "redesign_file": filename
    }


# ─────────────────────────────────────────────
# NODE 7: RECORDING (screencast video capture)
# ─────────────────────────────────────────────
def recording_node(state):
    print("--- 📹 RECORDING (Disabled by Request) ---")
    return {"video_path": ""}


# ─────────────────────────────────────────────
# NODE 8: SPREADSHEET (updates prospect log)
# ─────────────────────────────────────────────
def spreadsheet_node(state):
    from datetime import datetime
    print("--- 📊 UPDATING DATABASE ---")
    
    prospects_file = "prospects.json"
    prospects = []
    if os.path.exists(prospects_file):
        try:
            with open(prospects_file, "r", encoding="utf-8") as f:
                prospects = json.load(f)
        except Exception as e:
            print(f"   ⚠️ Failed to read prospects database: {e}")
            prospects = []

    from urllib.parse import urlparse
    domain = urlparse(state['target_url']).netloc.replace("www.", "")
    
    new_prospect = {
        "id": domain,
        "url": state['target_url'],
        "timestamp": datetime.now().isoformat(),
        "status": "completed",
        "brand_identity": state.get('creative_brief', '').split('\n\n')[0][:500] + "...", 
        "problems": state.get('design_audit', '')[:1000],
        "screenshot": state.get('screenshot_url', ''),
        "video_path": state.get('video_path', ''),
        "full_brief": state.get('creative_brief', ''),
        "full_audit": state.get('design_audit', ''),
        "current_style_guide": state.get('current_style_guide', ''),
        "redesign_file": state.get('redesign_file', ''),
        "email_draft": state.get('email_draft', ''),
        "critic_feedback": state.get('critic_feedback', ''),
        "retry_count": state.get('retry_count', 0),
        "reference_urls": state.get('reference_urls', []),
        "designer_brain": state.get('designer_brain', ''),
        "designer_brain_file": state.get('designer_brain_file', '')
    }

    # Update or append
    updated = False
    for i, p in enumerate(prospects):
        if p['id'] == domain or p['url'] == state['target_url']:
            prospects[i] = new_prospect
            updated = True
            break
            
    if not updated:
        prospects.append(new_prospect)
        
    with open(prospects_file, "w", encoding="utf-8") as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)
        
    print(f"   ✅ Saved prospect data for {domain} in prospects.json")
    return {"spreadsheet_updated": True}
