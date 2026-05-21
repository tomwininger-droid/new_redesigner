# Design Audit & Blueprint: https://yogalaya.co.il

## Brand Analysis
{
  "brand": {
    "name": "יוגה לאיה",
    "industry": "Yoga studio",
    "personality": "Calm, spiritual, balanced, personal",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Individuals seeking relaxation and balance, busy professionals, families in the Haifa area"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#f4f4f4",
      "#333333"
    ],
    "color_mood": "mixed",
    "typography_quality": "adequate",
    "layout_quality": "poor",
    "overall_impression": "Overwhelming text with an uninspiring layout; lacks visual hierarchy.",
    "biggest_problems": [
      "Lack of visual hierarchy",
      "Over-reliance on text",
      "Poor image quality and use"
    ]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury)",
    "why_this_direction": "To convey a sense of calm, quality, and sophistication aligned with yoga's spiritual and physical benefits.",
    "elevated_palette": {
      "background": "#ffffff",
      "surface": "#f4f4f4",
      "text_primary": "#333333",
      "text_secondary": "#888888",
      "accent": "#6aa34b",
      "accent_hover": "#558c37"
    },
    "font_pair": {
      "display": "Playfair Display",
      "body": "Lato",
      "google_fonts_url": "https://fonts.googleapis.com/css?family=Playfair+Display:wght@700|Lato:wght@400&display=swap"
    },
    "hero_strategy": "Use the animated GIF as a hero background for a dynamic and inviting first impression.",
    "emotional_arc": "From tranquility and personal exploration to empowerment and community connection."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "ברוכים הבאים ליוגה לאיה",
      "subheadline": "\"יוגה היא הגבלת תנודות התודעה…\"",
      "cta_text": "הרשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "אז איזו יוגה אנחנו עושים?",
      "content": "הייתי אומרת שאני מלמדת HATHA YOGA בהשראת המורים היקרים שלי...",
      "items": [
        "HATHA YOGA",
        "ויג'נאנה יוגה"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מחפשים קורס יוגה בחיפה?",
      "content": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון...",
      "items": [
        "שיעורי יוגה לילדים",
        "שיעורי יוגה לתינוקות"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    }
  ]
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "יוגה לאיה - הדרך לשלווה ואיזון",
    "description": "יוגה לאיה הוא סטודיו יוגה בחיפה שמתמקד בשלווה, איזון ורוגע. הצטרפו לשיעורי יוגה עם מדריכים מנוסים.",
    "palette_id": "warm_editorial",
    "font_preset_id": "heritage"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "content": {
        "headline": "ברוכים הבאים ליוגה לאיה",
        "subheadline": "\"יוגה היא הגבלת תנודות התודעה…\"",
        "cta_text": "הרשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "meta_specs": []
      }
    },
    {
      "id": "about",
      "archetype": "sticky-timeline",
      "content": {
        "headline": "אז איזו יוגה אנחנו עושים?",
        "lead_text": "",
        "items": [
          {
            "title": "HATHA YOGA",
            "desc": "הייתי אומרת שאני מלמדת HATHA YOGA בהשראת המורים היקרים שלי..."
          },
          {
            "title": "ויג'נאנה יוגה",
            "desc": ""
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
        ]
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "content": {
        "headline": "מחפשים קורס יוגה בחיפה?",
        "lead_text": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון...",
        "items": [
          {
            "title": "שיעורי יוגה לילדים",
            "desc": ""
          },
          {
            "title": "שיעורי יוגה לתינוקות",
            "desc": ""
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
        ]
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "אודות",
        "headline": "הסיפור של יוגה לאיה",
        "paragraphs": [
          "הייתי אומרת שאני מלמדת HATHA YOGA בהשראת המורים היקרים שלי..."
        ],
        "signature": "לאיה"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "יצירת קשר",
        "headline": "צרו קשר",
        "address": "חיפה, ישראל",
        "phone": "123-456789",
        "email": "info@yogalaya.co.il",
        "hours": "ראשון-חמישי: 08:00-20:00, שישי: 08:00-14:00"
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
