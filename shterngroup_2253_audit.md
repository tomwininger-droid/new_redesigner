# Design Audit & Blueprint: https://www.shterngroup.co.il/%D7%99%D7%95%D7%A2%D7%A5-%D7%A2%D7%A1%D7%A7%D7%99-%D7%A8%D7%91-%D7%AA%D7%97%D7%95%D7%9E%D7%99/%D7%90%D7%99%D7%9E%D7%95%D7%9F-%D7%9E%D7%A0%D7%94%D7%9C%D7%99%D7%9D-%D7%95%D7%A2%D7%95%D7%91%D7%93%D7%99%D7%9D/%D7%90%D7%99%D7%9E%D7%95%D7%9F-%D7%90%D7%99%D7%A9%D7%99-%D7%9C%D7%9E%D7%A0%D7%94%D7%9C%D7%99%D7%9D-persona-coachin-fo-executives

## Brand Analysis
{
  "brand": {
    "name": "שטרן יועצי ניהול",
    "industry": "Business Consulting",
    "personality": "Professional, Authoritative, Experienced, Supportive",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Business managers, executives, companies seeking consulting services"
  },
  "current_design": {
    "colors": [
      "#1D1D1B",
      "#9F9F9F",
      "#FFFFFF"
    ],
    "color_mood": "mixed",
    "typography_quality": "poor",
    "layout_quality": "adequate",
    "overall_impression": "The website feels outdated and lacks visual appeal.",
    "biggest_problems": [
      "Outdated typography",
      "Uninspiring color scheme",
      "Poor mobile responsiveness"
    ]
  },
  "redesign_strategy": {
    "design_direction": "B (Modern Minimal)",
    "why_this_direction": "To create a sleek and contemporary feel that enhances credibility.",
    "elevated_palette": {
      "background": "#FFFFFF",
      "surface": "#F5F5F5",
      "text_primary": "#1D1D1B",
      "text_secondary": "#9F9F9F",
      "accent": "#0072CE",
      "accent_hover": "#005DA3"
    },
    "font_pair": {
      "display": "Rubik",
      "body": "Open Sans",
      "google_fonts_url": "https://fonts.googleapis.com/css?family=Rubik:wght@400;700&display=swap|Open+Sans:wght@400;700&display=swap"
    },
    "hero_strategy": "A focused hero section with a strong headline, subheadline, and clear call-to-action.",
    "emotional_arc": "Guide users through a journey of empowerment, illustrating the transformation they can achieve with coaching."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "אימון אישי למנהלים – Personal Coaching for Executives",
      "subheadline": "תן לעסק שלך את הדחיפה שהוא זקוק לה. היועצים שלנו יגיעו אליך לפגישת היכרות ללא התחייבות וללא תשלום.",
      "cta_text": "הזמן עכשיו!",
      "cta_url": "#",
      "media": "https://www.shterngroup.co.il/wp-content/uploads/2018/06/%D7%90%D7%99%D7%9E%D7%95%D7%9F-%D7%90%D7%99%D7%A9%D7%99-%D7%9C%D7%9E%D7%A0%D7%94%D7%9C%D7%99%D7%9D.jpg"
    },
    {
      "id": "about",
      "type": "about",
      "headline": "יצירת אינטראקציות איכותיות עם העובדים והאצלת סמכויות מושכלת",
      "content": "אינטראקציות איכותיות בין המנהלים לעובדים הן מפתח חשוב להצלחת הארגון שכן הן יוצרות סינרגיה.",
      "items": [],
      "media": []
    },
    {
      "id": "services",
      "type": "services",
      "headline": "שירותי ייעוץ ואימון",
      "content": "הצעת שירותי ייעוץ עסקי ואימון אישי למנהלים בארגון.",
      "items": [
        "אימון אישי למנהלים",
        "קואוצ'ינג למנהלים בכירים"
      ],
      "media": []
    },
    {
      "id": "team",
      "type": "team",
      "headline": "יצחק שטרן יועץ עסקי",
      "content": "יצחק שטרן הוא מייסד ומנכ\"ל שטרן יועצי ניהול, חברה לייעוץ עסקי ותיקה ומובילה.",
      "items": [],
      "media": [
        "https://www.shterngroup.co.il/wp-content/uploads/2025/12/IMG-20191116-WA0003-1-269x300.jpg.webp"
      ]
    },
    {
      "id": "contact",
      "type": "cta",
      "headline": "פגישת ייעוץ ראשונית ללא תשלום הזמן עכשיו!",
      "content": "לתאום פגישה :",
      "items": [
        "09-7432386"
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
    "title": "שטרן יועצי ניהול - ייעוץ ואימון עסקי",
    "description": "שטרן יועצי ניהול מציעים אימון אישי למנהלים ושירותי ייעוץ עסקי.",
    "palette_id": "cool_minimal",
    "font_preset_id": "modern"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-cinematic",
      "content": {
        "headline": "אימון אישי למנהלים – Personal Coaching for Executives",
        "subheadline": "תן לעסק שלך את הדחיפה שהוא זקוק לה. היועצים שלנו יגיעו אליך לפגישת היכרות ללא התחייבות וללא תשלום.",
        "cta_text": "הזמן עכשיו!",
        "cta_url": "#contact"
      }
    },
    {
      "id": "specs_or_services",
      "archetype": "bento-services",
      "content": {
        "headline": "שירותי ייעוץ ואימון",
        "lead_text": "הצעת שירותי ייעוץ עסקי ואימון אישי למנהלים בארגון.",
        "items": [
          {
            "title": "אימון אישי למנהלים",
            "desc": "Detailed paragraph description (exact not provided; typically detailing services)."
          },
          {
            "title": "קואוצ'ינג למנהלים בכירים",
            "desc": "Detailed paragraph description (exact not provided; typically describing coaching services)."
          }
        ],
        "images": []
      }
    },
    {
      "id": "founder_section",
      "archetype": "founder-editorial",
      "content": {
        "eyebrow": "About",
        "headline": "יצחק שטרן יועץ עסקי",
        "paragraphs": [
          "יצחק שטרן הוא מייסד ומנכ\"ל שטרן יועצי ניהול, חברה לייעוץ עסקי ותיקה ומובילה."
        ],
        "signature": "יצחק שטרן"
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "content": {
        "eyebrow": "Contact Us",
        "headline": "פגישת ייעוץ ראשונית ללא תשלום הזמן עכשיו!",
        "address": "Address",
        "phone": "09-7432386",
        "email": "Email",
        "hours": "Hours"
      }
    }
  ]
}

## Quality Check Review Feedback: None
## Revisions Loop Count: 0
