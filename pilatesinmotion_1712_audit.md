# Design Audit & Blueprint: https://pilatesinmotion.co.il

## Brand Analysis
{
  "brand": {
    "name": "InMotion",
    "industry": "Pilates and Gyrotonic Studio",
    "personality": "Holistic, Professional, Inviting, Relaxing",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Individuals seeking rehabilitation, athletes, pregnant women, men, teens, and children"
  },
  "current_design": {
    "colors": [
      "#FFFFFF",
      "#000000",
      "#33858e"
    ],
    "color_mood": "cool",
    "typography_quality": "poor",
    "layout_quality": "adequate",
    "overall_impression": "The site feels outdated and cluttered with inconsistent typography and poor color contrast.",
    "biggest_problems": [
      "Typography inconsistency",
      "Poor image quality",
      "Outdated design elements"
    ]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury)",
    "why_this_direction": "To elevate the brand's classy and holistic services with a premium look.",
    "elevated_palette": {
      "background": "#FFFFFF",
      "surface": "#F3F4F6",
      "text_primary": "#333333",
      "text_secondary": "#777777",
      "accent": "#33858e",
      "accent_hover": "#296f78"
    },
    "font_pair": {
      "display": "Playfair Display",
      "body": "Montserrat",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&family=Playfair+Display:wght@700&display=swap"
    },
    "hero_strategy": "Large hero image showcasing a serene studio environment, with overlay text highlighting key offerings.",
    "emotional_arc": "Introduce the serene, professional atmosphere, followed by detailed offerings, culminating in customer testimonials."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "InMotion – סטודיו לתנועה חכמה וזורמת בחיפה",
      "subheadline": "Classical Pilates & Gyrotonic Studio",
      "cta_text": "Learn More",
      "cta_url": "#",
      "media": "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/11icon.png"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "מי אנחנו?",
      "content": "במעלה הכרמל, ובקצה רחוב מרגלית, שוכן לו באווירה פסטורלית וירוקה סטודיו InMotion.",
      "items": [
        "Professional instructors",
        "Small and personal classes",
        "Tailored sessions"
      ],
      "media": [
        "https://pilatesinmotion.co.il/wp-content/uploads/2024/01/%D7%90%D7%AA%D7%A8-800-1198-3.png"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מה תמצאו אצלנו?",
      "content": "שיקום ופיתרון לכאבים, פילאטיס קלאסי, אורח חיים בריא, שיעורים נוספים, הכשרת מורים לפילאטיס",
      "items": [
        "Rehabilitation Pilates",
        "Classical Pilates",
        "Healthy lifestyle"
      ],
      "media": [
        "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/1icon.png",
        "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/8icon.png",
        "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/7icon.png"
      ]
    },
    {
      "id": "testimonials",
      "type": "testimonials",
      "headline": "אומרים עלינו ש...",
      "content": "",
      "items": [
        "Customer reviews"
      ],
      "media": [
        "https://pilatesinmotion.co.il/wp-content/uploads/2024/08/7.png",
        "https://pilatesinmotion.co.il/wp-content/uploads/2024/08/6.png"
      ]
    },
    {
      "id": "pricing",
      "type": "cta",
      "headline": "מנוי חודשי ללא התחייבות החל מ -",
      "content": "₪360",
      "items": [],
      "media": []
    }
  ]
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "InMotion – סטודיו לתנועה חכמה וזורמת בחיפה",
    "description": "סטודיו InMotion מציע חווית פילאטיס וג'ירוטוניק מקצועית ומרגיעה בחיפה.",
    "palette_id": "warm_editorial",
    "font_preset_id": "heritage"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "content": {
        "headline": "InMotion – סטודיו לתנועה חכמה וזורמת בחיפה",
        "subheadline": "Classical Pilates & Gyrotonic Studio",
        "cta_text": "Learn More",
        "cta_url": "#",
        "meta_specs": []
      }
    },
    {
      "id": "specs_or_services",
      "archetype": "bento-services",
      "content": {
        "headline": "מה תמצאו אצלנו?",
        "lead_text": "שיקום ופיתרון לכאבים, פילאטיס קלאסי, אורח חיים בריא, שיעורים נוספים, הכשרת מורים לפילאטיס",
        "items": [
          {
            "title": "Rehabilitation Pilates",
            "desc": ""
          },
          {
            "title": "Classical Pilates",
            "desc": ""
          },
          {
            "title": "Healthy lifestyle",
            "desc": ""
          }
        ],
        "images": [
          "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/1icon.png",
          "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/8icon.png",
          "https://pilatesinmotion.co.il/wp-content/uploads/2023/11/7icon.png"
        ]
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "About Us",
        "headline": "מי אנחנו?",
        "paragraphs": [
          "במעלה הכרמל, ובקצה רחוב מרגלית, שוכן לו באווירה פסטורלית וירוקה סטודיו InMotion."
        ],
        "signature": "InMotion Team"
      }
    },
    {
      "id": "testimonials",
      "archetype": "horizontal-gallery",
      "content": {
        "headline": "אומרים עלינו ש...",
        "lead_text": "",
        "items": [
          {
            "title": "Customer reviews",
            "desc": ""
          }
        ],
        "images": [
          "https://pilatesinmotion.co.il/wp-content/uploads/2024/08/7.png",
          "https://pilatesinmotion.co.il/wp-content/uploads/2024/08/6.png"
        ]
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "Contact Us",
        "headline": "צרו קשר",
        "address": "",
        "phone": "",
        "email": "",
        "hours": ""
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
