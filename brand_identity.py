"""
Brand Identity & Design Tokens
===============================
Separated palette, typography, spacing, and design config for the redesign agent.
The template.html reads these values via CSS custom properties injected by the designer node.

This file defines the REFERENCE aesthetic (Neshima-style warm editorial)
plus alternative presets the agent can choose from based on brand analysis.
"""

import os

# ─────────────────────────────────────────────
# COLOR PALETTES
# ─────────────────────────────────────────────

PALETTES = {
    "warm_editorial": {
        "id": "warm_editorial",
        "name": "Warm Editorial (Default)",
        "description": "Cream/burgundy/copper — warm, premium, editorial feel. Best for wellness, hospitality, food, personal brands.",
        "colors": {
            "--cream":      "#f4ead0",
            "--cream-2":    "#ede0bd",
            "--cream-3":    "#faf3e0",
            "--ink":        "#2a1a0d",
            "--ink-2":      "#4a2c1a",
            "--accent":     "#7a2f2f",
            "--accent-2":   "#5f2424",
            "--secondary":  "#c87f3e",
            "--secondary-2":"#a86327",
            "--sand":       "#e3cf99",
            "--air":        "#f9f3df",
            "--line":       "rgba(74,44,26,.18)",
            "--highlight":  "#f8e4aa",
        },
        "meta": {
            "bg_mood": "warm",
            "dark_sections_bg": "#2a1a0d",
            "dark_sections_text": "#faf3e0",
            "selection_bg": "#7a2f2f",
            "selection_text": "#f4ead0",
            "grain_color": "rgba(74,44,26,.05)",
            "vignette_dark": "rgba(20,10,5,",  # used with varying alpha
        }
    },

    "cool_minimal": {
        "id": "cool_minimal",
        "name": "Cool Minimal",
        "description": "Light grey/navy/teal — clean, modern, tech-friendly. Best for tech, SaaS, consulting, medical.",
        "colors": {
            "--cream":      "#f5f5f0",
            "--cream-2":    "#eaeae5",
            "--cream-3":    "#fafaf7",
            "--ink":        "#1a1a2e",
            "--ink-2":      "#2d2d44",
            "--accent":     "#2563eb",
            "--accent-2":   "#1d4ed8",
            "--secondary":  "#0d9488",
            "--secondary-2":"#0f766e",
            "--sand":       "#d4d4c8",
            "--air":        "#fafaf7",
            "--line":       "rgba(26,26,46,.12)",
            "--highlight":  "#bfdbfe",
        },
        "meta": {
            "bg_mood": "cool",
            "dark_sections_bg": "#1a1a2e",
            "dark_sections_text": "#fafaf7",
            "selection_bg": "#2563eb",
            "selection_text": "#f5f5f0",
            "grain_color": "rgba(26,26,46,.03)",
            "vignette_dark": "rgba(10,10,20,",
        }
    },

    "earthy_natural": {
        "id": "earthy_natural",
        "name": "Earthy Natural",
        "description": "Warm beige/olive/terracotta — organic, grounded, natural. Best for food, agriculture, eco, artisan.",
        "colors": {
            "--cream":      "#f0e8d8",
            "--cream-2":    "#e5d9c3",
            "--cream-3":    "#f7f1e5",
            "--ink":        "#2c2416",
            "--ink-2":      "#5c4a32",
            "--accent":     "#6b7c3f",
            "--accent-2":   "#556332",
            "--secondary":  "#c17f4a",
            "--secondary-2":"#a66835",
            "--sand":       "#d4c4a0",
            "--air":        "#f5efe1",
            "--line":       "rgba(44,36,22,.15)",
            "--highlight":  "#d4de8c",
        },
        "meta": {
            "bg_mood": "warm",
            "dark_sections_bg": "#2c2416",
            "dark_sections_text": "#f7f1e5",
            "selection_bg": "#6b7c3f",
            "selection_text": "#f0e8d8",
            "grain_color": "rgba(44,36,22,.04)",
            "vignette_dark": "rgba(20,15,8,",
        }
    },

    "bold_dark": {
        "id": "bold_dark",
        "name": "Bold Dark",
        "description": "Dark charcoal/gold/coral — high contrast, dramatic. Best for nightlife, fashion, luxury, creative agencies.",
        "colors": {
            "--cream":      "#f2efe9",
            "--cream-2":    "#e8e3db",
            "--cream-3":    "#faf8f4",
            "--ink":        "#1c1c1c",
            "--ink-2":      "#3a3a3a",
            "--accent":     "#c44536",
            "--accent-2":   "#a33a2e",
            "--secondary":  "#d4a843",
            "--secondary-2":"#b89035",
            "--sand":       "#c8c0b0",
            "--air":        "#f5f2ec",
            "--line":       "rgba(28,28,28,.14)",
            "--highlight":  "#f0d78c",
        },
        "meta": {
            "bg_mood": "neutral",
            "dark_sections_bg": "#1c1c1c",
            "dark_sections_text": "#faf8f4",
            "selection_bg": "#c44536",
            "selection_text": "#f2efe9",
            "grain_color": "rgba(28,28,28,.03)",
            "vignette_dark": "rgba(14,14,14,",
        }
    },

    "swiss_industrial": {
        "id": "swiss_industrial",
        "name": "Swiss Industrial Force",
        "description": "Tech-grey/matte-paper/aviation-red — rigid grid, technical data, high contrast. Best for engineering, manufacturing, logistics, 3D printing.",
        "colors": {
            "--cream":      "#F4F4F0",
            "--cream-2":    "#EAE8E3",
            "--cream-3":    "#FFFFFF",
            "--ink":        "#050505",
            "--ink-2":      "#1A1A1A",
            "--accent":     "#E61919",
            "--accent-2":   "#B30000",
            "--secondary":  "#6E6E6E",
            "--secondary-2":"#4D4D4D",
            "--sand":       "#CCCCCC",
            "--air":        "#EAE8E3",
            "--line":       "rgba(5,5,5,.9)",
            "--highlight":  "#FFCCCC",
        },
        "meta": {
            "bg_mood": "swiss",
            "dark_sections_bg": "#050505",
            "dark_sections_text": "#F4F4F0",
            "selection_bg": "#E61919",
            "selection_text": "#F4F4F0",
            "grain_color": "rgba(5,5,5,.05)",
            "vignette_dark": "rgba(5,5,5,",
        }
    },
}


# ─────────────────────────────────────────────
# TYPOGRAPHY PRESETS
# ─────────────────────────────────────────────

FONT_PRESETS = {
    "heritage": {
        "id": "heritage",
        "name": "Heritage (Default)",
        "description": "Frank Ruhl Libre serif headlines + Heebo sans body + Cormorant Garamond italic accents. Best for editorial, premium, cultural brands.",
        "google_fonts_url": "https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@300;400;500;700&family=Heebo:wght@200;300;400;500;700&family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&display=swap",
        "fonts": {
            "display":  '"Frank Ruhl Libre", serif',
            "body":     '"Heebo", sans-serif',
            "accent":   '"Cormorant Garamond", serif',
        },
        "weights": {
            "display_light": 300,
            "display_regular": 400,
            "display_medium": 500,
            "body_light": 300,
            "body_regular": 400,
            "body_medium": 500,
        },
        "supports_hebrew": True,
        "supports_italic_accent": True,
    },

    "modern": {
        "id": "modern",
        "name": "Modern Sans",
        "description": "IBM Plex Sans Hebrew display + Assistant body. Clean, modern, tech-friendly.",
        "google_fonts_url": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Hebrew:wght@200;300;400;500;600&family=Assistant:wght@200;300;400;500;600;700&display=swap",
        "fonts": {
            "display":  '"IBM Plex Sans Hebrew", "Assistant", sans-serif',
            "body":     '"Assistant", system-ui, sans-serif',
            "accent":   '"Assistant", sans-serif',
        },
        "weights": {
            "display_light": 300,
            "display_regular": 400,
            "display_medium": 500,
            "body_light": 300,
            "body_regular": 400,
            "body_medium": 500,
        },
        "supports_hebrew": True,
        "supports_italic_accent": False,
    },

    "editorial": {
        "id": "editorial",
        "name": "Editorial Serif",
        "description": "Bellefair display + Rubik body + Noto Serif Hebrew accents. Elegant, literary.",
        "google_fonts_url": "https://fonts.googleapis.com/css2?family=Bellefair&family=Rubik:wght@300;400;500;600&family=Noto+Serif+Hebrew:wght@300;400;500;700&display=swap",
        "fonts": {
            "display":  '"Bellefair", "Noto Serif Hebrew", serif',
            "body":     '"Rubik", system-ui, sans-serif',
            "accent":   '"Bellefair", serif',
        },
        "weights": {
            "display_light": 400,  # Bellefair only has 400
            "display_regular": 400,
            "display_medium": 400,
            "body_light": 300,
            "body_regular": 400,
            "body_medium": 500,
        },
        "supports_hebrew": True,
        "supports_italic_accent": True,
    },

    "technical_swiss": {
        "id": "technical_swiss",
        "name": "Swiss Technical Grotesk",
        "description": "Archivo black/bold display + IBM Plex Mono metadata body + Assistant general body. Rigid, modern, Swiss typographic alignment. Best for technical, scientific, logistics, industrial, and 3D printing.",
        "google_fonts_url": "https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;700;800;900&family=IBM+Plex+Mono:wght@300;400;500;600&family=Assistant:wght@200;300;400;500;600;700&display=swap",
        "fonts": {
            "display":  '"Archivo", "Assistant", sans-serif',
            "body":     '"Assistant", sans-serif',
            "accent":   '"IBM Plex Mono", monospace',
        },
        "weights": {
            "display_light": 400,
            "display_regular": 700,
            "display_medium": 900,
            "body_light": 300,
            "body_regular": 400,
            "body_medium": 500,
        },
        "supports_hebrew": True,
        "supports_italic_accent": False,
    },
}


# ─────────────────────────────────────────────
# LOCAL FONTUP HEBREW FONT PRESETS
# ─────────────────────────────────────────────

FONTUP_BUNDLE_DIR = "Fontup Bundle "

FONTUP_FONT_WEIGHTS = {
    "Light": 300,
    "Regular": 400,
    "Medium": 500,
    "SemiBold": 600,
    "Bold": 700,
    "ExtraBold": 800,
}

FONTUP_PRESETS = {
    "fontup_wellness": {
        "id": "fontup_wellness",
        "name": "Fontup Wellness Editorial",
        "description": "FUP Tzofia display + FUP Hatzor body. Soft, premium, human, best for yoga, wellness, spa, therapy, coaching, and boutique personal brands.",
        "display_family": "FUP Tzofia",
        "body_family": "FUP Hatzor",
        "accent_family": "FUP Tzofia",
    },
    "fontup_editorial": {
        "id": "fontup_editorial",
        "name": "Fontup Editorial Culture",
        "description": "FUP Savyon display + FUP Tzalmon body. Literary, refined, best for art, culture, hospitality, wineries, galleries, and premium local brands.",
        "display_family": "FUP Savyon",
        "body_family": "FUP Tzalmon",
        "accent_family": "FUP Savyon",
    },
    "fontup_business": {
        "id": "fontup_business",
        "name": "Fontup Business Authority",
        "description": "FUP Caesarea display + FUP Katamon body. Credible, calm, best for law, finance, real estate, consulting, clinics, and established services.",
        "display_family": "FUP Caesarea",
        "body_family": "FUP Katamon",
        "accent_family": "FUP Caesarea",
    },
    "fontup_technical": {
        "id": "fontup_technical",
        "name": "Fontup Technical Precision",
        "description": "FUP Hatzor display + FUP Tzalmon body. Crisp, sturdy, best for industrial, manufacturing, logistics, engineering, software, and technical businesses.",
        "display_family": "FUP Hatzor",
        "body_family": "FUP Tzalmon",
        "accent_family": "FUP Hatzor",
    },
    "fontup_natural": {
        "id": "fontup_natural",
        "name": "Fontup Natural Artisan",
        "description": "FUP Katlav display + FUP Eshel body. Organic, warm, best for food, agriculture, ecology, handmade products, and earthy lifestyle brands.",
        "display_family": "FUP Katlav",
        "body_family": "FUP Eshel",
        "accent_family": "FUP Katlav",
    },
    "fontup_creative": {
        "id": "fontup_creative",
        "name": "Fontup Creative Studio",
        "description": "FUP Chiune display + FUP Naftali body. Expressive, bold, best for studios, agencies, fashion, events, makers, and visual creative businesses.",
        "display_family": "FUP Chiune",
        "body_family": "FUP Naftali",
        "accent_family": "FUP Chiune",
    },
}


# ─────────────────────────────────────────────
# SPACING & LAYOUT TOKENS
# ─────────────────────────────────────────────

SPACING = {
    "section_padding_y":    "180px",
    "section_padding_x":    "40px",
    "section_padding_y_mobile": "100px",
    "section_padding_x_mobile": "20px",
    "max_content_width":    "1400px",
    "max_text_width":       "1100px",
    "grid_gap":             "18px",
    "nav_padding":          "22px 40px",
    "hero_height":          "100vh",
    "story_scroll_height":  "400vh",
}


# ─────────────────────────────────────────────
# ANIMATION TOKENS
# ─────────────────────────────────────────────

ANIMATIONS = {
    "breathe_duration":     "8s",
    "breathe_scale":        1.18,
    "ring_scale":           1.12,
    "marquee_duration":     "40s",
    "reveal_duration":      "1s",
    "reveal_ease":          "cubic-bezier(.2,.7,.2,1)",
    "hover_lift":           "-4px",
    "scroll_drop_duration": "2.4s",
    "ripple_duration":      "3s",
    "letter_spacing_anim":  "0.6em → 0em",  # quote kerning
}


# ─────────────────────────────────────────────
# DESIGN PATTERNS (structural references)
# ─────────────────────────────────────────────

DESIGN_PATTERNS = {
    "grain_overlay": {
        "description": "Faint paper grain texture over entire page using radial-gradient dots (NOT SVG feTurbulence)",
        "css": "radial-gradient(rgba(GRAIN_COLOR) 1px, transparent 1px)",
        "blend_mode": "multiply",
        "opacity": 0.55,
    },
    "nav_blend": {
        "description": "Nav uses mix-blend-mode:difference on hero, switches to solid on scroll",
        "hero_mode": "mix-blend-mode: difference",
        "scrolled_mode": "backdrop-filter: blur(14px); background: rgba(bg, .85)",
    },
    "breathing_orb": {
        "description": "Radial gradient orb that breathes (8s cycle, scale 1→1.18) in hero center",
        "variants": ["hero orb", "CTA rings", "breath rings (concentric)"],
    },
    "eyebrow_labels": {
        "description": "Section labels with copper decorative lines: ::before/::after lines + text",
        "font": "accent (italic)",
        "letter_spacing": "0.55em",
        "line_width": "50px",
    },
    "story_scroll": {
        "description": "Pinned sticky section (400vh scroll length), background images crossfade, step cards overlay",
        "card_style": "backdrop-filter: blur(8px), translucent bg",
    },
    "asymmetric_grid": {
        "description": "12-column grid with mixed span sizes (6, 4, 3) for cards",
        "hover": "invert colors (bg→ink, text→cream)",
    },
    "decorative_counter": {
        "description": "Cormorant Garamond italic numbers (01, 02, etc.) with copper color and wide letter-spacing",
    },
    "chapter_indicator": {
        "description": "Fixed bottom-left pill showing current section number + name, switches dark/light",
    },
    "scroll_progress": {
        "description": "Fixed right-edge 2px bar that fills as user scrolls",
    },
}


# ─────────────────────────────────────────────
# SECTION BLUEPRINT (what the template expects)
# ─────────────────────────────────────────────

TEMPLATE_SECTIONS = [
    {
        "id": "hero",
        "name": "Hero",
        "placeholders": [
            "HERO_IMAGE_URL",
            "BRAND_NAME",
            "BRAND_TAGLINE_SHORT",
            "HERO_EYEBROW_LEFT",
            "HERO_EYEBROW_RIGHT",
            "HERO_TITLE_LINE1",
            "HERO_TITLE_LINE2_EM",
            "HERO_SUBTITLE",
            "CTA_PRIMARY_TEXT",
            "CTA_PRIMARY_URL",
            "CTA_SECONDARY_TEXT",
            "CTA_SECONDARY_URL",
            "HERO_META_RIGHT",
            "HERO_META_RIGHT_SUB",
            "HERO_META_LEFT_QUOTE",
        ],
    },
    {
        "id": "breath",
        "name": "Opening Statement",
        "placeholders": [
            "BREATH_PILL_TEXT",
            "BREATH_BIG_WORDS_HTML",
            "BREATH_COUNTER_LEFT",
            "BREATH_COUNTER_RIGHT",
        ],
    },
    {
        "id": "story",
        "name": "Story Scroll (3-4 steps)",
        "placeholders": [
            "STORY_STEP_1_NUM", "STORY_STEP_1_TITLE_HTML", "STORY_STEP_1_BODY", "STORY_STEP_1_IMAGE",
            "STORY_STEP_2_NUM", "STORY_STEP_2_TITLE_HTML", "STORY_STEP_2_BODY", "STORY_STEP_2_IMAGE",
            "STORY_STEP_3_NUM", "STORY_STEP_3_TITLE_HTML", "STORY_STEP_3_BODY", "STORY_STEP_3_IMAGE",
        ],
    },
    {
        "id": "quote",
        "name": "Quote Section",
        "placeholders": [
            "QUOTE_TEXT_HTML",
            "QUOTE_ATTRIBUTION",
        ],
    },
    {
        "id": "philosophy",
        "name": "Philosophy / About (two-column)",
        "placeholders": [
            "PHIL_EYEBROW",
            "PHIL_LEAD_HTML",
            "PHIL_BODY_PARAGRAPHS_HTML",
            "PHIL_STAT_1_NUM", "PHIL_STAT_1_LABEL",
            "PHIL_STAT_2_NUM", "PHIL_STAT_2_LABEL",
            "PHIL_STAT_3_NUM", "PHIL_STAT_3_LABEL",
            "PHIL_STAT_4_NUM", "PHIL_STAT_4_LABEL",
        ],
    },
    {
        "id": "marquee",
        "name": "Marquee Banner",
        "placeholders": [
            "MARQUEE_ITEMS",  # pipe-separated: "word1|word2|word3|..."
        ],
    },
    {
        "id": "gallery",
        "name": "Gallery / Photos",
        "placeholders": [
            "GALLERY_TITLE_HTML",
            "GALLERY_BODY",
            "GALLERY_IMAGE_1", "GALLERY_CAPTION_1",
            "GALLERY_IMAGE_2", "GALLERY_CAPTION_2",
            "GALLERY_IMAGE_3", "GALLERY_CAPTION_3",
            "GALLERY_IMAGE_4", "GALLERY_CAPTION_4",
            "GALLERY_IMAGE_5", "GALLERY_CAPTION_5",
            "GALLERY_IMAGE_6", "GALLERY_CAPTION_6",
        ],
    },
    {
        "id": "services",
        "name": "Services / Classes Grid",
        "placeholders": [
            "SERVICES_EYEBROW",
            "SERVICES_TITLE_HTML",
            "SERVICE_1_NUM", "SERVICE_1_NAME_HTML", "SERVICE_1_DESC", "SERVICE_1_SIZE",
            "SERVICE_2_NUM", "SERVICE_2_NAME_HTML", "SERVICE_2_DESC", "SERVICE_2_SIZE",
            "SERVICE_3_NUM", "SERVICE_3_NAME_HTML", "SERVICE_3_DESC", "SERVICE_3_SIZE",
            "SERVICE_4_NUM", "SERVICE_4_NAME_HTML", "SERVICE_4_DESC", "SERVICE_4_SIZE",
            "SERVICE_5_NUM", "SERVICE_5_NAME_HTML", "SERVICE_5_DESC", "SERVICE_5_SIZE",
            "SERVICE_6_NUM", "SERVICE_6_NAME_HTML", "SERVICE_6_DESC", "SERVICE_6_SIZE",
        ],
    },
    {
        "id": "founder",
        "name": "Founder / Team Section",
        "placeholders": [
            "FOUNDER_IMAGE_URL",
            "FOUNDER_IMAGE_TAG",
            "FOUNDER_EYEBROW",
            "FOUNDER_TITLE_HTML",
            "FOUNDER_BODY_HTML",
            "FOUNDER_SIGNATURE",
        ],
    },
    {
        "id": "location",
        "name": "Location / Contact",
        "placeholders": [
            "LOC_EYEBROW",
            "LOC_TITLE_HTML",
            "LOC_BODY",
            "LOC_IMAGE_URL",
            "LOC_DETAIL_1_KEY", "LOC_DETAIL_1_VAL",
            "LOC_DETAIL_2_KEY", "LOC_DETAIL_2_VAL",
            "LOC_DETAIL_3_KEY", "LOC_DETAIL_3_VAL",
            "LOC_DETAIL_4_KEY", "LOC_DETAIL_4_VAL",
        ],
    },
    {
        "id": "cta",
        "name": "Final CTA",
        "placeholders": [
            "CTA_EYEBROW",
            "CTA_TITLE_HTML",
            "CTA_BODY",
            "CTA_BUTTON_TEXT",
            "CTA_BUTTON_URL",
            "CTA_PHONE",
        ],
    },
    {
        "id": "footer",
        "name": "Footer",
        "placeholders": [
            "FOOTER_BRAND_NAME",
            "FOOTER_BRAND_SUB",
            "FOOTER_TAGLINE",
            "FOOTER_COL1_TITLE", "FOOTER_COL1_LINKS_HTML",
            "FOOTER_COL2_TITLE", "FOOTER_COL2_LINKS_HTML",
            "FOOTER_COL3_TITLE", "FOOTER_COL3_CONTENT_HTML",
            "FOOTER_BOTTOM_LEFT",
            "FOOTER_BOTTOM_RIGHT",
        ],
    },
]


# ─────────────────────────────────────────────
# HELPER: Get all placeholder names
# ─────────────────────────────────────────────

def get_all_placeholders() -> list[str]:
    """Return flat list of all placeholder names across all sections."""
    result = []
    for section in TEMPLATE_SECTIONS:
        result.extend(section["placeholders"])
    return result


def get_css_variables(palette_id: str = "warm_editorial") -> str:
    """Generate CSS :root block from a palette."""
    palette = PALETTES[palette_id]
    lines = [":root{"]
    for var_name, value in palette["colors"].items():
        lines.append(f"  {var_name}: {value};")
    lines.append("}")
    return "\n".join(lines)


def get_font_links(preset_id: str = "heritage") -> str:
    """Return the Google Fonts <link> tag for a preset."""
    if preset_id in FONTUP_PRESETS:
        return get_fontup_font_faces(preset_id)

    preset = FONT_PRESETS[preset_id]
    return f'<link href="{preset["google_fonts_url"]}" rel="stylesheet">'


def _fontup_font_file(family: str, weight_name: str) -> str | None:
    path = os.path.join(
        FONTUP_BUNDLE_DIR,
        family,
        f"{family} - For Web",
        f"{family} - {weight_name}",
        f"{family} - {weight_name}.woff2",
    )
    if os.path.exists(path):
        return path
    return None


def get_fontup_font_faces(preset_id: str) -> str:
    """Return local @font-face rules for a Fontup preset."""
    preset = FONTUP_PRESETS[preset_id]
    families = {
        preset["display_family"],
        preset["body_family"],
        preset["accent_family"],
    }
    lines = ["<style>"]
    for family in sorted(families):
        for weight_name, weight in FONTUP_FONT_WEIGHTS.items():
            font_path = _fontup_font_file(family, weight_name)
            if not font_path:
                continue
            lines.extend([
                "@font-face{",
                f"  font-family: '{family}';",
                f"  src: url('{font_path}') format('woff2');",
                f"  font-weight: {weight};",
                "  font-style: normal;",
                "  font-display: swap;",
                "}",
            ])
    lines.append("</style>")
    return "\n".join(lines)


def get_font_preset_css_stack(preset_id: str) -> dict:
    """Return CSS font-family stacks for Google or Fontup presets."""
    if preset_id in FONTUP_PRESETS:
        preset = FONTUP_PRESETS[preset_id]
        return {
            "display": f'"{preset["display_family"]}", "Assistant", sans-serif',
            "body": f'"{preset["body_family"]}", "Assistant", system-ui, sans-serif',
            "accent": f'"{preset["accent_family"]}", "Assistant", sans-serif',
        }
    return FONT_PRESETS[preset_id]["fonts"]


def select_fontup_preset_for_brand(creative_brief: str = "", fallback: str = "fontup_wellness") -> str:
    """Pick a local Hebrew Fontup preset based on business category and brand language."""
    text = (creative_brief or "").lower()
    if any(term in text for term in ["yoga", "יוגה", "wellness", "spa", "ספא", "therapy", "טיפול", "coach", "coaching", "מאמן", "מאמנת"]):
        return "fontup_wellness"
    if any(term in text for term in ["law", "legal", "lawyer", "finance", "financial", "insurance", "real estate", "clinic", "doctor", "עורך", "משפט", "פיננס", "ביטוח", "נדלן", "מרפאה", "רופא"]):
        return "fontup_business"
    if any(term in text for term in ["industrial", "manufacturing", "engineering", "logistics", "software", "tech", "3d", "plastic", "printing", "תעש", "ייצור", "הנדס", "לוגיסט", "תוכנה", "טכנולוג"]):
        return "fontup_technical"
    if any(term in text for term in ["food", "wine", "winery", "farm", "organic", "eco", "restaurant", "cafe", "אוכל", "יין", "יקב", "חקלא", "אורגני", "מסעד", "קפה"]):
        return "fontup_natural"
    if any(term in text for term in ["agency", "studio", "design", "fashion", "event", "creative", "סטודיו", "עיצוב", "אופנה", "אירוע", "קריאייטיב"]):
        return "fontup_creative"
    if any(term in text for term in ["culture", "gallery", "art", "hotel", "boutique", "hospitality", "תרבות", "גלר", "אמנות", "מלון", "בוטיק"]):
        return "fontup_editorial"
    return fallback


# ─────────────────────────────────────────────
# SELECTION GUIDANCE (for the analyzer/architect)
# ─────────────────────────────────────────────

PALETTE_SELECTION_GUIDE = """
When selecting a palette, consider the brand's industry and mood:
- Wellness, yoga, spa, hospitality, personal brands → warm_editorial
- Tech, SaaS, consulting, medical, fintech → cool_minimal
- Food, agriculture, eco-brands, artisan, organic → earthy_natural
- Nightlife, fashion, luxury, creative agencies → bold_dark
- Engineering, industrial, manufacturing, 3D printing, heavy business → swiss_industrial

If the original site already has a strong color identity, extract those colors
and create a custom palette following the same variable structure.
"""

FONT_SELECTION_GUIDE = """
For Hebrew sites (RTL), ONLY use these presets — they all support Hebrew:
- heritage: Frank Ruhl Libre + Heebo (warm, editorial, premium)
- modern: IBM Plex Sans Hebrew + Assistant (clean, tech, modern)
- editorial: Bellefair + Rubik (elegant, literary)
- technical_swiss: Archivo + IBM Plex Mono + Assistant (rigid, technical, industrial)

When the local Fontup Bundle is available, prefer these local Hebrew presets over Google Fonts:
- fontup_wellness: FUP Tzofia + FUP Hatzor for yoga, wellness, spa, therapy, coaching
- fontup_business: FUP Caesarea + FUP Katamon for law, finance, real estate, clinics, consulting
- fontup_technical: FUP Hatzor + FUP Tzalmon for industrial, tech, manufacturing, logistics
- fontup_natural: FUP Katlav + FUP Eshel for food, wine, farms, organic, artisan
- fontup_creative: FUP Chiune + FUP Naftali for agencies, studios, fashion, events
- fontup_editorial: FUP Savyon + FUP Tzalmon for culture, hospitality, galleries, premium local brands

NEVER use Latin-only fonts (Playfair Display, Cormorant, etc.) for Hebrew headlines.
"""

# ─────────────────────────────────────────────
# VISUAL ARCHETYPES LIBRARY (v3 Modular Components)
# ─────────────────────────────────────────────

VISUAL_ARCHETYPES = {
    "hero-cinematic": {
        "id": "hero-cinematic",
        "name": "Cinematic Split Hero",
        "description": "Generous split hero layout. Masterful display typography on the right, large portrait/cinematic landscape visual on the left with subtle light overlays and magnetic action buttons. Best for professional coaching, creative agencies, personal brands.",
    },
    "hero-statement": {
        "id": "hero-statement",
        "name": "Typographic Statement Hero",
        "description": "Massive Archivo/Neue Haas display type, Swiss modular alignment, bracket-framed technical metadata [UNIT/PM-27], crosshairs, and minimal clean framing. Ideal for Swiss Industrial or bold minimalist tech brands.",
    },
    "hero-full-media": {
        "id": "hero-full-media",
        "name": "Cinematic Screen Media Hero",
        "description": "Full-bleed background visual (video or premium image) with custom vertical linear gradients and radial vignette overlays. Concentric breathing circle effects or floating orbs behind centered elegant display typography. Best for luxury retreats, premium wineries, organic wellness.",
    },
    "bento-services": {
        "id": "bento-services",
        "name": "Asymmetric Bento Grid",
        "description": "12-column grid utilizing mixed visual sizes (cards spanning 6, 4, or 3 columns). Enforces hover states like micro-invert (background turns ink black, text turns cream) or image zoom on mouse-enter. Displays details dynamically.",
    },
    "sticky-timeline": {
        "id": "sticky-timeline",
        "name": "Story Staggered Timeline",
        "description": "A scroll-staggered timeline path (for methods, history, or steps). Pinned scrolling structure where descriptions stack on one side and premium material background images crossfade or scale up on scroll. Includes large decorative numbers.",
    },
    "horizontal-gallery": {
        "id": "horizontal-gallery",
        "name": "Sticky Horizontal Scroll Gallery",
        "description": "A horizontal timeline of landscape photos that slide right-to-left as the user scrolls vertically down. Images utilize scale-reveal parallax movement and are styled with elegant serif typography captions.",
    },
    "technical-specs": {
        "id": "technical-specs",
        "name": "Swiss Blueprint Specifications Grid",
        "description": "Rigid layout outlined by 1px solid ink lines mimicking blueprint sheets. Groups technical details, numeric stats, process lists, and certifications. Adorned with crosshair (+) intersections and monospace data labels.",
    },
    "founder-editorial": {
        "id": "founder-editorial",
        "name": "Warm Editorial Team Split",
        "description": "Overlapping asymmetric elements with high negative space. Deep story copy on one side, and a beautiful material portrait of the founder/team on the other, signed with elegant display typography.",
    },
    "contact-minimal": {
        "id": "contact-minimal",
        "name": "Frosted Glass Booking Form",
        "description": "Double-column split layout. Left side provides active detail frames (Address, Phone, Email, Hours) outlined in line borders. Right side hosts the booking form inside a backdrop-blurred glass container with sleek, high-contrast action buttons.",
    }
}
