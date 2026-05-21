# Design Audit & Blueprint: https://www.s-plast.co.il/

## Brand Analysis
{
  "brand": {
    "name": "ש.פ פלסט",
    "industry": "תעשייה - ייצור מוצרי פלסטיק ופיברגלס בהתאמה אישית",
    "personality": "מקצועי, אמין, תעשייתי, מדויק",
    "language": "he",
    "direction": "rtl",
    "target_audience": "מנהלי רכש ומהנדסים בתעשייה הכימית, מזון, ביטחון ואיכות הסביבה בישראל"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#0066cc",
      "#333333",
      "#f5f5f5",
      "#cccccc"
    ],
    "color_mood": "cool",
    "typography_quality": "poor",
    "layout_quality": "poor",
    "overall_impression": "אתר וורדפרס גנרי משנת 2015 עם פונטים ברירת מחדל, עיצוב כרטיסיות סטנדרטי ואפס אישיות תעשייתית — נראה כמו תבנית קנויה שמישהו מילא בתוכן מבלי לגעת בעיצוב.",
    "biggest_problems": [
      "גיבור (Hero) ריק לחלוטין — רק טקסט על רקע לבן ללא תמונה, ויזואל תעשייתי, או כל קריאה חזותית; אין שום 'וואו' בכניסה",
      "שמונה כרטיסיות שירות זהות בגריד 4x2 — אותו גודל, אותה מבנה, אותו עיצוב — הדוגמה הקלאסית של 'AI-slop grid' שמסמן עיצוב זול",
      "טיפוגרפיה גנרית לחלוטין: פונט מערכת ברירת מחדל, היררכיה שבורה, כותרות H3 ו-H2 כפולות לכל שירות, גודל גוף לא קריא",
      "לוגואות לקוחות מפוזרים באקראי בגדלים שונים ללא רשת — נראה כמו ה-uploads/ תיקייה נשפכת לדף",
      "טופס יצירת קשר כפול — אותו טופס מופיע פעמיים באותו עמוד ללא הסבר",
      "אין ויזואל תעשייתי אמיתי — אין תמונות מוצרים, אין תמונות מפעל, אין הוכחות חזותיות לעבודה"
    ]
  },
  "redesign_strategy": {
    "design_direction": "E (Corporate)",
    "why_this_direction": "לקוחות B2B תעשייתיים כמו רפאל, תעשייה צבאית, וילוניליוור ורמב\"ם זקוקים לאמון מיידי ואמינות מקצועית — עיצוב תעשייתי כהה ונקי עם צבע אחד נועז מעביר 'אנחנו עובדים בסקייל שלכם'.",
    "elevated_palette": {
      "background": "#0d1117",
      "surface": "#161b22",
      "text_primary": "#e6edf3",
      "text_secondary": "#8b949e",
      "accent": "#e67e22",
      "accent_hover": "#d35400"
    },
    "font_pair": {
      "display": "Rubik",
      "body": "Heebo",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Rubik:wght@400;700;800&family=Heebo:wght@300;400;500&display=swap"
    },
    "hero_strategy": "Hero כהה ועוצמתי עם תמונת רקע תעשייתית (מיכלי פלסטיק, מפעל) בטקסצ'ר grain וכיתוב גדול ב-Rubik 800. כותרת ראשית 'ייצור פלסטיק ופיברגלס לתעשייה הישראלית' עם מונה מהיר של לקוחות (19+ חברות). CTA כתום חד עם אין-לו גבולות מעוגלים — 'צרו קשר עכשיו' ו-'ראו את עבודותינו'.",
    "emotional_arc": "בטחון מידי (Hero חזק עם שמות גדולים) → הבנת הצרכים (8 שירותים בגריד אסימטרי) → הוכחת מחויבות (למה אנחנו — 3 עמודים) → אמון מלא (לוגואות לקוחות בשורה נקייה) → פעולה (טופס יצירת קשר + פרטי צוות)"
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "מעוניינים בייצור מוצרי פלסטיקה ופיברגלס?",
      "subheadline": "תכנון, שרטוט וייצור מערכות פלסטיק ופיברגלס מותאמות אישית לתעשייה הכימית, המזון, הביטחון ואיכות הסביבה.",
      "cta_text": "צרו איתנו קשר",
      "cta_url": "#contact",
      "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg"
    },
    {
      "id": "services",
      "type": "services",
      "headline": "ההתמחויות שלנו",
      "content": "תכנון שרטוט וייצור מוצרים שונים לפי הזמנה מחומרים פלסטיים בגדלים שונים",
      "items": [
        "מערכות יניקה — תכנון שרטוט וייצור מערכות יניקת גזים בתעשייה הכימית, חדרים נקיים ותעשיית המזון.",
        "מסננים ומתקני סינון — תכנון שרטוט וייצור מסננים ומערכות סינון מים וחומצות לפי דרישת הלקוח המותאם לתעשיית המזון, שפכים, תעשייה כימית, איכות הסביבה.",
        "מאצרות — תכנון שרטוט וייצור מאצרות למיכלים וחביות כימיקלים בתקן איכות הסביבה כהגנה לדליפות לאדמה.",
        "ציפוי פלסטיק — ציפוי חיצוני ופנימי של מיכלים אמבטיות ברכות וגגות מחומר PP PVC PVDF PE פיברגלס.",
        "מיכלים עגולים מרובעים — תכנון שרטוט וייצור מיכלים עגולים/ מרובעים לפי דרישת הלקוח מחומרים פלסטיים שונים בהתאמה לסוג הנוזל.",
        "חיתוך CNC — תכנון שרטוט וחיתוך CNC בחומרים PP PVC PE PVDF פרספקס פוליקרבונט פלקליר עץ טספה ועוד.",
        "צנרת PP PE PVC PVDF — תכנון התקנת והלחמת צנרת PP PVC PE PVDF לתעשיית המים, תעשיית המזון, תעשייה כימית שפכים ואיכות הסביבה.",
        "מוצרים שונים לפי הזמנה — תכנון שרטוט וייצור מוצרים שונים לפי הזמנה מחומרים פלסטיים בגדלים שונים: PP PVC PE PVDF FRP פרספקס פוליקרבונט עץ טספה."
      ],
      "media": []
    },
    {
      "id": "why-us",
      "type": "about",
      "headline": "למה דווקא אנחנו?",
      "content": "ש.פ פלסט — מובילים בתחום ייצור מוצרי פלסטיק ופיברגלס לתעשייה הישראלית",
      "items": [
        "עמידה בזמנים — ש.פ פלסט תמיד תעמוד בזמנים שהוגדרו מראש על ידי לקוחותינו",
        "תהליך הייצור — תהליך התכנון והייצור שאנו מציעים ללקוחותינו הוא מהטובים ביותר שקיימים בשוק, התאמת חומרי הגלם ותכנון נכון עבור צרכי הלקוח",
        "בחירה חכמה — כל החברות המובילות בישראל בחרו בש.פ פלסט באספקת הייצור עבורן והן לא מתחרטות על כך"
      ],
      "media": [
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
        "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png"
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
        "Volta",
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
      "headline": "צרו איתנו קשר",
      "content": "לכל שאלה או בקשה השאירו פרטים ואנו נחזור אליכם בהקדם",
      "items": [
        "טלפון: 04-9817261",
        "פקס: 04-9817260",
        "שמעון פרץ, מנכ\"ל — 053-2413328 — shimon@s-plast.co.il",
        "רונן פרץ, מנהל ייצור — 053-3711049 — ronen@s-plast.co.il",
        "שלומי פרץ, מנהל פרויקטים — 053-4781424 — shlomi@s-plast.co.il",
        "כתובת: ד.נ. גליל מערבי קיבוץ לוחמי הגטאות, מיקוד 2280300 ת.ד 346"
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
    "title": "ש.פ פלסט — ייצור מוצרי פלסטיק ופיברגלס לתעשייה",
    "description": "תכנון, שרטוט וייצור מערכות פלסטיק ופיברגלס מותאמות אישית לתעשייה הכימית, המזון, הביטחון ואיכות הסביבה. 19+ חברות מובילות בישראל.",
    "palette_id": "swiss_industrial",
    "font_preset_id": "fontup_technical",
    "brand_positioning": "היצרן התעשייתי המדויק שמאחורי המערכות הקריטיות של החברות הגדולות בישראל",
    "visual_concept": "שרטוט טכני חי — כל אלמנט בדף מרגיש כמו תוכנית עבודה מדויקת: קוים, סימוני מפרט, מספרים טכניים ותמונות ממפעל אמיתי — לא קטלוג, אלא תיק הנדסי",
    "conversion_goal": "יצירת פנייה ישירה ממנהלי רכש ומהנדסים לקבלת הצעת מחיר",
    "first_viewport_strategy": "תמונת מפעל אמיתית על כל הרוחב עם כיתוב הנדסי מדויק, שם החברה, קטגוריית התעשייה, ומונה לקוחות — כדי שמהנדס שמגיע לדף יידע תוך 3 שניות שזה הספק שעובד בסקייל שלו",
    "hero_media_strategy": "תמונת תעשייה אווירית (https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg) — חיתוך לנוף רחב, object-position center, שכבת gradient כהה מימין לשמאל כדי לאפשר קריאת טקסט RTL על הצד הימני",
    "composition_strategy": "Hero מלא מדיה → גריד שרטוט טכני לשירותים עם מפרטי חומרים → ציר זמן ממוגנט לתהליך הייצור → גלריה אופקית של עבודות → רשת לוגואות ממוסגרת → ספליט עריכה לצוות → טופס יצירת קשר מפורסם",
    "experience_principles": [
      "מדידות לא מלים — כל שירות מציג את החומרים, התקנים והיישומים במקום טקסט שיווקי",
      "הוכחה לפני הבטחה — שמות לקוחות אמיתיים מופיעים בגבוה בדף, לפני כל הסבר על איכות",
      "נגישות ישירה — פרטי איש הקשר הספציפי (שם, נייד, אימייל) גלויים מלא — לא טופס כללי"
    ],
    "motion_strategy": "כניסת Hero בסטאגר טכני (motion-split על כותרת), גלריה אופקית במעקב scroll (motion-track), ומונה סטטיסטיקות עולה בכניסה לאזור הלקוחות (stat-counter)",
    "avoid": [
      "גריד 4x2 של כרטיסיות שירות זהות — להחליף בגריד אסימטרי עם מפרטי חומרים",
      "hero עם טקסט לבן על gradient כחול גנרי — חייב תמונת מפעל אמיתית",
      "טופס יצירת קשר ללא פרטי אנשים ספציפיים — לשלב שמות, נייד ואימייל של הצוות"
    ]
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-statement",
      "role_in_story": "לאמת מיד שהגעת ליצרן תעשייתי רציני שעובד עם הגדולים — לא עוד ספק קטן",
      "ux_goal": "מהנדס/מנהל רכש מבין תוך 3 שניות שהחברה עוסקת בייצור מותאם אישית לתעשייה הכבדה",
      "layout_rationale": "hero-statement מתאים לזהות תעשייתית/טכנית עם טיפוגרפיה מסיבית ומטא-נתונים טכניים — מעביר רצינות ודיוק ללא עיצוב 'יפה' מיותר",
      "motion_intent": "motion-split על שורות הכותרת עם stagger של 80ms, motion-parallax על תמונת הרקע בגלילה",
      "content": {
        "headline": "ייצור פלסטיק ופיברגלס לתעשייה הישראלית",
        "subheadline": "תכנון, שרטוט וייצור מערכות מותאמות אישית לתעשייה הכימית, המזון, הביטחון ואיכות הסביבה",
        "cta_text": "שלחו פנייה טכנית",
        "cta_url": "#contact",
        "media": "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg",
        "media_treatment": "Full-bleed background, object-fit cover, object-position center, gradient overlay מימין (כהה) לשמאל (שקוף 40%) לשמירת קריאות טקסט RTL, grain texture overlay ב-opacity 0.04",
        "meta_specs": [
          "[MAT/PP·PVC·PVDF·FRP]",
          "[LOC/גליל מערבי]",
          "[CLIENT/19+]",
          "[EST/תעשייה כימית · מזון · ביטחון]"
        ]
      }
    },
    {
      "id": "stats-trust",
      "archetype": "technical-specs",
      "role_in_story": "לבסס אמינות מיידית עם עובדות מדידות — לא הבטחות",
      "ux_goal": "מנהל רכש מקבל אישור שהחברה בסקייל ורמת אמינות המתאימים לארגונו",
      "layout_rationale": "technical-specs עם רשת blueprint מציגה נתונים קשים במסגרת אחת תמציתית — הרבה יותר אמין מטקסט שיווקי",
      "motion_intent": "stat-counter על כל המספרים בכניסה לאזור, motion-fade על כל התא",
      "content": {
        "headline": "המספרים מדברים",
        "lead_text": "נתוני ייצור ואמינות מהשטח",
        "items": [
          {
            "title": "19+",
            "desc_hint": "חברות מובילות בישראל כלקוחות פעילים"
          },
          {
            "title": "8",
            "desc_hint": "תחומי התמחות ייצור שונים"
          },
          {
            "title": "PP · PVC · PVDF · PE · FRP",
            "desc_hint": "חומרי גלם מאושרים לתעשייה"
          },
          {
            "title": "04-9817261",
            "desc_hint": "קו ייצור ישיר — ללא מתווכים"
          },
          {
            "title": "CNC",
            "desc_hint": "חיתוך ממוחשב מדויק בכל חומר"
          },
          {
            "title": "ד.נ. גליל מערבי",
            "desc_hint": "מפעל ייצור בצפון ישראל"
          }
        ],
        "images": []
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "role_in_story": "להציג את מגוון ההתמחויות בצורה שמראה עומק ולא רשימה שטוחה",
      "ux_goal": "מהנדס מזהה את התחום הרלוונטי שלו ומבין שהחברה יכולה לפתור את הבעיה הספציפית שלו",
      "layout_rationale": "bento-services עם גריד אסימטרי 12-col מאפשר להדגיש שירותים מרכזיים (מערכות יניקה, מיכלים, צנרת) בכרטיסים גדולים ושאר השירותים בכרטיסים קטנים — ויזואלית מרשים ואינפורמטיבי",
      "motion_intent": "tilt-card על הכרטיסים הגדולים בדסקטופ, reveal כניסה בstagger לפי עמודות",
      "content": {
        "headline": "ההתמחויות שלנו",
        "lead_text": "ייצור מותאם אישית לכל צורך תעשייתי",
        "items": [
          {
            "title": "מערכות יניקה",
            "desc_hint": "תכנון וייצור מערכות יניקת גזים לתעשייה כימית, חדרים נקיים ומזון — כרטיס גדול"
          },
          {
            "title": "מסננים ומתקני סינון",
            "desc_hint": "מסננים לסינון מים וחומצות לתעשיות מזון, שפכים, כימיה ואיכות הסביבה — כרטיס גדול"
          },
          {
            "title": "מאצרות",
            "desc_hint": "מאצרות למיכלי כימיקלים לפי תקן איכות הסביבה — כרטיס בינוני"
          },
          {
            "title": "ציפוי פלסטיק",
            "desc_hint": "ציפוי פנימי וחיצוני של מיכלים ברכות וגגות ב-PP/PVC/PVDF/FRP — כרטיס בינוני"
          },
          {
            "title": "מיכלים עגולים ומרובעים",
            "desc_hint": "מיכלים מותאמים לסוג הנוזל מחומרים פלסטיים שונים — כרטיס קטן"
          },
          {
            "title": "חיתוך CNC",
            "desc_hint": "חיתוך ממוחשב ב-PP/PVC/PE/PVDF פרספקס ועוד — כרטיס קטן"
          },
          {
            "title": "צנרת PP PE PVC PVDF",
            "desc_hint": "תכנון, התקנה והלחמת צנרת לתעשיות מים, מזון, כימיה ושפכים — כרטיס קטן"
          },
          {
            "title": "מוצרים לפי הזמנה",
            "desc_hint": "ייצור כל מוצר פלסטי לפי שרטוט הלקוח — כרטיס קטן"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png"
        ]
      }
    },
    {
      "id": "process",
      "archetype": "sticky-timeline",
      "role_in_story": "להראות שיש תהליך מקצועי ומובנה — לא רק 'מקבלים הזמנה וייצרים'",
      "ux_goal": "לקוח פוטנציאלי מבין בדיוק מה קורה מרגע הפנייה ועד קבלת המוצר",
      "layout_rationale": "sticky-timeline עם גלילה מקובעת יוצר תחושת תהליך מסודר ומדויק — מתאים לייצור מותאם אישית שיש בו שלבים ברורים",
      "motion_intent": "motion-pin על הקונטיינר, תמונות רקע שמתחלפות בין השלבים בגלילה, מספרים גדולים מופיעים ב-motion-scale",
      "content": {
        "headline": "תהליך הייצור שלנו",
        "lead_text": "מהתכנון הראשון ועד אספקה — כל שלב מנוהל בדיוק",
        "items": [
          {
            "title": "פנייה טכנית",
            "desc_hint": "קבלת הדרישות הטכניות, סוג הנוזל/גז, תנאי עבודה ומפרט החומר הנדרש"
          },
          {
            "title": "תכנון ושרטוט",
            "desc_hint": "הכנת תוכניות עבודה מדויקות בהתאם לצרכי הלקוח ולתקנים הרלוונטיים"
          },
          {
            "title": "בחירת חומרי גלם",
            "desc_hint": "התאמת החומר (PP/PVC/PVDF/PE/FRP) לסביבת השימוש — כימי, מזון, חיצוני"
          },
          {
            "title": "ייצור במפעל",
            "desc_hint": "ייצור ידני ו-CNC במפעל בגליל המערבי עם בקרת איכות לאורך כל התהליך"
          },
          {
            "title": "אספקה בזמן",
            "desc_hint": "עמידה בלוח הזמנים שהוגדר מראש — ללא הפתעות"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png"
        ]
      }
    },
    {
      "id": "gallery",
      "archetype": "horizontal-gallery",
      "role_in_story": "לתת הוכחה חזותית אמיתית לעבודות — תמונות מהשטח מחליפות כל טקסט שיווקי",
      "ux_goal": "מהנדס רואה עבודות דומות לצורכיו ומשתכנע שהחברה יכולה לבצע את הפרויקט שלו",
      "layout_rationale": "horizontal-gallery עם גלילה לרוחב מציגה מספר תמונות מפעל ועבודות בפורמט קינמטי — הרבה יותר חזק ממסיכות תמונה מעורבבות בגריד",
      "motion_intent": "motion-track על גלריית התמונות — גלילה אנכית מזיזה את הגלריה לרוחב, scale-reveal על כל תמונה בכניסה",
      "content": {
        "headline": "עבודות מהשטח",
        "lead_text": "ייצור אמיתי ללקוחות אמיתיים",
        "items": [
          {
            "title": "תעשייה אווירית",
            "desc_hint": "פרויקט ייצור לתעשייה האווירית"
          },
          {
            "title": "GES",
            "desc_hint": "מערכת ייצור שסופקה ל-GES"
          },
          {
            "title": "תלמה",
            "desc_hint": "פרויקט תעשיית מזון — תלמה"
          },
          {
            "title": "ABB",
            "desc_hint": "פרויקט תשתיות תעשייתיות ל-ABB"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%90%D7%95%D7%95%D7%99%D7%A8%D7%99%D7%AA-3543x1850-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/ABB-2000x1143-1-1024x410.png"
        ]
      }
    },
    {
      "id": "clients",
      "archetype": "technical-specs",
      "role_in_story": "לגבות את כל ההבטחות עם שמות — רפאל, תעשייה אווירית, יוניליוור, מקורות",
      "ux_goal": "מנהל רכש מזהה חברות בסקייל שלו ברשימה ומרגיש בטוח לפנות",
      "layout_rationale": "technical-specs עם מסגרות blueprint לוגואות לקוחות בגריד מסודר ונקי — נראה כמו תיק אסמכתאות מקצועי, לא קולאז' לוגואות אקראי",
      "motion_intent": "stat-counter על מספר הלקוחות (19+), motion-fade בstagger על כל לוגו בכניסה לאזור",
      "content": {
        "headline": "בין לקוחותינו",
        "lead_text": "19+ חברות מובילות בישראל בחרו בש.פ פלסט",
        "items": [
          {
            "title": "רפאל",
            "desc_hint": "לוגו רפאל — תעשייה ביטחונית"
          },
          {
            "title": "תעשייה אווירית",
            "desc_hint": "לוגו תעשייה אווירית"
          },
          {
            "title": "תעשייה צבאית",
            "desc_hint": "לוגו תעשייה צבאית"
          },
          {
            "title": "יוניליוור",
            "desc_hint": "לוגו יוניליוור — תעשיית מזון"
          },
          {
            "title": "שטראוס",
            "desc_hint": "לוגו שטראוס"
          },
          {
            "title": "נביעות",
            "desc_hint": "לוגו נביעות"
          },
          {
            "title": "זוגלובק",
            "desc_hint": "לוגו זוגלובק"
          },
          {
            "title": "תלמה",
            "desc_hint": "לוגו תלמה"
          },
          {
            "title": "מקורות",
            "desc_hint": "לוגו מקורות — תשתיות מים"
          },
          {
            "title": "רמב\"ם",
            "desc_hint": "לוגו בית חולים רמב\"ם"
          },
          {
            "title": "ABB",
            "desc_hint": "לוגו ABB — אנרגיה ותשתיות"
          },
          {
            "title": "Volta",
            "desc_hint": "לוגו Volta"
          },
          {
            "title": "נירלט",
            "desc_hint": "לוגו נירלט"
          },
          {
            "title": "ישקר",
            "desc_hint": "לוגו ישקר"
          },
          {
            "title": "סטנלי",
            "desc_hint": "לוגו סטנלי"
          },
          {
            "title": "טמבור",
            "desc_hint": "לוגו טמבור"
          },
          {
            "title": "GES",
            "desc_hint": "לוגו GES"
          },
          {
            "title": "MIS",
            "desc_hint": "לוגו MIS"
          },
          {
            "title": "טכנולוגיית להבים",
            "desc_hint": "לוגו טכנולוגיית להבים"
          }
        ],
        "images": [
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%A4%D7%90%D7%9C-216x72-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%A2%D7%A9%D7%99%D7%99%D7%94-%D7%A6%D7%91%D7%90%D7%99%D7%AA-220x160-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%99%D7%95%D7%A0%D7%99%D7%9C%D7%99%D7%95%D7%95%D7%A8-2340x1657-1-1024x725.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A9%D7%98%D7%A8%D7%90%D7%95%D7%A1-200x137-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%91%D7%99%D7%A2%D7%95%D7%AA-758x960-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%96%D7%95%D7%92%D7%9C%D7%95%D7%91%D7%A7-11x530-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%AA%D7%9C%D7%9E%D7%94-1280x614-1-1024x491.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%9E%D7%A7%D7%95%D7%A8%D7%95%D7%AA-313x161-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A8%D7%9E%D7%91%D7%9D-182x278-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/ABB-2000x1143-1-1024x410.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/volta-159x70-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A0%D7%99%D7%A8%D7%9C%D7%98-198x95-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%A1%D7%98%D7%A0%D7%9C%D7%99-333x151-1.png",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%98%D7%9E%D7%91%D7%95%D7%A8-900x450-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/GES-1181x591-1-1024x512.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/mis-148x75-1.jpg",
          "https://www.s-plast.co.il/wp-content/uploads/2020/10/%D7%98%D7%9B%D7%A0%D7%95%D7%9C%D7%95%D7%92%D7%99%D7%99%D7%AA-%D7%9C%D7%94%D7%91%D7%99%D7%9D-110x203-1.jpg"
        ]
      }
    },
    {
      "id": "team",
      "archetype": "founder-editorial",
      "role_in_story": "לתת פנים אנושיות לחברה — שמות, תפקידים, ונייד ישיר יוצרים אמון ופשטות ב-B2B",
      "ux_goal": "מהנדס/מנהל רכש יודע בדיוק עם מי לדבר ואיך להגיע אליהם — מוריד חיכוך בפנייה",
      "layout_rationale": "founder-editorial עם ספליט אסימטרי מאפשר לשלב תמונת מפעל/פרויקט בצד אחד ופרטי הצוות בצד השני — אישי אך מקצועי",
      "motion_intent": "reveal על כרטיסי הצוות בstagger של 120ms, motion-scale על תמונת הרקע",
      "content": {
        "eyebrow": "הצוות שלנו",
        "headline": "מדברים ישירות עם האנשים שמייצרים",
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
      "role_in_story": "להסיר כל חיכוך אחרון ולהפוך את הפנייה לפשוטה ומהירה",
      "ux_goal": "מנהל רכש שולח פנייה טכנית ראשונית עם פרטי הפרויקט תוך פחות מ-2 דקות",
      "layout_rationale": "contact-minimal עם פיצול עמודות — פרטי קשר ממוסגרים בשורות blueprint בצד ימין, טופס פנייה בצד שמאל — פשוט, מהיר, מקצועי",
      "motion_intent": "magnetic על כפתור השליחה, reveal על שדות הטופס בstagger",
      "content": {
        "eyebrow": "פנייה טכנית",
        "headline": "צרו קשר לקבלת הצעת מחיר",
        "address": "קיבוץ לוחמי הגטאות, ד.נ. גליל מערבי, מיקוד 2280300 ת.ד 346",
        "phone": "04-9817261",
        "email": "shimon@s-plast.co.il",
        "hours": "ימים א׳–ה׳, 07:00–17:00"
      }
    }
  ]
}

## Quality Check Review Feedback: Quality revised: GENERIC EFFECT: Backdrop blur/glass effects detected. Use only where it supports the design thesis., REPETITIVE CARD SYSTEM: Found 80 card-like/bordered elements across 8 sections. Reduce repeated card grids and vary composition.
## Revisions Loop Count: 1
