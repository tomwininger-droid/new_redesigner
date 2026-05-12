from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage, HumanMessage
from firecrawl import Firecrawl
import os
import re
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

model = ChatAnthropic(model="claude-sonnet-4-5-20250929")


def scraper_node(state):
    print(f"--- SCRAPING WEBSITE: {state['target_url']} ---")
    app = Firecrawl(api_key=os.getenv("FIRE_CRAWL_API_KEY") or os.getenv("FIRECRAWL_API_KEY"))

    scraped_data = app.scrape(state['target_url'])
    markdown = getattr(scraped_data, 'markdown', '')

    # Extract all image/gif/video URLs found in the markdown
    image_urls = re.findall(r'!\[.*?\]\((https?://[^)]+)\)', markdown)
    # Also check for video/gif
    gif_urls   = [u for u in image_urls if u.lower().endswith('.gif')]
    img_urls   = [u for u in image_urls if not u.lower().endswith('.gif')]

    # Build a media summary to pass forward
    media_summary = ""
    if gif_urls:
        media_summary += f"ANIMATED GIF / VIDEO (ideal for hero background):\n" + "\n".join(gif_urls[:3]) + "\n\n"
    if img_urls:
        media_summary += f"IMAGES available from the site:\n" + "\n".join(img_urls[:6]) + "\n"

    print(f"   Found {len(image_urls)} image(s): {len(gif_urls)} GIF, {len(img_urls)} static")

    # Append media info to scraped content so analyzer & designer both see it
    enriched = markdown + "\n\n---\n## AVAILABLE MEDIA FROM SITE:\n" + (media_summary or "No images found.")
    
    # Use the first image as a "screenshot" placeholder for now
    screenshot = img_urls[0] if img_urls else "https://via.placeholder.com/1200x800?text=No+Image+Found"
    
    return {"scraped_content": enriched, "screenshot_url": screenshot, "status": "open"}

def analyzer_node(state):
    print("--- 🧠 ANALYZING BRAND & AUDITING DESIGN ---")
    scraped_context = state.get('scraped_content', '')[:15000]
    
    print(f"   Analyzing {len(scraped_context)} characters of content...")
    
    analysis_prompt = f"""
    You are a world-class brand strategist, creative director, and UI/UX auditor.
    Analyze the following website content and produce THREE outputs:
    1. A detailed, high-fidelity Creative Brief for a modern, high-end redesign.
    2. A brutal, honest DESIGN AUDIT of the CURRENT site.
    3. A CURRENT STYLE GUIDE report of the existing site.

    --- ANALYSIS REQUIREMENTS ---
    CURRENT STYLE GUIDE:
    Identify and document:
    - Current Color Palette (Hex codes if possible, or descriptions).
    - Current Typography (Font families, sizes, weights, readability).
    - Current Visual Language (Iconography style, imagery quality, spacing).

    DESIGN AUDIT & RECOMMENDATIONS:
    Provide a brutal critique and clear recommendations on:
    - Imagery (e.g., "Not clear images", "Low resolution", "Generic stock").
    - Conversion (e.g., "Lack of CTAs", "Weak messaging", "Confusing flow").
    - Typography & Fonts (e.g., "Bad typography", "Dated fonts", "Poor hierarchy").
    - Layout & UX (e.g., "Cluttered", "Not mobile friendly", "Slow feel").

    CREATIVE BRIEF (The Vision):
    - Brand Soul, Emotional World, Design Signature, Color Architecture, Typography Pairing, Motion Manifesto (Scrollytelling), Content Strategy, and Disruptive Layout Idea.

    RE-DESIGN PRINCIPLES:
    - Modern, high-end aesthetic (magazine or luxury agency style).
    - Massive, bold typography for headlines.
    - STORYTELLING: The layout must tell a narrative through scrolling (Scrollytelling).
    - TEXT PRESERVATION: You MUST use the exact text provided in the content. Do not summarize or rewrite.

    WEBSITE CONTENT:
    {scraped_context}

    OUTPUT FORMAT:
    You MUST return your response using these EXACT delimiters to separate sections. Do not use markdown headers for these section titles.
    ---SECTION_BRIEF---
    [Creative Brief Content]
    ---SECTION_STYLE---
    [Current Style Guide Content]
    ---SECTION_AUDIT---
    [Design Audit Content]
    """

    response = model.invoke([
        SystemMessage(content=analysis_prompt),
        HumanMessage(content="Analyze the site and provide the Brief, Style Guide, and Audit using the requested format.")
    ])

    print(f"   Analysis complete ({len(response.content)} characters received).")
    content = response.content
    
    # Robust Regex Parsing
    import re
    brief_match = re.search(r"---SECTION_BRIEF---(.*?)(?=---SECTION_STYLE---|$)", content, re.DOTALL | re.IGNORECASE)
    style_match = re.search(r"---SECTION_STYLE---(.*?)(?=---SECTION_AUDIT---|$)", content, re.DOTALL | re.IGNORECASE)
    audit_match = re.search(r"---SECTION_AUDIT---(.*)", content, re.DOTALL | re.IGNORECASE)

    if brief_match and style_match and audit_match:
        brief = brief_match.group(1).strip()
        style_guide = style_match.group(1).strip()
        audit = audit_match.group(1).strip()
    else:
        # Fallback to smarter keyword search if markers are missing or model hallucinated headers
        print("   ⚠️  Markers missing, using keyword fallback...")
        
        def extract_by_keywords(text, start_keywords, end_keywords=None):
            start_idx = -1
            actual_start_keyword = ""
            for k in start_keywords:
                match = re.search(rf"(?:---|\#\#)?\s*{re.escape(k)}", text, re.IGNORECASE)
                if match:
                    start_idx = match.end()
                    actual_start_keyword = k
                    break
            
            if start_idx == -1: return None
            
            end_idx = len(text)
            if end_keywords:
                for ek in end_keywords:
                    match = re.search(rf"(?:---|\#\#)?\s*{re.escape(ek)}", text[start_idx:], re.IGNORECASE)
                    if match:
                        end_idx = start_idx + match.start()
                        break
            
            return text[start_idx:end_idx].strip()

        brief = extract_by_keywords(content, ["CREATIVE BRIEF"], ["CURRENT STYLE GUIDE", "STYLE GUIDE REPORT"]) or content
        style_guide = extract_by_keywords(content, ["CURRENT STYLE GUIDE", "STYLE GUIDE REPORT"], ["DESIGN AUDIT"]) or "N/A"
        audit = extract_by_keywords(content, ["DESIGN AUDIT"]) or "Audit could not be separated. See brief for details."

    print("✅ Analysis and Audit complete.")
    return {"creative_brief": brief, "design_audit": audit, "current_style_guide": style_guide}



def designer_node(state):
    print("--- 🎨 ART DIRECTOR: CRAFTING IMMERSIVE HERO & SCROLL EXPERIENCE ---")
    skills_context = "\n".join(state['available_skills'])
    scraped_context = state.get('scraped_content', '')
    creative_brief = state.get('creative_brief', '')
    design_audit = state.get('design_audit', '')

    # Advanced Media Extraction for Hero
    gif_matches = re.findall(r'https?://\S+\.gif', scraped_context)
    img_matches = re.findall(r'https?://\S+\.(?:jpg|jpeg|png|webp)', scraped_context)
    ai_generated_images = state.get('generated_images', [])
    
    hero_media_logic = ""
    if ai_generated_images:
        hero_media_logic = f"USE THIS AI-GENERATED IMAGE AS FULL-SCREEN HERO BACKGROUND: {ai_generated_images[0]}. Apply a Ken Burns effect (slow zoom/pan) using GSAP. Ensure it looks cinematic and premium."
    elif gif_matches:
        hero_media_logic = f"USE THIS GIF AS FULL-SCREEN HERO BACKGROUND: {gif_matches[0]}. Apply a dark glassmorphism overlay to keep text legible."
    elif img_matches:
        # Use the first high-quality looking image
        hero_media_logic = f"USE THIS IMAGE AS FULL-SCREEN HERO BACKGROUND: {img_matches[0]}. Apply a Ken Burns effect (slow zoom/pan) using GSAP."
    else:
        hero_media_logic = "CREATE AN IMPRESSIVE ANIMATED BACKGROUND: Use a sophisticated SVG pattern or a GSAP-animated gradient mesh that feels 'alive' and moves with the mouse or scroll."

    prompt = f"""
    You are a Legendary Art Director. 
    REVERSE DESIGN MISSION: Match the aesthetic of the provided reference images exactly but elevated.
    
    AESTHETIC RULES (MANDATORY):
    - FONTS: Use 'IBM Plex Sans Hebrew' (sans-serif) for massive, elegant headlines. Use 'Assistant' for body text.
    - PALETTE: PRESERVE the website's original color palette found in the 'CURRENT STYLE GUIDE' or 'DESIGN AUDIT'.
    - STYLE: Minimalist, luxury editorial, high negative space, grid-based, asymmetric layouts.

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    🌟 THE VISION (LAETTE DESIGN SYSTEM / AWARD-WINNING STANDARD):
    - LAYOUT: Awwwards-level, scrollytelling, high-end editorial, massive negative space.
    - FONTS: MANDATORY - Use 'IBM Plex Sans Hebrew' for headlines and 'Assistant' for body.
    - COLORS: Identify the BRAND'S ORIGINAL COLOR PALETTE from the 'CURRENT STYLE GUIDE' or 'DESIGN AUDIT'. Do not use the beige/brown defaults unless they match the original site. If the original site has no clear colors, use a premium 'Modern Monastic' palette (e.g. #FFFCF2 and #2D2D2A).
    
    BRIEF:
    {creative_brief}
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📸 MEDIA ASSETS & AUDIT:
    HERO STRATEGY: {hero_media_logic}
    DESIGN AUDIT & ORIGINAL COLORS: {design_audit}
    ORIGINAL CONTENT: {scraped_context}
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    ⚡ EXPERT SKILLS:
    {skills_context}
    (HEAVILY PRIORITIZE: 'bencium_ux_designer' for advanced UI/UX logic)
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    💎 MANDATORY DESIGN & MOTION (LAETTE STANDARD):
    1. CINEMATIC HERO: Create a stunning hero that matches the 'Laette' aesthetic. Use the AI-GENERATED images provided.
    2. SCROLLYTELLING: Elements must scale, rotate, or fade as they enter. Use GSAP.
    3. TEXT INTEGRITY: Use exact words from content. Do not summarize.
    4. LUXURY UI: Use massive typography, high-contrast layouts, and subtle noise/grain textures.
    5. CTAs: Magnetic buttons with complex hover states.

    TECHNICAL:
    - GSAP 3.x, ScrollTrigger 3.x.
    - Single self-contained HTML.
    - Tailwind (CDN).
    - dir="rtl" for Hebrew content.

    OUTPUT: Only the complete HTML. No commentary.
    """

    response = model.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content="Redesign the site now. Act as an Art Director. Follow the reverse design rules perfectly.")
    ])

    return {"generated_code": response.content}


def writer_node(state):
    # Extract domain name
    from urllib.parse import urlparse
    from datetime import datetime
    
    parsed = urlparse(state['target_url'])
    domain_name = parsed.netloc.replace("www.", "").split(".")[0]
    
    # Versioning: add timestamp to filename
    timestamp = datetime.now().strftime("%H%M")
    filename = f"{domain_name}_{timestamp}.html"

    print(f"--- SAVING REDESIGN TO {filename} ---")
    code = state['generated_code']

    if "```html" in code:
        code = code.split("```html")[1].split("```")[0]
    elif "```" in code:
        code = code.split("```")[1].split("```")[0]

    with open(filename, "w", encoding="utf-8") as f:
        f.write(code.strip())

    # Also save the audit to a separate file
    audit_filename = f"{domain_name}_{timestamp}_audit.md"
    print(f"--- SAVING DESIGN AUDIT TO {audit_filename} ---")
    with open(audit_filename, "w", encoding="utf-8") as f:
        f.write(f"# Design Audit for {state['target_url']}\n\n")
        f.write(state['design_audit'])

    print(f"✅ Saved to: {filename} and {audit_filename}")

def spreadsheet_node(state):
    import json
    import os
    from datetime import datetime

    print("--- 📊 UPDATING PROSPECTS DATABASE ---")
    
    prospects_file = "prospects.json"
    prospects = []
    if os.path.exists(prospects_file):
        try:
            with open(prospects_file, "r", encoding="utf-8") as f:
                prospects = json.load(f)
        except:
            prospects = []

    # Extract domain for ID
    from urllib.parse import urlparse
    parsed = urlparse(state['target_url'])
    domain = parsed.netloc.replace("www.", "")

    # Prepare data
    new_prospect = {
        "id": domain,
        "url": state['target_url'],
        "timestamp": datetime.now().isoformat(),
        "brand_identity": state.get('creative_brief', '').split('\n\n')[0][:500] + "...", # Summary
        "problems": state.get('design_audit', '').split('\n\n')[0][:500] + "...", # Summary
        "screenshot": state.get('screenshot_url', 'https://via.placeholder.com/800x600?text=No+Screenshot'),
        "status": state.get('status', 'open'),
        "full_brief": state.get('creative_brief', ''),
        "full_audit": state.get('design_audit', ''),
        "current_style_guide": state.get('current_style_guide', 'N/A')
    }

    # Update or Add
    updated = False
    for i, p in enumerate(prospects):
        if p['id'] == domain:
            prospects[i] = new_prospect
            updated = True
            break
    
    if not updated:
        prospects.append(new_prospect)

    with open(prospects_file, "w", encoding="utf-8") as f:
        json.dump(prospects, f, indent=4, ensure_ascii=False)

    print(f"✅ Prospect '{domain}' saved to {prospects_file}")
    return {"spreadsheet_updated": True}

def mockup_node(state):
    print("--- 🖼️ GENERATING VISUAL DESIGN MOCKUP ---")
    return {"mockup_ready": True}

def image_generator_node(state):
    print("--- 🎨 GENERATING AI IMAGES FOR HERO & BRAND ---")
    creative_brief = state.get('creative_brief', '')
    
    # Generate a prompt for DALL-E 3 based on the brief
    prompt_refiner = model
    refinement_msg = f"""
    Based on this creative brief, create a highly detailed DALL-E 3 prompt for a cinematic, premium hero background image.
    The image MUST be professional, authentic, and fit the business niche (e.g., if it's a yoga studio, show a serene, high-end studio space with natural light).
    Focus on:
    - Lighting: Natural, golden hour, soft shadows.
    - Texture: High-end materials (wood floors, linen, high-quality mats).
    - Mood: Calm, aspirational, luxury.
    - Style: Professional photography, 35mm film aesthetic, wide angle.
    
    CRITICAL: Avoid any text, people looking directly at the camera, or generic stock photo vibes.
    
    BRIEF:
    {creative_brief[:2000]}
    
    Return ONLY the prompt text.
    """
    
    refined_prompt_resp = prompt_refiner.invoke([HumanMessage(content=refinement_msg)])
    dalle_prompt = refined_prompt_resp.content.strip()
    
    print(f"   Prompt: {dalle_prompt[:100]}...")
    
    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=dalle_prompt,
            size="1024x1024",
            quality="hd",
            n=1,
        )
        image_url = response.data[0].url
        print(f"   ✅ Image generated: {image_url}")
        return {"generated_images": [image_url]}
    except Exception as e:
        print(f"   ❌ Image generation failed: {e}")
        return {"generated_images": []}
