# Design Audit & Blueprint: https://www.s-plast.co.il/

## Brand Analysis
{
  "brand": {
    "name": "ש.פ פלסט",
    "industry": "Industrial plastic and fiberglass manufacturing",
    "personality": "Reliable, technical, experienced, Israeli industrial",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Industrial procurement managers, engineers, and operations leads at large Israeli companies (food industry, chemical industry, defense, water utilities, environmental compliance)"
  },
  "current_design": {
    "colors": [
      "#0073aa",
      "#ffffff",
      "#333333",
      "#f4f4f4"
    ],
    "color_mood": "cool",
    "typography_quality": "poor",
    "layout_quality": "poor",
    "overall_impression": "A generic WordPress default-theme site with zero industrial identity, no hero image, repeated card stacks, and a contact form pasted directly into the headline area — it looks like a 2012 template nobody finished.",
    "biggest_problems": [
      "The hero is a plain text block with a contact form — no image, no visual anchor, no product photography whatsoever, giving the user nothing to feel confident about",
      "All eight service cards are rendered identically with the same centered heading plus text plus link pattern, making them impossible to scan and creating visual monotony across the entire page",
      "The client logos section is a raw unstyled dump of images at wildly inconsistent sizes and aspect ratios — some logos are 11×530px strips — making the social proof section look broken and amateur",
      "No hierarchy between sections — hero, services, why us, clients, and contact all feel like equal-weight white boxes stacked vertically with no visual differentiation",
      "The RTL layout is structurally LTR-template with Hebrew text dropped in — spacing, alignment, and reading flow do not respect RTL composition",
      "Contact information is repeated twice on the page with identical form fields and no visual distinction between top and bottom instances"
    ]
  },
  "redesign_strategy": {
    "design_direction": "D (Israeli Service)",
    "why_this_direction": "This is a B2B industrial manufacturer serving defense, food, and chemical sectors — it needs to project precision engineering and institutional trust, not luxury or experimentation, with a strong RTL Hebrew identity that reflects northern Israeli industrial confidence.",
    "elevated_palette": {
      "background": "#0A1628",
      "surface": "#112240",
      "text_primary": "#E8EDF5",
      "text_secondary": "#8FA3BF",
      "accent": "#E8A020",
      "accent_hover": "#F5B840"
    },
    "font_pair": {
      "display": "Rubik",
      "body": "Assistant",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800&family=Assistant:wght@300;400;500;600&display=swap"
    },
    "hero_strategy": "Full-viewport dark industrial hero with the Unilever factory/industrial facility image as a dominant background with a dark overlay — place the ש.פ פלסט logo top right in RTL nav, a large bold Rubik headline in white stating the manufacturing specialization, a one-line value statement in amber accent color referencing Israel's leading companies as clients, and a single primary CTA button in amber. The contact phone number sits inline below the CTA as a secondary trust signal. This immediately signals: serious industrial manufacturer, trusted by giants, call us.",
    "emotional_arc": "First viewport: industrial strength and scale → Services grid: technical breadth and precision → Why us: reliability proof with three concrete pillars → Client logos: institutional trust from recognizable Israeli brands → Contact: direct, personal, three named humans with phones — the company is a family business that delivers at enterprise scale."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "מעוניינים בייצור מוצרי פלסטיקה ופיברגלס?",
      "subheadline": "תכנון, שרטוט וייצור מערכות תעשייתיות מחומרי PP, PVC, PVDF, PE ופיברגלס — לתעשיית המזון, הכימית, הביטחונית ואיכות הסביבה",
      "cta_text": "צרו איתנו קשר",
      "cta_url": "#contact",
      "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg"
    },
    {
      "id": "services",
      "type": "services",
      "headline": "ההתמחויות שלנו",
      "content": "תכנון, שרטוט וייצור מוצרים תעשייתיים מחומרי פלסטיק ופיברגלס בהתאמה מלאה לדרישות הלקוח",
      "items": [
        "מערכות יניקה — תכנון שרטוט וייצור מערכות יניקת גזים בתעשייה הכימית, חדרים נקיים ותעשיית המזון",
        "מסננים ומתקני סינון — תכנון שרטוט וייצור מסננים ומערכות סינון מים וחומצות לפי דרישת הלקוח המותאם לתעשיית המזון, שפכים, תעשייה כימית, איכות הסביבה",
        "מאצרות — תכנון שרטוט וייצור מאצרות למיכלים וחביות כימיקלים בתקן איכות הסביבה כהגנה לדליפות לאדמה",
        "ציפוי פלסטיק — ציפוי חיצוני ופנימי של מיכלים אמבטיות ברכות וגגות מחומר PP PVC PVDF PE פיברגלס",
        "מיכלים עגולים מרובעים — תכנון שרטוט וייצור מיכלים עגולים/ מרובעים לפי דרישת הלקוח מחומרים פלסטיים שונים בהתאמה לסוג הנוזל",
        "חיתוך CNC — תכנון שרטוט וחיתוך CNC בחומרים PP PVC PE PVDF פרספקס פוליקרבונט פלקליר עץ טספה ועוד",
        "צנרת PP PE PVC PVDF — תכנון התקנת והלחמת צנרת PP PVC PE PVDF לתעשיית המים, תעשיית המזון, תעשייה כימית שפכים ואיכות הסביבה",
        "מוצרים שונים לפי הזמנה — תכנון שרטוט וייצור מוצרים שונים לפי הזמנה מחומרים פלסטיים בגדלים שונים: PP PVC PE PVDF FRP פרספקס פוליקרבונט עץ טספה"
      ],
      "media": []
    },
    {
      "id": "why-us",
      "type": "about",
      "headline": "למה דווקא אנחנו?",
      "content": "כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך",
      "items": [
        "עמידה בזמנים — ש.פ פלסט תמיד תעמוד בזמנים שהוגדרו מראש על ידי לקוחותינו",
        "תהליך הייצור — תהליך התכנון והייצור שאנו מציעים ללקוחותינו הוא מהטובים ביותר שקיימים בשוק, התאמת חומרי הגלם ותכנון נכון עבור צרכי הלקוח",
        "בחירה חכמה — כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך"
      ],
      "media": [
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg"
      ]
    },
    {
      "id": "clients",
      "type": "testimonials",
      "headline": "בין לקוחותינו",
      "content": "החברות המובילות בישראל בוחרות בש.פ פלסט",
      "items": [
        "יוניליוור",
        "רמב\"ם",
        "וולטה",
        "זוגלובק",
        "נירלט",
        "רפאל",
        "טכנולוגיית להבים",
        "תעשייה צבאית",
        "מקורות",
        "ישקר",
        "סטנלי",
        "נביעות",
        "ABB",
        "תעשייה אווירית",
        "תלמה",
        "GES",
        "MIS",
        "שטראוס",
        "טמבור"
      ],
      "media": [
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%9E%D7%91%D7%9D-182x278-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/volta-159x70-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%96%D7%95%D7%92%D7%9C%D7%95%D7%91%D7%A7-11x530-1.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%99%D7%A8%D7%9C%D7%98-198x95-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%A4%D7%90%D7%9C-216x72-1.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%98%D7%9B%D7%A0%D7%95%D7%9C%D7%95%D7%92%D7%99%D7%99%D7%AA-%D7%9C%D7%94%D7%91%D7%99%D7%9D-110x203-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%A6%D7%91%D7%90%D7%99%D7%AA-220x160-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%9E%D7%A7%D7%95%D7%A8%D7%95%D7%AA-313x161-1.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A1%D7%98%D7%A0%D7%9C%D7%99-333x151-1.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%91%D7%99%D7%A2%D7%95%D7%AA-758x960-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/ABB-2000x1143-1-1024x410.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/mis-148x75-1.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A9%D7%98%D7%A8%D7%90%D7%95%D7%A1-200x137-1.png",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%98%D7%9E%D7%91%D7%95%D7%A8-900x450-1.jpg"
      ]
    },
    {
      "id": "contact",
      "type": "contact",
      "headline": "צרו איתנו",
      "content": "לכל שאלה או בקשה השאירו פרטים ואנו נחזור אליכם בהקדם",
      "items": [
        "טלפון: 04-9817261",
        "פקס: 04-9817260",
        "שמעון פרץ, מנכ\"ל — 053-2413328 — shimon@s-plast.co.il",
        "רונן פרץ, מנהל ייצור — 053-3711049 — ronen@s-plast.co.il",
        "שלומי פרץ, מנהל פרוייקטים — 053-4781424 — shlomi@s-plast.co.il",
        "כתובת: ד.נ. גליל מערבי קיבוץ לוחמי הגטאות, מיקוד 2280300 ת.ד 346"
      ],
      "media": []
    }
  ]
}

## Designer Brain Reference Spec
- Reference URLs: []
- Saved spec file: 



## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "ש.פ פלסט — ייצור מערכות פלסטיק ופיברגלס תעשייתיות",
    "description": "תכנון, שרטוט וייצור מערכות תעשייתיות מ-PP, PVC, PVDF, PE ופיברגלס. מיכלים, צנרת, מסננים, מאצרות וחיתוך CNC לתעשיית המזון, הכימית, הביטחונית ואיכות הסביבה.",
    "palette_id": "swiss_industrial",
    "font_preset_id": "fontup_technical",
    "brand_positioning": "היצרן התעשייתי הישראלי שבחרות בו כל החברות המובילות — כשדיוק, עמידות ועמידה בזמנים אינם אופציונליים.",
    "visual_concept": "Blueprint precision — כל שורת עיצוב מחקה שרטוט הנדסי: קווי 1px, צלבי כוונת, טיפוגרפיה טכנית חדה, וצבעי ambient כהים הנחתכים על ידי amber תעשייתי — כמו תוכנית ייצור שיוצאת לאוויר העולם.",
    "conversion_goal": "גרימת מנהל הרכש להתקשר או לשלוח פנייה ישירה לאחד משלושת אנשי הקשר בש.פ פלסט.",
    "first_viewport_strategy": "תמונת המפעל של יוניליוור כרקע מלא-מסך עם overlay כהה; headline בולד בגוון לבן מציג את ההתמחות; שורת amber מוצבת מתחת כ-tagline-אמון; כפתור CTA בצבע amber עם מגנטיות עכבר — כל זה עם לוגו ומספר טלפון ראשי בניווט ה-RTL.",
    "hero_media_strategy": "תמונת Unilever facility (https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg) — full-bleed cover, object-position center-center, dark overlay gradient מ-rgba(10,22,40,0.72) לר-rgba(10,22,40,0.45) על הצד הטקסטואלי, ללא crop פנימי — מציגה מפעל תעשייתי אמיתי של לקוח.",
    "composition_strategy": "Hero: full-bleed media עם text panel. Services: bento grid א-סימטרי — לא כרטיסים שווים. Why-us: technical-specs עם מספרים ועובדות. Clients: motion-track logo strip + editorial image pair. Contact: frosted split עם שלושה אנשי קשר ממשיים.",
    "experience_principles": [
      "מדויק לפני יפה — כל אלמנט מוצדק טכנית, לא דקורטיבי",
      "RTL-first — היררכיית קריאה, alignment ו-flow בנויים לעברית מהשורש",
      "פחות, חזק יותר — מספר מצומצם של אלמנטים עם כוח ויזואלי מרבי בכל section"
    ],
    "motion_strategy": "motion-parallax בהירו + motion-track בלקוחות + motion-pin בשירותים — שלושה רגעי scroll ממוקדים שמחזקים עומק תעשייתי מבלי להסיח את הדעת.",
    "avoid": [
      "כרטיסי שירות זהים עם heading ממורכז וטקסט ו-link — הדפוס שהרס את הגרסה הנוכחית",
      "לוגו לקוחות בגדלים לא אחידים ו-dump ללא מסגרת — חייב להיות מוצג כ-proof מסודר",
      "hero טקסטואלי בלבד עם gradient כרקע — חייב להיות עוגן ויזואלי אמיתי מהמפעל"
    ]
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "role_in_story": "לגרום למנהל הרכש להבין בשנייה הראשונה: זהו יצרן תעשייתי רציני שעובד עם ענקי התעשייה הישראלית — לא ספק קטן.",
      "ux_goal": "לייצר אמון ראשוני ולדחוף לפנייה ישירה דרך טלפון או כפתור CTA.",
      "layout_rationale": "hero-full-media מאפשר לתמונת המפעל של יוניליוור לדבר ראשונה — proof ויזואלי מיידי של סקייל תעשייתי — עם text overlay מרוכז ב-RTL ו-CTA amber בולט.",
      "motion_intent": "motion-parallax על שכבת התמונה (scrub y +40px בגלילה), motion-split על headline ו-subheadline עם stagger של 120ms.",
      "content": {
        "headline": "ייצור מערכות פלסטיק ופיברגלס תעשייתיות",
        "subheadline": "PP · PVC · PVDF · PE · פיברגלס — מיכלים, צנרת, מסננים, מאצרות וחיתוך CNC לתעשיות המזון, הכימיקלים, הביטחון ואיכות הסביבה",
        "cta_text": "צרו קשר עכשיו",
        "cta_url": "#contact",
        "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg",
        "media_treatment": "full-bleed cover, object-position: center center, overlay: linear-gradient(to bottom, rgba(10,22,40,0.75) 0%, rgba(10,22,40,0.40) 50%, rgba(10,22,40,0.80) 100%)",
        "meta_specs": [
          "[ייצור ישראלי]",
          "[מעל 20 שנות ניסיון]",
          "[04-9817261]"
        ]
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "role_in_story": "להראות את הרוחב הטכני המלא של ש.פ פלסט — לא רשימה שטוחה אלא פריסה שמדגישה שמדובר ביצרן עם יכולות מגוונות ומשלימות.",
      "ux_goal": "לאפשר למנהל ייצור/רכש לאתר את ההתמחות הרלוונטית אליו תוך שניות.",
      "layout_rationale": "bento-services עם 12-col grid שובר את מונוטוניות שמונת הכרטיסים הזהים — כרטיסים גדולים לשירותי הדגל (יניקה, צנרת, מיכלים) וקטנים יותר לשאר, עם hover micro-invert.",
      "motion_intent": "tilt-card על שלושת הכרטיסים הגדולים בלבד; reveal stagger של 80ms לכל כרטיס בכניסה ל-viewport.",
      "content": {
        "headline": "ההתמחויות שלנו",
        "lead_text": "תכנון, שרטוט וייצור מותאם-לקוח מחומרי פלסטיק ופיברגלס.",
        "items": [
          {
            "title": "מערכות יניקת גזים",
            "desc_hint": "תכנון וייצור מערכות יניקה לתעשייה כימית, חדרים נקיים ומזון"
          },
          {
            "title": "מסננים ומערכות סינון",
            "desc_hint": "סינון מים וחומצות לתעשיות מזון, שפכים, כימיקלים ואיכות הסביבה"
          },
          {
            "title": "מאצרות לכימיקלים",
            "desc_hint": "הגנה על קרקע מדליפות בתקן איכות הסביבה למיכלים וחביות"
          },
          {
            "title": "ציפוי פלסטיק",
            "desc_hint": "ציפוי חיצוני ופנימי של מיכלים, אמבטיות וגגות ב-PP, PVC, PVDF, PE"
          },
          {
            "title": "מיכלים עגולים ומרובעים",
            "desc_hint": "מיכלים מותאמי-חומר וגודל לפי סוג הנוזל ודרישת הלקוח"
          },
          {
            "title": "חיתוך CNC",
            "desc_hint": "חיתוך מדויק ב-PP, PVC, PE, PVDF, פרספקס, פוליקרבונט ועוד"
          },
          {
            "title": "צנרת PP PE PVC PVDF",
            "desc_hint": "תכנון, התקנה והלחמת צנרת לתעשיית המים, מזון, כימיקלים ושפכים"
          },
          {
            "title": "מוצרים לפי הזמנה",
            "desc_hint": "ייצור כל מוצר פלסטי בכל גודל לפי מפרט מדויק של הלקוח"
          }
        ],
        "images": []
      }
    },
    {
      "id": "why-us",
      "archetype": "technical-specs",
      "role_in_story": "לתרגם 'אנחנו טובים' לעובדות ניתנות-לאימות — עמידה בזמנים, תהליך ייצור ובחירת החברות המובילות.",
      "ux_goal": "לנטרל ספקות של מנהל רכש ולחזק את ההחלטה ליצור קשר.",
      "layout_rationale": "technical-specs עם קווי blueprint ונתונים ממוסגרים מעניק לשלושת עמודי הערך מראה הנדסי ומהימן — לא שלושה bubble-cards רגילים.",
      "motion_intent": "stat-counter על כל מספר/נתון כמותי בכניסה ל-viewport; reveal על כל עמוד מפרט.",
      "content": {
        "headline": "למה ש.פ פלסט?",
        "lead_text": "שלושה עמודים שכל מנהל רכש בודק לפני שהוא מחתים חוזה.",
        "items": [
          {
            "title": "עמידה בזמנים",
            "desc_hint": "מחויבות קשיחה ללוחות זמנים שהוגדרו מראש — ללא חריגות"
          },
          {
            "title": "תהליך ייצור מוביל",
            "desc_hint": "התאמת חומרי גלם וסכמת תכנון שמוגדרת כמהטובים בשוק הישראלי"
          },
          {
            "title": "בחירת ענקי התעשייה",
            "desc_hint": "יוניליוור, שטראוס, רפאל, תעשייה אווירית ועוד — כולם בחרו ולא חזרו בהם"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg"
        ]
      }
    },
    {
      "id": "clients-logos",
      "archetype": "horizontal-gallery",
      "role_in_story": "להציג את רשימת הלקוחות כהוכחה ממשית — לא רשימת שמות אלא לוגואים מוכרים של ארגונים שידועים לכל מנהל תעשייה ישראלי.",
      "ux_goal": "לגרום למנהל הרכש להכיר שם אחד לפחות ברשימה ולהרגיש שש.פ פלסט הוא הבחירה הסבירה.",
      "layout_rationale": "horizontal-gallery עם motion-track מאפשר לשורת הלוגואים לנוע בהחלקה אופקית — מציג יותר שמות ממה שנכנס למסך ומייצר תחושת עושר ואמינות.",
      "motion_intent": "motion-track על שורת הלוגואים — גלילה אנכית מפעילה תזוזה אופקית ימין-לשמאל; לוגואים כניסה עם fade stagger.",
      "content": {
        "headline": "בין לקוחותינו",
        "lead_text": "החברות המובילות בישראל בוחרות בש.פ פלסט.",
        "items": [
          {
            "title": "יוניליוור",
            "desc_hint": "לקוח תעשיית מזון מוביל"
          },
          {
            "title": "שטראוס",
            "desc_hint": "תעשיית מזון"
          },
          {
            "title": "תלמה",
            "desc_hint": "תעשיית מזון"
          },
          {
            "title": "זוגלובק",
            "desc_hint": "תעשיית מזון"
          },
          {
            "title": "נביעות",
            "desc_hint": "תעשיית מים ומשקאות"
          },
          {
            "title": "רפאל",
            "desc_hint": "תעשייה ביטחונית"
          },
          {
            "title": "תעשייה אווירית",
            "desc_hint": "תעשייה ביטחונית"
          },
          {
            "title": "תעשייה צבאית",
            "desc_hint": "ביטחון"
          },
          {
            "title": "מקורות",
            "desc_hint": "תשתיות מים לאומיות"
          },
          {
            "title": "ABB",
            "desc_hint": "תשתיות טכנולוגיות"
          },
          {
            "title": "נירלט",
            "desc_hint": "תעשייה כימית"
          },
          {
            "title": "טמבור",
            "desc_hint": "תעשייה כימית"
          },
          {
            "title": "ישקר",
            "desc_hint": "ייצור תעשייתי"
          },
          {
            "title": "וולטה",
            "desc_hint": "תעשייה"
          },
          {
            "title": "סטנלי",
            "desc_hint": "כלי עבודה ותעשייה"
          },
          {
            "title": "רמב\"ם",
            "desc_hint": "בריאות ורפואה"
          },
          {
            "title": "GES",
            "desc_hint": "הנדסה ותשתיות"
          },
          {
            "title": "MIS",
            "desc_hint": "טכנולוגיה תעשייתית"
          },
          {
            "title": "טכנולוגיית להבים",
            "desc_hint": "טכנולוגיה מתקדמת"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/ABB-2000x1143-1-1024x410.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%A4%D7%90%D7%9C-216x72-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%9E%D7%A7%D7%95%D7%A8%D7%95%D7%AA-313x161-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%99%D7%A8%D7%9C%D7%98-198x95-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A9%D7%98%D7%A8%D7%90%D7%95%D7%A1-200x137-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%98%D7%9E%D7%91%D7%95%D7%A8-900x450-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/volta-159x70-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/mis-148x75-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A1%D7%98%D7%A0%D7%9C%D7%99-333x151-1.png"
        ]
      }
    },
    {
      "id": "factory-proof",
      "archetype": "sticky-timeline",
      "role_in_story": "להציג את תהליך העבודה של ש.פ פלסט — מהפנייה הראשונה ועד לאספקה — ולהסביר למה הלקוחות מרוצים.",
      "ux_goal": "לתת למנהל הייצור הבנה של תהליך העבודה ולחזק ביטחון בבחירה.",
      "layout_rationale": "sticky-timeline עם scroll-pin מאפשר לתמונת המפעל האווירי להישאר גלויה בעוד שלבי התהליך נחשפים ברצף — מרגיש כמו מצגת הנדסית ולא כמו רשימת bullet.",
      "motion_intent": "motion-pin על panel התמונה; שלבי התהליך נחשפים עם motion-fade stagger בגלילה.",
      "content": {
        "headline": "תהליך העבודה שלנו",
        "lead_text": "מהפנייה הראשונה ועד לאספקה — כל שלב מתוכנן ומבוצע בדיוק.",
        "items": [
          {
            "title": "01 — פנייה ואפיון",
            "desc_hint": "קבלת דרישות הלקוח, סוג הנוזל, הסביבה וחומר הגלם הנדרש"
          },
          {
            "title": "02 — תכנון ושרטוט",
            "desc_hint": "עריכת שרטוטים הנדסיים מדויקים לפי מפרט הלקוח"
          },
          {
            "title": "03 — בחירת חומרים",
            "desc_hint": "התאמת PP, PVC, PVDF, PE או פיברגלס לתנאי השימוש"
          },
          {
            "title": "04 — ייצור ובקרת איכות",
            "desc_hint": "ייצור במפעל קיבוץ לוחמי הגטאות עם בקרה שוטפת"
          },
          {
            "title": "05 — אספקה ועמידה בלוח זמנים",
            "desc_hint": "אספקה בזמן שנקבע — ללא חריגות"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg"
        ]
      }
    },
    {
      "id": "team",
      "archetype": "founder-editorial",
      "role_in_story": "להאניש את ש.פ פלסט — עסק משפחתי עם שלושה אנשי קשר ממשיים, לא חברה אנונימית.",
      "ux_goal": "לתת למנהל הרכש שם ומספר של אדם אמיתי לפנות אליו — להפחית חיכוך בפנייה.",
      "layout_rationale": "founder-editorial עם טקסט עמוק וחתימה מצד אחד ומספרי טלפון ממשיים מצד שני — רגיש לעסק המשפחתי מבלי להיות סנטימנטלי.",
      "motion_intent": "reveal על panel הטקסט מימין; motion-scale על panel הפרטים משמאל — כניסה סטגרית אנכית.",
      "content": {
        "eyebrow": "הצוות שלנו",
        "headline": "עסק משפחתי. סטנדרט תעשייתי.",
        "team_members": [
          {
            "name": "שמעון פרץ",
            "role": "מנכ\"ל",
            "phone": "053-2413328",
            "email": "shimon@s-plast.co.il"
          },
          {
            "name": "רונן פרץ",
            "role": "מנהל ייצור",
            "phone": "053-3711049",
            "email": "ronen@s-plast.co.il"
          },
          {
            "name": "שלומי פרץ",
            "role": "מנהל פרויקטים",
            "phone": "053-4781424",
            "email": "shlomi@s-plast.co.il"
          }
        ],
        "signature": "משפחת פרץ — ש.פ פלסט"
      }
    },
    {
      "id": "contact",
      "archetype": "contact-minimal",
      "role_in_story": "נקודת הסגירה — להפוך עניין לפנייה ממשית עם כל הפרטים במקום אחד.",
      "ux_goal": "לגרום למנהל הרכש לשלוח פנייה או להרים טלפון בסיום ביקור הדף.",
      "layout_rationale": "contact-minimal עם split כפול — פאנל פרטי קשר מסגרתי משמאל ו-form קריא מימין — מכבד את ה-RTL ומציג את שלושת אנשי הקשר ללא צפיפות.",
      "motion_intent": "magnetic על כפתור שליחת הטופס; reveal על שני הפאנלים בכניסה ל-viewport.",
      "content": {
        "eyebrow": "צרו קשר",
        "headline": "נשמח לשמוע מכם",
        "address": "קיבוץ לוחמי הגטאות, ד.נ. גליל מערבי, מיקוד 2280300, ת.ד 346",
        "phone": "04-9817261",
        "email": "shimon@s-plast.co.il",
        "hours": "ימים א׳–ה׳, 08:00–17:00"
      }
    }
  ]
}

## Quality Check Review Feedback: Quality revised: GENERIC EFFECT: Backdrop blur/glass effects detected. Use only where it supports the design thesis., REPETITIVE CARD SYSTEM: Found 64 card-like/bordered elements across 7 sections. Reduce repeated card grids and vary composition., SECTION CLOSURE RISK: Split/grid sections with many list/chip markers can leave one column exhausted while content continues into empty space. Ensure overflow becomes a distinct block or separate section.
## Revisions Loop Count: 1
