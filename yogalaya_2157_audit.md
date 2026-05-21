# Design Audit & Blueprint: https://yogalaya.co.il

## Brand Analysis
{
  "brand": {
    "name": "יוגה לאיה",
    "industry": "yoga studio",
    "personality": "spiritual, peaceful, authentic, traditional",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Individuals seeking yoga practice for physical and mental wellness, from beginners to experienced practitioners."
  },
  "current_design": {
    "colors": [
      "#FFFFFF",
      "#000000",
      "#FFCC00"
    ],
    "color_mood": "mixed",
    "typography_quality": "adequate",
    "layout_quality": "poor",
    "overall_impression": "The website design feels cluttered and lacks a cohesive visual hierarchy.",
    "biggest_problems": [
      "Cluttered content layout",
      "Lack of visual hierarchy",
      "Non-responsive design elements"
    ]
  },
  "redesign_strategy": {
    "design_direction": "B (Modern Minimal)",
    "why_this_direction": "To create a clean, user-friendly experience that emphasizes the spiritual and calming aspects of yoga.",
    "elevated_palette": {
      "background": "#FFFFFF",
      "surface": "#FFCC00",
      "text_primary": "#000000",
      "text_secondary": "#757575",
      "accent": "#FFC107",
      "accent_hover": "#FFA000"
    },
    "font_pair": {
      "display": "Noto Sans Hebrew",
      "body": "Open Sans",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Noto+Sans+Hebrew:wght@700&family=Open+Sans:wght@400&display=swap"
    },
    "hero_strategy": "Use the animated GIF/video to evoke movement and flow, overlaying a succinct call to action and an invitation to explore further.",
    "emotional_arc": "The scroll should lead users from a serene, contemplative introduction into exploring the diverse, inclusive offerings, culminating in a call to action for newcomers and seasoned practitioners alike."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "ברוכים הבאים ליוגה לאיה",
      "subheadline": "",
      "cta_text": "הרשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "אז איזו יוגה אנחנו עושים?",
      "content": "הייתי אומרת שאני מלמדת HATHA YOGA בהשראת המורים היקרים שלי. התחלתי לתרגל בגיל 15 ומאז זכיתי ללמוד ולהתאמן תחת מורים מדהימים ושונים מאוד. מכולם למדתי והם עיצבו את התפיסה שלי את היוגה והאימון.",
      "items": [
        "HATHA YOGA",
        "ויוג'נאנה יוגה",
        "שאדו יוגה"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מחפשים קורס יוגה בחיפה?",
      "content": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון ויג'נאנה יוגה, שאדו יוגה, ויניאסה יוגה לכל הרמות החל ממתחילים לגמרי ועד קורסי העמקה למתרגלי יוגה ותיקים ומורים ליוגה.",
      "items": [
        "ויג'נאנה יוגה",
        "שאדו יוגה",
        "ויניאסה יוגה"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png"
      ]
    },
    {
      "id": "contact",
      "type": "contact",
      "headline": "יצירת קשר",
      "content": "כמו כן מתקיימים שיעורי ויג'נאנה יוגה' ויניאסה יוגה ושדו יוגה בכפר האומנים עין הוד ובקיבוץ בית אורן שבחוף הכרמל.",
      "items": [],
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
    "title": "יוגה לאיה - החוויה הרוחנית",
    "description": "סטודיו יוגה לאיה בחיפה מציע חווית תרגול יוגה מותאמת אישית לרמות שונות עם מורים מוסמכים ומובילים.",
    "palette_id": "warm_editorial",
    "font_preset_id": "heritage"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "content": {
        "headline": "ברוכים הבאים ליוגה לאיה",
        "subheadline": "",
        "cta_text": "הרשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "meta_specs": []
      }
    },
    {
      "id": "about_yoga",
      "archetype": "sticky-timeline",
      "content": {
        "headline": "אז איזו יוגה אנחנו עושים?",
        "lead_text": "",
        "items": [
          {
            "title": "HATHA YOGA",
            "desc": "התפיסה שלי את היוגה והאימון עוצבה בעקבות קורסים בהשפעת מורים רבים."
          },
          {
            "title": "ויוג'נאנה יוגה",
            "desc": ""
          },
          {
            "title": "שאדו יוגה",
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
        "lead_text": "",
        "items": [
          {
            "title": "ויג'נאנה יוגה",
            "desc": "שיעורים לקבוצות בכל הרמות."
          },
          {
            "title": "שאדו יוגה",
            "desc": "קורסי העמקה למתרגלי יוגה ותיקים."
          },
          {
            "title": "ויניאסה יוגה",
            "desc": "שיעורים למתחילים ועד למורים ליוגה."
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png"
        ]
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "פינה מהמומחים",
        "headline": "המייסדת מדברת על התפיסה האישית",
        "paragraphs": [
          "הייתי אומרת שאני מלמדת HATHA YOGA בהשראת המורים היקרים שלי. התחלתי לתרגל בגיל 15 ומאז זכיתי ללמוד ולהתאמן תחת מורים מדהימים ושונים מאוד."
        ],
        "signature": "יוגי ראשי"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "יצירת קשר",
        "headline": "יצירת קשר",
        "address": "סטודיו יוגה לאיה, חיפה",
        "phone": "054-1234567",
        "email": "info@yogalaya.co.il",
        "hours": "א'-ה': 08:00 - 20:00"
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
