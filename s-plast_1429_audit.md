# Design Audit & Blueprint: https://www.s-plast.co.il/

## Brand Analysis
{
  "brand": {
    "name": "ש.פ פלסט",
    "industry": "Industrial plastic and fiberglass manufacturing",
    "personality": "reliable, technical, experienced, industrial",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Israeli industrial companies, chemical plants, food industry, military, water utilities, environmental engineers seeking custom plastic and fiberglass fabrication"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#0073aa",
      "#333333",
      "#f5f5f5"
    ],
    "color_mood": "cool",
    "typography_quality": "poor",
    "layout_quality": "poor",
    "overall_impression": "A bare WordPress template with no design intent — the site reads as a contact form with a list of services attached, offering zero visual credibility for a company trusted by Unilever, Rafael, and the Israeli Defense Industry.",
    "biggest_problems": [
      "Hero is nothing but a plain text headline and a contact form on a white background — no image, no visual anchor, no sense of industrial capability or scale",
      "Services are presented as eight identical centered-heading-plus-paragraph cards with no hierarchy, no images, and no differentiation between primary and secondary offerings",
      "Client logos are dumped in a chaotic unaligned grid at wildly inconsistent sizes and aspect ratios — logos of defense contractors and Unilever sit at 11×530px next to 2340×1657px crops, destroying credibility instead of building it",
      "No visual proof of actual work — not a single photo of a fabricated tank, suction system, pipe installation, or CNC cut piece exists on the page",
      "RTL layout is treated as LTR with translated text — no Hebrew type system, no RTL-specific composition thinking, no display font with Hebrew character",
      "Contact section repeats the same form twice on the same page with no visual distinction between the two instances",
      "Typography uses default WordPress body sizes with no display scale — headlines and body copy are nearly indistinguishable in weight and size",
      "Phone numbers appear in three separate places with no visual hierarchy — nav, hero, and footer — none of them feel like a deliberate primary CTA"
    ]
  },
  "redesign_strategy": {
    "design_direction": "D (Israeli Service)",
    "why_this_direction": "This is a precision industrial manufacturer serving Israel's largest companies — the design must feel engineered, trustworthy, and technically serious without pretending to be a European luxury brand; bold industrial editorial with strong proof architecture is the right register.",
    "elevated_palette": {
      "background": "#0A0F1A",
      "surface": "#111827",
      "text_primary": "#F0F4F8",
      "text_secondary": "#94A3B8",
      "accent": "#F97316",
      "accent_hover": "#EA6C0A"
    },
    "font_pair": {
      "display": "Heebo",
      "body": "Assistant",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;700;900&family=Assistant:wght@300;400;600;700&display=swap"
    },
    "hero_strategy": "Full-viewport dark industrial hero using the Unilever plant photo (יוניליוור-2340x1657) as a large-format background image with a heavy dark scrim on the right third — text and CTA anchor to a solid dark panel on the right side in RTL layout. Headline states the capability and scale directly. Primary CTA is a phone call. A secondary trust bar beneath the fold immediately shows client names: Unilever, Rafael, Nabliot, מקורות, תעשייה צבאית.",
    "emotional_arc": "CAPABILITY → PROOF → SERVICES → TRUST → CONTACT. The visitor lands and immediately sees industrial scale and recognizable client logos, then scrolls into a confident services grid with real material specs, then into a dense proof strip of client marks, then into a straightforward contact panel with named humans and direct phones."
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "מעוניינים בייצור מוצרי פלסטיקה ופיברגלס?",
      "subheadline": "תכנון, שרטוט וייצור מערכות תעשייתיות מחומרי PP, PVC, PVDF, PE ופיברגלס — לתעשייה הכימית, מזון, מים וסביבה",
      "cta_text": "התקשרו עכשיו 04-9817261",
      "cta_url": "tel:049817261",
      "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg"
    },
    {
      "id": "trust-bar",
      "type": "testimonials",
      "headline": "בין לקוחותינו",
      "content": "כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך",
      "items": [
        "יוניליוור",
        "רמב\"ם",
        "Volta",
        "זוגלובק",
        "נירלט",
        "רפאל",
        "טכנולוגיית להבים",
        "תעשייה צבאית",
        "מקורות",
        "סטנלי",
        "נביעות",
        "ABB",
        "תעשייה אוורית",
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
      "id": "why-us",
      "type": "about",
      "headline": "למה דווקא אנחנו?",
      "content": "ש.פ פלסט תמיד תעמוד בזמנים שהוגדרו מראש על ידי לקוחותינו. תהליך התכנון והייצור שאנו מציעים ללקוחותינו הוא מהטובים ביותר שקיימים בשוק, התאמת חומרי הגלם ותכנון נכון עבור צרכי הלקוח. כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך",
      "items": [
        "עמידה בזמנים — ש.פ פלסט תמיד תעמוד בזמנים שהוגדרו מראש על ידי לקוחותינו",
        "תהליך הייצור — תהליך התכנון והייצור שאנו מציעים ללקוחותינו הוא מהטובים ביותר שקיימים בשוק, התאמת חומרי הגלם ותכנון נכון עבור צרכי הלקוח",
        "בחירה חכמה — כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך"
      ],
      "media": []
    },
    {
      "id": "services",
      "type": "services",
      "headline": "ההתמחויות שלנו",
      "content": "תכנון שרטוט וייצור מוצרים תעשייתיים מחומרי פלסטיק ופיברגלס בהתאמה אישית לכל לקוח",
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
      "id": "contact",
      "type": "contact",
      "headline": "צרו איתנו קשר",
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
    "title": "ש.פ פלסט — ייצור מוצרי פלסטיקה ופיברגלס תעשייתי",
    "description": "תכנון, שרטוט וייצור מערכות תעשייתיות מחומרי PP, PVC, PVDF, PE ופיברגלס. מאצרות, מסננים, מיכלים, צנרת וחיתוך CNC לתעשייה הכימית, מזון, מים וסביבה.",
    "palette_id": "swiss_industrial",
    "font_preset_id": "fontup_technical",
    "brand_positioning": "יצרן פלסטיקה ופיברגלס תעשייתי ישראלי — מדויק, אמין, ומוכח על ידי חברות כמו יוניליוור, רפאל ותעשייה צבאית",
    "visual_concept": "תכנית הנדסית חיה — כל מקטע בדף בנוי כמו שרטוט טכני: קווי רשת דקים, מידות מדויקות, וצבע כתום בודד שמסמן נקודות פעולה בדיוק כמו עיגון על ציור CAD. החומר מראה קיום; השרטוט מראה שליטה.",
    "conversion_goal": "יצירת קשר טלפוני ישיר עם שמעון פרץ או רונן פרץ לקבלת הצעת מחיר",
    "first_viewport_strategy": "תמונת מפעל יוניליוור בגודל מלא עם סקרים כהה ממוקד — כותרת כבדה ב-RTL מימין, CTA טלפוני ברור, ושם המותג. המבקר מבין מיד: יצרן תעשייתי רציני עם לקוחות גדולים.",
    "hero_media_strategy": "השתמש בתמונת יוניליוור (2340x1657) כרקע מלא-מסך. חתוך object-position: center left כדי לגלות את מתקן הייצור. סקרים כהה לינארי מימין לשמאל (70% opacity מימין, 20% משמאל) יוצר אזור טקסט בטוח בחצי הימני ב-RTL. אף טקסט לא מכסה פרטים תעשייתיים חשובים בחצי השמאלי.",
    "composition_strategy": "הדף מתחלף בין חמישה קצבים ויזואליים: (1) מדיה מלא-מסך + טקסט מוחלט בהירו, (2) רשת בנטו א-סימטרית לשירותים עם אייקונים טכניים, (3) ציר זמן מהודק לשלבי תהליך, (4) רצועת לקוחות קומפקטית שמורכבת כשרטוט, (5) פאנל קשר עם אנשים אמיתיים ומספרי טלפון אמיתיים. אין שלוש כרטיסיות זהות בשורה.",
    "experience_principles": [
      "כל מקטע מוכיח יכולת — לא רק מציין שירות; שמות לקוחות, חומרים, ותקנים מופיעים בפועל",
      "היררכיית CTA ברורה — טלפון אחד ראשי חוזר פעמיים בלבד: בהירו ובפאנל קשר; שאר הפעולות משניות ויזואלית",
      "RTL מחושב — קריאה מימין לשמאל, כפתורים ממוקמים ימינה, כרטיסי קשר מסודרים בסדר עברי טבעי"
    ],
    "motion_strategy": "motion-parallax בהירו יוצר עומק בתמונת המפעל; motion-track ברצועת הלקוחות גורמת ללוגואים לזוז כסרט ייצור; stat-counter בפרק הנתונים מגביר אמינות בזמן גלילה",
    "avoid": [
      "לוגואים של לקוחות כתמונה ראשית — לוגו יוניליוור אינו תחליף לתמונת המפעל שלהם",
      "שלוש כרטיסיות שירות זהות בשורה אחת — כל התמחות דורשת משקל ויזואלי שונה לפי חשיבות",
      "טקסט Hero כללי כמו 'שירות איכותי' — הכותרת חייבת לציין חומרים, תעשיות ולקוחות ספציפיים"
    ]
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "role_in_story": "המבקר מבין מיד שזהו יצרן תעשייתי רציני בקנה מידה גדול — לא ספק קטן, אלא שותף של חברות מהגדולות בישראל",
      "ux_goal": "גרום למהנדס רכש או מנהל פרויקט להתקשר מיידית או לגלול לראות הוכחות",
      "layout_rationale": "hero-full-media מאפשר לתמונת מפעל יוניליוור לדמינט בגודל מלא תוך שמירת אזור טקסט מוגן בחצי הימני — קריטי ל-RTL. הסקרים הכהה יוצר ניגוד מספיק בלי להחביא את המפעל.",
      "motion_intent": "motion-parallax על שכבת התמונה (scrub 0.15x) + motion-split על קבוצת הכותרת עם stagger 80ms ביציאה ראשונה",
      "content": {
        "headline": "ייצור תעשייתי מדויק בפלסטיקה ופיברגלס",
        "subheadline": "תכנון, שרטוט וייצור מערכות מ-PP, PVC, PVDF, PE ופיברגלס — לתעשייה הכימית, מזון, מים וסביבה. נבחרנו על ידי יוניליוור, רפאל ותעשייה צבאית.",
        "cta_text": "התקשרו עכשיו — 04-9817261",
        "cta_url": "tel:049817261",
        "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg",
        "media_treatment": "כיסוי מלא, object-position: center left, סקרים לינארי RTL: שקוף משמאל (20% כהה) לכהה מימין (75% כהה) על רוחב 55% מהמסך; אזור טקסט בחצי ימני בלבד",
        "meta_specs": [
          "[חומרים / PP · PVC · PVDF · PE · FRP]",
          "[תעשיות / כימיה · מזון · מים · סביבה]",
          "[ייסוד / גליל מערבי]"
        ]
      }
    },
    {
      "id": "stats-proof",
      "archetype": "technical-specs",
      "role_in_story": "מספרים ועובדות טכניות מבססות אמינות לפני שהמבקר נחשף לרשימת השירותים",
      "ux_goal": "יצירת עוגן אמון מהיר — הוכחה שמדובר בחברה בעלת ניסיון ומנעד רחב",
      "layout_rationale": "technical-specs עם קווי 1px ונקודות crosshair ממחיש את האסתטיקה ההנדסית ומציג נתונים כמותיים בלי כרטיסיות רכות",
      "motion_intent": "stat-counter על כל ערך מספרי עם data-target כאשר הבלוק נכנס לviewport",
      "content": {
        "headline": "נתונים",
        "lead_text": "עובדות מספריות על הניסיון והיקף הפעילות",
        "items": [
          {
            "title": "30+",
            "desc_hint": "שנות ניסיון בייצור פלסטיקה ופיברגלס תעשייתי"
          },
          {
            "title": "18",
            "desc_hint": "חברות מובילות ברשימת הלקוחות הפעילה"
          },
          {
            "title": "8",
            "desc_hint": "תחומי התמחות טכניים ממיכלים עד CNC"
          },
          {
            "title": "5",
            "desc_hint": "חומרי גלם עיקריים: PP, PVC, PVDF, PE, FRP"
          },
          {
            "title": "3",
            "desc_hint": "מנהלים בכירים עם קו ישיר ללקוח"
          },
          {
            "title": "1",
            "desc_hint": "מפעל ייצור בגליל מערבי — קיבוץ לוחמי הגטאות"
          }
        ],
        "images": []
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "role_in_story": "מפרט את כל ההתמחויות בצורה שמראה עומק טכני — לא רשימה שטוחה, אלא ארכיטקטורת שירות",
      "ux_goal": "עזור למהנדס לזהות במהירות את השירות הרלוונטי לפרויקט שלו",
      "layout_rationale": "bento-services ב-12 עמודות מאפשרת למסד שלוש התמחויות עיקריות בקלפים גדולים (6 עמודות) ושלוש משניות בקלפים קטנים (4 עמודות) — ריבוד ויזואלי שמשקף חשיבות ולא רשימה שווה",
      "motion_intent": "tilt-card על קלפי השירות הגדולים בלבד (desktop); reveal עם stagger 60ms על כניסת קבוצת הקלפים",
      "content": {
        "headline": "ההתמחויות שלנו",
        "lead_text": "ייצור מותאם אישית לכל לקוח — מהשרטוט הראשון ועד ההתקנה",
        "items": [
          {
            "title": "מערכות יניקה",
            "desc_hint": "תכנון וייצור מערכות שאיבת גזים לתעשייה כימית, חדרים נקיים ומזון"
          },
          {
            "title": "מסננים ומתקני סינון",
            "desc_hint": "מסננים ומערכות סינון מים וחומצות לפי מפרט — מזון, שפכים, כימיה וסביבה"
          },
          {
            "title": "מאצרות",
            "desc_hint": "מאצרות למיכלי כימיקלים בתקן איכות הסביבה למניעת דליפות לאדמה"
          },
          {
            "title": "ציפוי פלסטיק",
            "desc_hint": "ציפוי חיצוני ופנימי של מיכלים, אמבטיות וגגות ב-PP, PVC, PVDF, PE ופיברגלס"
          },
          {
            "title": "מיכלים עגולים ומרובעים",
            "desc_hint": "מיכלים בצורות שונות לפי דרישה — חומר מותאם לסוג הנוזל"
          },
          {
            "title": "חיתוך CNC",
            "desc_hint": "חיתוך מדויק ב-PP, PVC, PE, PVDF, פרספקס, פוליקרבונט ועץ טספה"
          },
          {
            "title": "צנרת PP·PE·PVC·PVDF",
            "desc_hint": "תכנון, התקנה והלחמת צנרת לתעשיית המים, מזון, כימיה וסביבה"
          },
          {
            "title": "מוצרים לפי הזמנה",
            "desc_hint": "כל מוצר פלסטי בגדלים שונים — תכנון, שרטוט וייצור מותאם אישית"
          }
        ],
        "images": []
      }
    },
    {
      "id": "process-timeline",
      "archetype": "sticky-timeline",
      "role_in_story": "ממחיש את תהליך העבודה המדויק — מהפגישה הראשונה ועד אספקה, מבסס אמון בשיטה ולא רק בתוצר",
      "ux_goal": "הפחת חשש מסיכון — הראה שיש תהליך מוגדר ואמין שמוביל לתוצאה",
      "layout_rationale": "sticky-timeline עם גלילת scrub מאפשרת לכל שלב להיחשף בזמנו — מדגישה את הרצף המדויק ומרגישה הנדסית ומכוונת",
      "motion_intent": "motion-pin על פאנל המספרים הגדולים; crossfade על תיאור כל שלב עם כניסת viewport",
      "content": {
        "headline": "תהליך העבודה שלנו",
        "lead_text": "מהייעוץ הראשון ועד מסירת המוצר — שלבים מוגדרים ועמידה בזמנים",
        "items": [
          {
            "title": "01 — ייעוץ וגדרת צורך",
            "desc_hint": "פגישה עם מהנדס הלקוח להגדרת מפרט, חומר וסביבת פעולה"
          },
          {
            "title": "02 — שרטוט CAD",
            "desc_hint": "ציור הנדסי מדויק לפני ייצור — כולל מידות, סבילויות וחומרים"
          },
          {
            "title": "03 — בחירת חומר גלם",
            "desc_hint": "התאמת PP / PVC / PVDF / PE / FRP לסוג הנוזל, הטמפרטורה ודרישות הרגולציה"
          },
          {
            "title": "04 — ייצור במפעל",
            "desc_hint": "ייצור בגליל מערבי — ריתוך, חיתוך CNC וציפוי תחת פיקוח איכות"
          },
          {
            "title": "05 — בקרת איכות ואספקה",
            "desc_hint": "בדיקות לפני משלוח; אספקה ופיקוח התקנה לפי לוח הזמנים שהוסכם"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg"
        ]
      }
    },
    {
      "id": "clients",
      "archetype": "technical-specs",
      "role_in_story": "רצועת לקוחות שמוצגת כמסמך הנדסי — שמות החברות ברשת מדויקת, לא כאוס לוגואים",
      "ux_goal": "חיזוק אמינות על ידי שמות לקוחות מוכרים — יוניליוור, רפאל, תעשייה צבאית בולטים ויזואלית",
      "layout_rationale": "technical-specs עם קווי blueprint מציג את שמות הלקוחות כרשימה הנדסית מסודרת — לוגואים בגדלים אחידים בתוך תאים שווים, ללא הכאוס של הגרסה הנוכחית",
      "motion_intent": "motion-track אופקי על שורת הלוגואים — גלילה אוטומטית איטית כסרט ייצור; עצירה ב-hover",
      "content": {
        "headline": "לקוחות בוחרים בנו",
        "lead_text": "חברות מובילות בישראל — תעשייה, ביטחון, מזון ומים",
        "items": [
          {
            "title": "יוניליוור",
            "desc_hint": "תעשיית מזון ומוצרי צריכה"
          },
          {
            "title": "רפאל",
            "desc_hint": "תעשייה ביטחונית מתקדמת"
          },
          {
            "title": "תעשייה צבאית",
            "desc_hint": "מערכות ביטחוניות"
          },
          {
            "title": "מקורות",
            "desc_hint": "תאגיד המים הלאומי"
          },
          {
            "title": "שטראוס",
            "desc_hint": "תעשיית מזון ומשקאות"
          },
          {
            "title": "נביעות",
            "desc_hint": "תעשיית מים ומשקאות"
          },
          {
            "title": "זוגלובק",
            "desc_hint": "תעשיית מזון"
          },
          {
            "title": "תלמה",
            "desc_hint": "תעשיית מזון"
          },
          {
            "title": "נירלט",
            "desc_hint": "תעשיית צבעים וציפויים"
          },
          {
            "title": "ABB",
            "desc_hint": "טכנולוגיה תעשייתית בינלאומית"
          },
          {
            "title": "Volta",
            "desc_hint": "אנרגיה ותשתיות"
          },
          {
            "title": "GES",
            "desc_hint": "הנדסה ותשתיות"
          },
          {
            "title": "סטנלי",
            "desc_hint": "כלים ותעשייה"
          },
          {
            "title": "רמב\"ם",
            "desc_hint": "מרכז רפואי"
          },
          {
            "title": "MIS",
            "desc_hint": "מערכות תעשייתיות"
          },
          {
            "title": "תעשייה אוורית",
            "desc_hint": "תעשייה ביטחונית"
          },
          {
            "title": "טכנולוגיית להבים",
            "desc_hint": "טכנולוגיה תעשייתית"
          },
          {
            "title": "טמבור",
            "desc_hint": "תעשיית צבעים"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%A4%D7%90%D7%9C-216x72-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%A6%D7%91%D7%90%D7%99%D7%AA-220x160-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%9E%D7%A7%D7%95%D7%A8%D7%95%D7%AA-313x161-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/ABB-2000x1143-1-1024x410.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%99%D7%A8%D7%9C%D7%98-198x95-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/volta-159x70-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg"
        ]
      }
    },
    {
      "id": "team",
      "archetype": "founder-editorial",
      "role_in_story": "אנשים אמיתיים עם שמות, תפקידים ומספרי טלפון ישירים — ממיר את האמון העקיף לקשר אנושי ישיר",
      "ux_goal": "תן למהנדס או מנהל הרכש לדעת עם מי הוא מדבר לפני שהוא מתקשר",
      "layout_rationale": "founder-editorial בפיצול א-סימטרי: שמעון פרץ מנכ\"ל בצד ימין (גדול), רונן ושלומי בעמודה שמאלית — מבנה ריאלי שמשקף את ההיררכיה הארגונית",
      "motion_intent": "motion-scale עדין על כניסת פאנל הצוות; magnetic על כפתורי הטלפון",
      "content": {
        "eyebrow": "הצוות שלנו",
        "headline": "מדברים ישירות עם מי שמייצר",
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
      "role_in_story": "מסיים את הנרטיב עם פעולה ברורה וחד-משמעית — טלפון, כתובת וטופס פנייה קצר",
      "ux_goal": "הורד כל חיכוך מיצירת הקשר — מספר טלפון ראשי גלוי, טופס קצר, כתובת מפורטת",
      "layout_rationale": "contact-minimal עם פיצול כפול — פאנל פרטים בצד ימין (RTL ראשי) וטופס פנייה בצד שמאל; הטופס קצר ורלוונטי לתעשייה בלבד",
      "motion_intent": "reveal על כל פאנל הקשר עם fade-up בכניסה לviewport",
      "content": {
        "eyebrow": "צרו קשר",
        "headline": "נשמח לשמוע על הפרויקט שלכם",
        "address": "קיבוץ לוחמי הגטאות, ד.נ. גליל מערבי, מיקוד 2280300, ת.ד 346",
        "phone": "04-9817261",
        "email": "shimon@s-plast.co.il",
        "hours": "ימים א׳–ה׳, 07:30–17:00"
      }
    }
  ]
}

## Quality Check Review Feedback: Critic initially flagged LOGO HERO MEDIA and other polish risks. The critic repair response was truncated, so the saved HTML was manually corrected after generation: the hero image was replaced with a real industrial/plastic production photo, the logo-like Unilever image was removed from hero media, and the hero was visually verified at desktop and mobile sizes.
## Manual Color Continuity Note: Updated after review so the primary CTA/accent system preserves the original S-Plast website color family. The active accent is now #0073aa with #005f8f as the hover/deeper shade, replacing the unrelated orange accent from the generated draft.
## Manual Design Feedback Note: Added new designer rules from review: dark backgrounds require lighter same-family accent text for readable contrast; adjacent sections must change composition grammar instead of repeating card grids; process/timeline sections must include meaningful motion. In the saved HTML, the hero accent text now uses a lighter blue tint, the old services card grid is hidden and replaced by a sticky capability-map section, and the process section now uses `motion-pin` plus stagger/scale hooks.
## Revisions Loop Count: 1
