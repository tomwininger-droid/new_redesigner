# Design Audit & Blueprint: https://up-link.co.il

## Brand Analysis
{
  "brand": {
    "name": "Up-Link Networks / אפ-לינק",
    "industry": "IT service provider for small and medium businesses",
    "personality": "professional, reliable, experienced, innovative",
    "language": "he",
    "direction": "rtl",
    "target_audience": "עסקים קטנים ובינוניים בישראל המחפשים פתרונות מחשוב ותמיכה טכנית מקצועית"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#0056b3",
      "#000000"
    ],
    "color_mood": "mixed",
    "typography_quality": "adequate",
    "layout_quality": "poor",
    "overall_impression": "העיצוב נראה עמוס, מיושן וחסר היררכיה ויזואלית ברורה שמקשה על הניווט והבנת המסרים.",
    "biggest_problems": [
      "עומס תוכן וטקסט ללא פיצול ויזואלי מובחן",
      "חוסר בהיררכיה טיפוגרפית ובמרחבים נשימים בין החלקים השונים",
      "עיצוב מיושן שאינו משדר את המקצועיות והחדשנות של החברה"
    ]
  },
  "redesign_strategy": {
    "design_direction": "D (Israeli Service)",
    "why_this_direction": "כיוון זה משלב אמינות, שירותיות ומקצועיות תוך שימור נגיעות מהעיצוב הקיים והדגשת הערך המוסף של החברה.",
    "elevated_palette": {
      "background": "#ffffff",
      "surface": "#f7f7f7",
      "text_primary": "#222222",
      "text_secondary": "#555555",
      "accent": "#0056b3",
      "accent_hover": "#003d80"
    },
    "font_pair": {
      "display": "Rubik",
      "body": "Assistant",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Assistant:wght@400;600&family=Rubik:wght@500;700&display=swap"
    },
    "hero_strategy": "הגדרת אזור גיבור רחב עם רקע בהיר/תמונה מחדשת, טקסט כותרת בולט עם המסר הערכי של החברה וכפתור קריאה לפעולה ברור ליצירת קשר דרך וואטסאפ.",
    "emotional_arc": "האתר יוביל את הגולש מהיכרות תחילה עם ערכי החברה וניסיונה הרב, דרך הצגת שירותים מגוונים ועד קריאה לסגירת מעגל עם פנייה אישית לקבלת שירות מקצועי ומיידי."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "שירותי מחשוב לעסקים קטנים ובינוניים",
      "subheadline": "פתרונות מחשוב מתקדמים לעסקים | תמיכה טכנית | שירותיענן | תשתיות תקשורת",
      "cta_text": "וואטסאפ עם מומחה",
      "cta_url": "https://api.whatsapp.com/send?phone=97235533070&text=%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%94%D7%AA%D7%99%D7%99%D7%A2%D7%A5",
      "media": "generate"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "ברוכים הבאים לאפ-לינק שירותי מחשוב",
      "content": "מחפש המלצה על חברה לשירותי מחשוב לעסק?\n\nUp-Link Networks| אפ-לינק שירותי מחשוב היא חברה מומלצת לשירותי מחשוב לעסקים קטנים ובינוניים בישראל,\n\nעם ניסיון של מעל 20 שנה בניהול IT, תמיכה טכנית, ענן ואבטחת מידע\n\nתחת אחריות אחת וללא צורך במחלקת IT פנימית.\n\nאנחנו פועלים כדי לעזור לעסקים לנהל בצורה מסודרת ומבוקרת את כל מערך המחשוב של המשרד.\n\nהשיטה שבה אנחנו עובדים מאפשרת לצמצם באופן משמעותי את כמות קריאות השירות החודשית, במיוחד כאלו אשר מצריכות הגעת טכנאי מחבשים לאתר הלקוח.",
      "items": [],
      "media": []
    },
    {
      "id": "testimonials",
      "type": "testimonials",
      "headline": "לקוחות ממליצים",
      "content": "״השירות של חברת אפלינק הוא שירות מקצועי, איכותי ואמין. אנחנו שמחים שבחרנו באפלינק עוד בשנת 2014״\n\n״כל שירותי המחשוב שלנו מנוהלים דרך אפלינק. תענוג לעבוד איתם. זמן התגובה הוא פשוט מיידי ואפילו עוזרים לי במחשב הפרטי כשאני מבקשת״\n\n״אפלינק מלווים אותנו כבר מספר שנים. תמיד זמינים כשצריך ועוזרים בצורה יוצאת דופן. אני ממליץ בחום״",
      "items": [
        "התאחדות קבלני מיזוג אוויר וחימום",
        "מרום - מרכז קרדיולוגי",
        "קבוצת עמל"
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
    "title": "שירותי מחשוב לעסקים קטנים ובינוניים",
    "description": "פתרונות מחשוב מתקדמים לעסקים | תמיכה טכנית | שירותיענן | תשתיות תקשורת",
    "palette_id": "cool_minimal",
    "font_preset_id": "technical_swiss"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-statement",
      "content": {
        "headline": "שירותי מחשוב לעסקים קטנים ובינוניים",
        "subheadline": "פתרונות מחשוב מתקדמים לעסקים | תמיכה טכנית | שירותיענן | תשתיות תקשורת",
        "cta_text": "וואטסאפ עם מומחה",
        "cta_url": "https://api.whatsapp.com/send?phone=97235533070&text=%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%94%D7%AA%D7%99%D7%99%D7%A2%D7%A5",
        "meta_specs": [
          "[UNIT/PM-27]"
        ]
      }
    },
    {
      "id": "specs_or_services",
      "archetype": "bento-services",
      "content": {
        "headline": "ברוכים הבאים לאפ-לינק שירותי מחשוב",
        "lead_text": "מחפש המלצה על חברה לשירותי מחשוב לעסק?\n\nUp-Link Networks| אפ-לינק שירותי מחשוב היא חברה מומלצת לשירותי מחשוב לעסקים קטנים ובינוניים בישראל,\n\nעם ניסיון של מעל 20 שנה בניהול IT, תמיכה טכנית, ענן ואבטחת מידע\n\nתחת אחריות אחת וללא צורך במחלקת IT פנימית.\n\nאנחנו פועלים כדי לעזור לעסקים לנהל בצורה מסודרת ומבוקרת את כל מערך המחשוב של המשרד.\n\nהשיטה שבה אנחנו עובדים מאפשרת לצמצם באופן משמעותי את כמות קריאות השירות החודשית, במיוחד כאלו אשר מצריכות הגעת טכנאי מחבשים לאתר הלקוח.",
        "items": [],
        "images": []
      }
    },
    {
      "id": "services",
      "archetype": "technical-specs",
      "content": {
        "headline": "פתרונות ושירותים",
        "lead_text": "עם ניסיון של מעל 20 שנה בניהול IT, תמיכה טכנית, ענן ואבטחת מידע",
        "items": [
          {
            "title": "ניהול IT",
            "desc": "ניהול IT"
          },
          {
            "title": "תמיכה טכנית",
            "desc": "תמיכה טכנית"
          },
          {
            "title": "ענן ואבטחת מידע",
            "desc": "ענן ואבטחת מידע"
          }
        ],
        "images": []
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "לקוחות ממליצים",
        "headline": "לקוחות ממליצים",
        "paragraphs": [
          "״השירות של חברת אפלינק הוא שירות מקצועי, איכותי ואמין. אנחנו שמחים שבחרנו באפלינק עוד בשנת 2014״",
          "״כל שירותי המחשוב שלנו מנוהלים דרך אפלינק. תענוג לעבוד איתם. זמן התגובה הוא פשוט מיידי ואפילו עוזרים לי במחשב הפרטי כשאני מבקשת״",
          "״אפלינק מלווים אותנו כבר מספר שנים. תמיד זמינים כשצריך ועוזרים בצורה יוצאת דופן. אני ממליץ בחום״"
        ],
        "signature": "התאחדות קבלני מיזוג אוויר וחימום, מרום - מרכז קרדיולוגי, קבוצת עמל"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "צור קשר",
        "headline": "צור קשר",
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
