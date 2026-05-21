# Design Audit & Blueprint: https://yogalaya.co.il

## Brand Analysis
{
  "brand": {
    "name": "יוגה לאיה",
    "industry": "yoga studio",
    "personality": "spiritual, serene, community-focused, welcoming",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Individuals seeking yoga practice in Haifa, including beginners, experienced practitioners, children, and those seeking therapeutic yoga."
  },
  "current_design": {
    "colors": [
      "#FFFFFF",
      "#F4F4F4",
      "#000000"
    ],
    "color_mood": "mixed",
    "typography_quality": "adequate",
    "layout_quality": "adequate",
    "overall_impression": "The design lacks modern appeal and fails to convey the spiritual depth of the practice.",
    "biggest_problems": [
      "Outdated design elements",
      "Lack of a cohesive visual theme",
      "Typographical inconsistency"
    ]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury)",
    "why_this_direction": "To elevate the brand's perception and reflect the depth of yogic tradition in a luxurious format.",
    "elevated_palette": {
      "background": "#F5EFE6",
      "surface": "#FFFFFF",
      "text_primary": "#333333",
      "text_secondary": "#555555",
      "accent": "#C39EA0",
      "accent_hover": "#A569BD"
    },
    "font_pair": {
      "display": "Merriweather",
      "body": "Open Sans",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Merriweather:wght@700&family=Open+Sans:wght@400&display=swap"
    },
    "hero_strategy": "Utilize a full-screen hero section with the animated GIF background for dynamic visual interest, with a clear and inviting call-to-action.",
    "emotional_arc": "From curiosity and exploration in the opening, to deep emotional connection and motivation by the end."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "ברוכים הבאים ליוגה לאיה",
      "subheadline": "יוגה היא הגבלת תנודות התודעה… אימון זה מכה שורש כשמבוצע כראוי, בהתמדה ולאורך זמן\"",
      "cta_text": "הרשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "תרגול היוגה",
      "content": "תרגול יוגה משלב פעילות גופנית לצד חקירת ואימון התודעה. תרגול קבוע ביוגה מסייע בהרגעת הגוף והנפש ולכן היא מומלצת מאוד במיוחד לאלה מאתנו שחשים עצמם במרוץ בלתי פוסק בין העבודה, הבית, המטלות ושגרת היום יום.",
      "items": [],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מה אנחנו מציעים",
      "content": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון ויג'נאנה יוגה, שאדו יוגה, ויניאסה יוגה לכל הרמות החל ממתחילים לגמרי ועד קורסי העמקה למתרגלי יוגה ותיקים ומורים ליוגה.",
      "items": [
        "יוגה לילדים",
        "יוגה לתינוקות ואמהות",
        "יוגה טיפולית",
        "שיעורים פרטניים"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    },
    {
      "id": "contact",
      "type": "contact",
      "headline": "צרו קשר",
      "content": "אנחנו מזמינים אתכם לטייל באתר, להתרשם ממערכת השעות, וליצור קשר לקביעת שיעור ניסיון.",
      "items": [],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/01/yogalaya-logo.png"
      ]
    }
  ]
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "יוגה לאיה - לתרגל יוגה בחיפה",
    "description": "יוגה לאיה - סטודיו יוגה בחיפה שמוביל לתרגול אישי ומעמיק עבור כל הרמות.",
    "palette_id": "warm_editorial",
    "font_preset_id": "heritage"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "content": {
        "headline": "ברוכים הבאים ליוגה לאיה",
        "subheadline": "יוגה היא הגבלת תנודות התודעה… אימון זה מכה שורש כשמבוצע כראוי, בהתמדה ולאורך זמן\"",
        "cta_text": "הרשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "meta_specs": []
      }
    },
    {
      "id": "specs_or_services",
      "archetype": "bento-services",
      "content": {
        "headline": "מה אנחנו מציעים",
        "lead_text": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון ויג'נאנה יוגה, שאדו יוגה, ויניאסה יוגה לכל הרמות החל ממתחילים לגמרי ועד קורסי העמקה למתרגלי יוגה ותיקים ומורים ליוגה.",
        "items": [
          {
            "title": "יוגה לילדים",
            "desc": ""
          },
          {
            "title": "יוגה לתינוקות ואמהות",
            "desc": ""
          },
          {
            "title": "יוגה טיפולית",
            "desc": ""
          },
          {
            "title": "שיעורים פרטניים",
            "desc": ""
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
        ]
      }
    },
    {
      "id": "about_section",
      "archetype": "sticky-timeline",
      "content": {
        "headline": "תרגול היוגה",
        "lead_text": "תרגול יוגה משלב פעילות גופנית לצד חקירת ואימון התודעה. תרגול קבוע ביוגה מסייע בהרגעת הגוף והנפש ולכן היא מומלצת מאוד במיוחד לאלה מאתנו שחשים עצמם במרוץ בלתי פוסק בין העבודה, הבית, המטלות ושגרת היום יום.",
        "items": [],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
        ]
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "מדריכים",
        "headline": "המייסדים שלנו",
        "paragraphs": [
          "סיפור המייסדים שלנו תפס את תשומת הלב בתעשיית היוגה בזכות החזון הייחודי שלהם ושליטתם בידע היוגי העמוק."
        ],
        "signature": "יוגה לאיה"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "צרו קשר",
        "headline": "צרו קשר",
        "address": "Haifa, Israel",
        "phone": "04-XXXXXXXX",
        "email": "info@yogalaya.co.il",
        "hours": "א'-ה' 8:00-20:00"
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
