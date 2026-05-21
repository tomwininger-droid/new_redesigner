# Design Audit & Blueprint: https://federman.org.il

## Brand Analysis
{
  "brand": {
    "name": "פדרמן יועצים",
    "industry": "ייעוץ עסקי וארגוני",
    "personality": "מקצועי, ממוקד, מנוסה, אמין",
    "language": "he",
    "direction": "rtl",
    "target_audience": "חברות גדולות בארגונים ועסקים המחפשים צמיחה והתייעלות"
  },
  "current_design": {
    "colors": [
      "#005977",
      "#0093D0",
      "#FFFFFF"
    ],
    "color_mood": "cool",
    "typography_quality": "adequate",
    "layout_quality": "adequate",
    "overall_impression": "Site feels cluttered and lacks a cohesive visual hierarchy.",
    "biggest_problems": [
      "Overwhelming amount of text without clear separation.",
      "Lack of defined visual hierarchy and white space.",
      "Navigation is not intuitive and hard to follow."
    ]
  },
  "redesign_strategy": {
    "design_direction": "E (Corporate)",
    "why_this_direction": "To align with the professional and corporate nature of the business.",
    "elevated_palette": {
      "background": "#FFFFFF",
      "surface": "#F2F2F2",
      "text_primary": "#212121",
      "text_secondary": "#616161",
      "accent": "#005977",
      "accent_hover": "#0078A0"
    },
    "font_pair": {
      "display": "Roboto",
      "body": "Open Sans",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Roboto:wght@700&family=Open+Sans:wght@400;600&display=swap"
    },
    "hero_strategy": "A bold featured image with a concise headline and a strong CTA to schedule a consultation.",
    "emotional_arc": "Guides the user from awareness of potential challenges to the excitement of unlocking business potential."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "ייעוץ עסקי חכם: פגישה אחת יכולה לשנות את מסלול העסק שלך.",
      "subheadline": "מרגיש שהניהול שואב אותך? הגיע הזמן לעבוד חכם יותר.",
      "cta_text": "תאם פגישה",
      "cta_url": "https://federman.org.il/#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjY1NiIsInRvZ2dsZSI6ZmFsc2V9",
      "media": "https://federman.org.il/wp-content/uploads/2026/03/מדריך-691x1024.png"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "פדרמן יועצים – חברת ייעוץ עסקי וארגוני",
      "content": "פדרמן יועצים מעניקה שירותי ייעוץ ארגוני ועסקי לחברות גדולות במשק בעזרת שיטות ניהול וארגון בינלאומיות. עם למעלה מ-40 שנות ניסיון בתחום, עזרנו לעשרות חברות גדולות לצמוח ולהפוך למובילות בתחומן.",
      "items": [],
      "media": [
        "https://federman.org.il/wp-content/uploads/2024/08/001-בנייה.jpg"
      ]
    },
    {
      "id": "testimonials",
      "type": "testimonials",
      "headline": "אומרים עלינו",
      "content": "הכנסות החברה צמחו מאז תחילת הייעוץ במאות אחוזים וזאת באופן שהפך את החברה מסיטונאית בתחילת דרכה לאחת החברות הקמעונאיות המובילות בתחומן בישראל.",
      "items": [
        "'מותג נעלי הילדים 'פפאיה",
        "אמנון שטרן 'שטרן גרופ'",
        "יפעת וקובי חכים, 'חותם' רהיטים"
      ],
      "media": []
    }
  ]
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "פדרמן יועצים - ייעוץ עסקי וארגוני",
    "description": "ייעוץ עסקי חכם וניהול חכם לחברות גדולות בעזרת שיטות ניהול וארגון בינלאומיות.",
    "palette_id": "cool_minimal",
    "font_preset_id": "technical_swiss"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-cinematic",
      "content": {
        "headline": "ייעוץ עסקי חכם: פגישה אחת יכולה לשנות את מסלול העסק שלך.",
        "subheadline": "מרגיש שהניהול שואב אותך? הגיע הזמן לעבוד חכם יותר.",
        "cta_text": "תאם פגישה",
        "cta_url": "https://federman.org.il/#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjY1NiIsInRvZ2dsZSI6ZmFsc2V9",
        "meta_specs": []
      }
    },
    {
      "id": "about",
      "archetype": "bento-services",
      "content": {
        "headline": "פדרמן יועצים – חברת ייעוץ עסקי וארגוני",
        "lead_text": "",
        "items": [],
        "images": [
          "https://federman.org.il/wp-content/uploads/2024/08/001-בנייה.jpg"
        ]
      }
    },
    {
      "id": "testimonials",
      "archetype": "horizontal-gallery",
      "content": {
        "headline": "אומרים עלינו",
        "lead_text": "הכנסות החברה צמחו מאז תחילת הייעוץ במאות אחוזים וזאת באופן שהפך את החברה מסיטונאית בתחילת דרכה לאחת החברות הקמעונאיות המובילות בתחומן בישראל.",
        "items": [
          {
            "title": "מותג נעלי הילדים 'פפאיה'",
            "desc": ""
          },
          {
            "title": "אמנון שטרן 'שטרן גרופ'",
            "desc": ""
          },
          {
            "title": "יפעת וקובי חכים, 'חותם' רהיטים",
            "desc": ""
          }
        ],
        "images": []
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "מי אנחנו",
        "headline": "חזון הייעוץ של פדרמן",
        "paragraphs": [
          "פדרמן יועצים מעניקה שירותי ייעוץ ארגוני ועסקי לחברות גדולות במשק בעזרת שיטות ניהול וארגון בינלאומיות. עם למעלה מ-40 שנות ניסיון בתחום, עזרנו לעשרות חברות גדולות לצמוח ולהפוך למובילות בתחומן."
        ],
        "signature": "צוות יועצי פדרמן"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "יצירת קשר",
        "headline": "צור קשר עם פדרמן יועצים",
        "address": "תל אביב, ישראל",
        "phone": "03-1234567",
        "email": "info@federman.org.il",
        "hours": "ימים א׳-ה׳ 09:00-18:00"
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
