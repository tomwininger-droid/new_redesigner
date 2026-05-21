# Design Audit & Blueprint: https://yogalaya.co.il/

## Brand Analysis
{
  "brand": {
    "name": "יוגה לאיה",
    "industry": "yoga studio",
    "personality": "introspective, grounded, authentic, unhurried",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Adults in Haifa and Carmel Coast seeking balance, stress relief, and genuine yogic practice — from complete beginners to experienced practitioners and teachers"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#f5f5f5",
      "#333333",
      "#7db5a0"
    ],
    "color_mood": "mixed",
    "typography_quality": "poor",
    "layout_quality": "poor",
    "overall_impression": "A WordPress blog dressed up as a yoga studio website — walls of RTL text with no visual breathing room, no hierarchy, and zero sense of the stillness the practice promises.",
    "biggest_problems": [
      "Massive unbroken text blocks with no visual rhythm — the site explains yoga at length but never lets the reader breathe, which is the opposite of what yoga teaches",
      "No typographic hierarchy at all: body copy, headers, philosophical quotes, and practical info are all rendered at nearly the same visual weight, making it impossible to scan",
      "The hero drops straight into a long philosophical essay instead of establishing identity, place, and a single clear invitation — visitors must read 800 words before understanding what the studio offers",
      "RTL layout is treated as an afterthought — the structure is a left-to-right WordPress template with Hebrew poured in, not a purpose-built RTL composition",
      "Images are scattered mid-paragraph at tiny thumbnail sizes (the turtle PNG at 208px wide, the studio photos buried deep in the page) rather than used as anchoring visual moments",
      "The GIF — the most cinematic asset on the site — is placed as a small inline image rather than used as the hero visual it clearly was shot to be",
      "No clear service menu, schedule teaser, or pricing signal above the fold — a prospective student cannot answer 'what classes exist and when?' without significant scrolling and clicking away",
      "Generic WordPress footer and navigation; no visual identity system tying the brand mark to the page palette"
    ]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury)",
    "why_this_direction": "Vijnana yoga is a lineage-based, philosophically serious practice — it deserves the same warm-paper editorial restraint and considered typography that a high-end retreat center or arts publication would command, not the breezy pastel softness of a generic wellness brand.",
    "elevated_palette": {
      "background": "#f7f3ee",
      "surface": "#ede8e1",
      "text_primary": "#1e1a16",
      "text_secondary": "#5a5048",
      "accent": "#7a6e5f",
      "accent_hover": "#3d2e1e"
    },
    "font_pair": {
      "display": "Frank Ruhl Libre",
      "body": "Heebo",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@300;400;500&family=Heebo:wght@300;400;500&display=swap"
    },
    "hero_strategy": "Full-viewport hero with the GIF as a dark-overlaid background (object-fit cover, 30% opacity overlay in warm near-black), the studio name as a large Frank Ruhl Libre light-weight headline in warm cream, the Patanjali quote set as an italic editorial subline, and a single squared CTA 'הרשמו לשיעור היכרות' — the first viewport communicates stillness, lineage, and a clear action before a word of explanation is read",
    "emotional_arc": "Arrival & stillness (hero) → What is this practice? (philosophy distilled to 3 clean paragraphs) → What can I take? (services grid: group classes, children, therapeutic, private) → Where & when? (location + schedule CTA) → Who teaches? (Laya's lineage story) → Join us (contact / registration)"
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "יוגה לאיה",
      "subheadline": "יוגה היא הגבלת תנודות התודעה… אימון זה מכה שורש כשמבוצע כראוי, בהתמדה ולאורך זמן",
      "cta_text": "הרשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif"
    },
    {
      "id": "philosophy",
      "type": "about",
      "headline": "מה זו יוגה?",
      "content": "תרגול יוגה משלב פעילות גופנית לצד חקירת ואימון התודעה. תרגול קבוע ביוגה מסייע בהרגעת הגוף והנפש ולכן היא מומלצת מאוד במיוחד לאלה מאתנו שחשים עצמם במרוץ בלתי פוסק בין העבודה, הבית, המטלות ושגרת היום יום. מקור המילה יוגה בסנסקריט ומשמעותה היא 'איחוד' — היוגה היא דרך חיים שבאמצעותה יכול האדם למצוא את החיבור שלו עם הרוח ובעזרת כך ללמוד לחיות את חייו מתוך רוגע ואיזון פנימי.",
      "items": [
        "ASANA — תנוחות גוף ותנועה",
        "Pranayama — תרגילי נשימה",
        "מדיטציה",
        "לימוד עצמי — פילוסופיה וחקירה פנימית"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מחפשים קורס יוגה בחיפה?",
      "content": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון ויג'נאנה יוגה, שאדו יוגה, ויניאסה יוגה לכל הרמות החל ממתחילים לגמרי ועד קורסי העמקה למתרגלי יוגה ותיקים ומורים ליוגה. ישנם שיעורים יותר עדינים ושיעורים יותר דינאמיים. כל אחד יוכל למצוא את השיעור, השעה והמורה המתאימים לו.",
      "items": [
        "שיעורי קבוצה — ויג'נאנה, שאדו, ויניאסה — לכל הרמות",
        "יוגה לילדים",
        "יוגה לתינוקות ואמהות",
        "יוגה טיפולית",
        "שיעורים פרטניים — מותאמים לצרכי התלמיד",
        "קורסי העמקה למתרגלים ותיקים ומורים"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    },
    {
      "id": "teacher",
      "type": "about",
      "headline": "איזו יוגה אנחנו עושים?",
      "content": "התחלתי לתרגל בגיל 15 ומאז זכיתי ללמוד ולהתאמן תחת מורים מדהימים ושונים מאוד. מכולם למדתי והם עיצבו את התפיסה שלי את היוגה והאימון. במשך שנים רבות למדתי עם אורית סן גופטה — המייסדת של ויג'נאנה יוגה, והוכשרתי כמורה לויג'נאנה יוגה. לאחר מכן הובילו אותי החיים ללמוד שנים ארוכות עם דודי מלכא, שמלמד שאדו יוגה, ויחד עם תרגול של שנים במדיטציית ויפאסנה — האימון וההוראה שלי הן בהשראת המורים וה'זרמים' האלה.",
      "items": [
        "ויג'נאנה יוגה — אורית סן גופטה",
        "שאדו יוגה — דודי מלכא",
        "מדיטציית ויפאסנה"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/01/yogalaya-logo.png",
        "https://yogalaya.co.il/wp-content/uploads/2025/02/logo_vijnana-1.png"
      ]
    },
    {
      "id": "location",
      "type": "about",
      "headline": "הסטודיו שלנו",
      "content": "סטודיו הבית שלנו בחיפה נעים מאוד, עם רצפת עץ אמיתית ושפע של חניה חינמית בצמוד לסטודיו. הן ברחוב והן בחניון של בריכת מכבי הצמוד. ממוקם ברח' דרך הים 14 שבחיפה. כמו כן מתקיימים שיעורי ויג'נאנה יוגה, ויניאסה יוגה ושדו יוגה בכפר האומנים עין הוד ובקיבוץ בית אורן שבחוף הכרמל.",
      "items": [
        "דרך הים 14, חיפה",
        "חניה חינמית צמודה — רחוב + חניון מכבי",
        "כפר האומנים עין הוד",
        "קיבוץ בית אורן, חוף הכרמל"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    },
    {
      "id": "cta",
      "type": "cta",
      "headline": "להתראות ביוגה",
      "content": "שיעורי ויג'נאנה יוגה בחיפה מתקיימים לאורך כל השבוע בשעות שונות כדי שתוכלו לבחור את היום והשעה המתאימים לכם במהלך השבוע ולשלב את האימון בתוך שגרת חייכם העמוסה.",
      "cta_text": "הרשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif"
    }
  ]
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "יוגה לאיה — סטודיו יוגה בחיפה",
    "description": "סטודיו יוגה לאיה בחיפה — שיעורי ויג'נאנה, שאדו וויניאסה יוגה לכל הרמות. עין הוד וחוף הכרמל. הרשמו לשיעור היכרות.",
    "palette_id": "warm_editorial",
    "font_preset_id": "heritage",
    "brand_positioning": "סטודיו יוגה שורשי ורציני בחיפה — מקום שבו תרגול גופני ועבודת תודעה נפגשים בעומק, לא בבריק.",
    "visual_concept": "דף שנשימה אחת ארוכה. כל מעבר בין סקשן הוא רגע של עצירה — לא אנימציה לשם אנימציה, אלא מרווח שמאפשר לתוכן לשקוע. כמו מדיטציית ויפאסנה: מה שנשאר אחרי שמוסרים את העודף.",
    "conversion_goal": "הרשמה לשיעור היכרות דרך מערכת ארבוקס",
    "first_viewport_strategy": "הגיף של הסטודיו ממלא את כל המסך, שם הסטודיו בפונט פרנק רול ליבר קל ובהיר, ציטוט פטנג׳לי כשורת סאב כמו כתובית עיתונאית, וכפתור CTA בודד מרובע. הביקור הראשון מבין: זה מקום רציני, פה תרגלים, הנה הדלת.",
    "hero_media_strategy": "הגיף DSC_0229-MOTION-1.gif משמש כרקע מלא-מסך עם object-fit cover ואובייקט-פוזישן center. שכבת overlay חמה בצבע #1e1a16 בשקיפות 45% מעמעמת את הגיף מספיק כדי שהטקסט הקרם יקרא בבירור, אך התנועה האורגנית של הגיף ממשיכה לחיות מתחת — מרמזת על נשימה ותנועה בלי לצעוק.",
    "composition_strategy": "הדף בנוי כשלושה אזורי כוח שונים: (1) מסך מלא של מדיה עם טקסט מינימלי — ההגעה; (2) שתי סקשנים עריכתיות בפיצול אסימטרי — הבנה והיצע; (3) גלריה אופקית שחושפת את המקומות — הוכחה חושית. שום שלוש-קארדס חוזרות. כל סקשן שונה במבנה, ביחס מדיה/טקסט, ובמשקל ויזואלי.",
    "experience_principles": [
      "רוגע לפני מידע — כל סקשן מתחיל בנשימה ויזואלית לפני שהוא מסביר",
      "עומק בלי צפיפות — ריווח נדיב, פחות אלמנטים, כל מה שנשאר הוא חיוני",
      "RTL אמיתי — קומפוזיציה שמתחילה מימין, גרף קריאה עברי, לא תרגום של תבנית לטינית"
    ],
    "motion_strategy": "fade-in עדין עם תזוזה קטנה מלמטה כשרכיבים נכנסים לתצוגה — כמו נשימה שמתחדשת; גלריה אופקית נגרכת בסקרול; ללא אנימציות מסיחות.",
    "avoid": [
      "בלוקי טקסט ארוכים ללא היררכיה — כל פסקה חייבת להיות קצרה ומרווחת",
      "כרטיסים אחידים בשלושה עמודות — אסור לחזור על אותו גריד",
      "אייקוני ווילנס גנריים (עלה לוטוס, מנדלה, גלים) — הזהות תגיע מהטיפוגרפיה והצילום האמיתי"
    ]
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "role_in_story": "ביסוס זהות מיידית — שם, תרגול, ואמירה פילוסופית שמבדילה את הסטודיו מחוג הכושר שמעבר לפינה",
      "ux_goal": "מבקר מחליט תוך 5 שניות: 'זה מקום שנכון לי' ולוחץ על הרשמה",
      "layout_rationale": "hero-full-media מוכוון לנסיגה חזקה לתוך חוויה — הגיף מוסיף תנועה אורגנית שמרמזת על תרגול בלי לצעוק, וה-overlay החם שומר על קריאות מושלמת. הרמה הנכונה לסטודיו יוגה רציני.",
      "motion_intent": "hero כניסה עם motion-split על השם ועל הציטוט — שורות נכנסות בזו אחר זו ב-stagger של 120ms; הגיף ב-motion-parallax עדין של 15% על scroll",
      "content": {
        "headline": "יוגה לאיה",
        "subheadline": "יוגה היא הגבלת תנודות התודעה — אימון שמכה שורש בהתמדה ולאורך זמן",
        "cta_text": "הרשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif",
        "media_treatment": "object-fit: cover, object-position: center, מסך מלא, overlay חמה #1e1a16 בשקיפות 45% — התנועה האורגנית של הגיף גלויה, הטקסט קריא",
        "meta_specs": [
          "חיפה / עין הוד / חוף הכרמל",
          "ויג׳נאנה · שאדו · ויניאסה"
        ]
      }
    },
    {
      "id": "philosophy",
      "archetype": "founder-editorial",
      "role_in_story": "להסביר בלי לרצות — מה זו יוגה וויג׳נאנה בפרט, בשפה שמכבדת את המבקר",
      "ux_goal": "המבקר מבין שזה לא חוג כושר — זו שיטה מבוססת עם עומק, מה שמצדיק להמשיך לקרוא",
      "layout_rationale": "founder-editorial נותן מרחב לטקסט מהותי בצד ולמדיה עדינה בצד השני — הצב כסמל בצד ימין, פסקאות קצרות בצד שמאל. אסימטריה עיתונאית ולא כרטיסים שווים.",
      "motion_intent": "reveal עדין על הטקסט כשנכנס לתצוגה — opacity + translateY(24px) ב-600ms",
      "content": {
        "eyebrow": "מה זו יוגה",
        "headline": "גוף, נשימה, תודעה — בסדר הזה",
        "body_hint": "הסבר קצר על יוגה כאיחוד גוף ונפש, מקור המילה בסנסקריט, ורשימת ארבעת עמודי התרגול: אסנה, פראנאיאמה, מדיטציה, לימוד עצמי",
        "team_members": [],
        "signature": "לאיה",
        "media": "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png",
        "media_treatment": "תמונת הצב בצד ימין, גובה 320px, object-fit contain על רקע ניוד חמה — סמל מכוון לא אלמנט דקורטיבי"
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "role_in_story": "מה אפשר לעשות כאן — רשימת השיעורים מוצגת בצורה ויזואלית ברורה",
      "ux_goal": "המבקר מזהה שיש שיעור שמתאים לרמה ולזמן שלו ומעוניין להירשם",
      "layout_rationale": "bento-services עם גריד אסימטרי מאפשר לשיעורי הקבוצה לתפוס כרטיס גדול (6 עמודות) עם תמונה אמיתית מהסטודיו, ושאר השירותים (ילדים, טיפולית, פרטני) כרטיסים קטנים — היררכיה ברורה בלי רשימה שטוחה.",
      "motion_intent": "tilt-card על כרטיסי הבנטו בדסקטופ; hover state: פונט גדל ורקע הופך לצבע אדמה כהה עם טקסט קרם",
      "content": {
        "headline": "שיעורי יוגה בחיפה",
        "lead_text": "ויג׳נאנה, שאדו וויניאסה לכל הרמות — ממתחיל מוחלט ועד מורים ותיקים",
        "items": [
          {
            "title": "שיעורי קבוצה",
            "desc_hint": "ויג׳נאנה, שאדו וויניאסה לכל הרמות — עדין ודינאמי"
          },
          {
            "title": "יוגה לילדים",
            "desc_hint": "שיעורים מותאמים לגיל ולאנרגיה של ילדים"
          },
          {
            "title": "יוגה לתינוקות ואמהות",
            "desc_hint": "שיעורים מיוחדים לאחר לידה עם התינוק"
          },
          {
            "title": "יוגה טיפולית",
            "desc_hint": "גישה מכוונת לצרכים גופניים וטיפוליים ספציפיים"
          },
          {
            "title": "שיעורים פרטניים",
            "desc_hint": "תוכנית אישית מותאמת לתלמיד"
          },
          {
            "title": "קורסי העמקה",
            "desc_hint": "למתרגלים ותיקים ומורים המבקשים להעמיק"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
        ]
      }
    },
    {
      "id": "lineage",
      "archetype": "sticky-timeline",
      "role_in_story": "מסלול הכשרה של לאיה — מה שנותן לגיטימציה ועומק להוראה שלה",
      "ux_goal": "המבקר מבין שיש כאן מורה עם שורשים אמיתיים, לא קורס אונליין",
      "layout_rationale": "sticky-timeline מתאים בדיוק לסיפור כרונולוגי של התפתחות — כל שלב בתרגול ובהכשרה מופיע כנקודת ציר עם מספר דקורטיבי גדול, וכיוון RTL שומר על סדר קריאה עברי טבעי.",
      "motion_intent": "motion-pin על הסקשן עם crossfade של רקע בין שלבי הציר — כל שלב מגלה תמונה או טקסטורה רקע שונה בגלילה",
      "content": {
        "headline": "שורשי התרגול",
        "lead_text": "שנות לימוד עם מורים ייחודיים עיצבו גישה שמשלבת מספר זרמים",
        "items": [
          {
            "title": "ויג׳נאנה יוגה",
            "desc_hint": "שנות לימוד עם אורית סן גופטה, מייסדת השיטה — הכשרה מלאה כמורה"
          },
          {
            "title": "שאדו יוגה",
            "desc_hint": "לימוד מעמיק עם דודי מלכא לאורך שנים ארוכות"
          },
          {
            "title": "ויפאסנה",
            "desc_hint": "תרגול מתמשך במדיטציית ויפאסנה שמזין את ההוראה"
          },
          {
            "title": "15 שנות תרגול",
            "desc_hint": "תחילת התרגול בגיל 15 — יוגה כדרך חיים, לא כפעילות"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/01/yogalaya-logo.png",
          "https://yogalaya.co.il/wp-content/uploads/2025/02/logo_vijnana-1.png"
        ]
      }
    },
    {
      "id": "gallery",
      "archetype": "horizontal-gallery",
      "role_in_story": "חוויה חושית של המקומות — חיפה, עין הוד, בית אורן — כדי שהמבקר ירגיש שהוא שם",
      "ux_goal": "המבקר מחובר רגשית למקום ורוצה להגיע",
      "layout_rationale": "horizontal-gallery מאפשר לשלושת המיקומים לקבל טיפול ויזואלי נדיב — כל תמונה גדולה ומרווחת, עם כתובית סריף אלגנטית. הגלילה האופקית מוסיפה תחושת מסע.",
      "motion_intent": "motion-track על ה-gallery strip — גלילה ורטיקלית מפעילה תנועה אופקית; scale-reveal עדין על כל תמונה כשנכנסת לפריים",
      "content": {
        "headline": "המקומות שלנו",
        "lead_text": "סטודיו הבית בחיפה ושיעורים בחוף הכרמל ובעין הוד",
        "items": [
          {
            "title": "דרך הים 14, חיפה",
            "desc_hint": "סטודיו עם רצפת עץ אמיתית וחניה חינמית צמודה"
          },
          {
            "title": "כפר האומנים עין הוד",
            "desc_hint": "שיעורים בלב הכפר האמנותי בהר הכרמל"
          },
          {
            "title": "קיבוץ בית אורן, חוף הכרמל",
            "desc_hint": "ויג׳נאנה ושאדו יוגה על רקע הים והכרמל"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg",
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg"
        ]
      }
    },
    {
      "id": "teacher",
      "archetype": "founder-editorial",
      "role_in_story": "הפנים מאחורי הסטודיו — לאיה כאדם, לא כמותג",
      "ux_goal": "חיבור אנושי שמחזק אמון ומניע לפנייה ישירה",
      "layout_rationale": "founder-editorial עם חלוקת 60/40 — צילום של לאיה (מתמונות הסטודיו) בצד שמאל, סיפור בצד ימין. חתימה בפונט פרנק רול ליבר קורסיבי מתחת לטקסט כמו מכתב אישי.",
      "motion_intent": "reveal עם עיכוב על הצילום — התמונה נכנסת אחרי הטקסט ב-200ms עיכוב, כאילו המורה מגיעה אחרי שהדברים נאמרו",
      "content": {
        "eyebrow": "המורה",
        "headline": "לאיה",
        "body_hint": "סיפור קצר על תחילת התרגול בגיל 15, ההשפעות של אורית סן גופטה, דודי מלכא, ומדיטציית ויפאסנה על דרך ההוראה",
        "team_members": [
          {
            "name": "לאיה",
            "role": "מורה ויוזמת הסטודיו",
            "phone": "",
            "email": ""
          }
        ],
        "signature": "לאיה",
        "media": "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
        "media_treatment": "צילום מהסטודיו בצד שמאל, גובה 480px, object-fit cover, object-position center top"
      }
    },
    {
      "id": "cta_final",
      "archetype": "hero-full-media",
      "role_in_story": "הזמנה סופית חמה — לא לחץ, אלא 'הדלת פתוחה'",
      "ux_goal": "המבקר שהגיע לסוף הדף מקבל הזמנה ברורה אחת לפעולה",
      "layout_rationale": "hero-full-media מייצר טבעת סגירה עם הגיף מהפתיחה — עיקרון דה קאפו. הגיף חוזר כרקע, טקסט קצר, כפתור אחד. תחושת שלמות ועקביות.",
      "motion_intent": "motion-scale עדין על הכפתור כשנכנס לתצוגה — scale מ-0.95 ל-1 ב-400ms; magnetic על הכפתור בדסקטופ",
      "content": {
        "headline": "להתראות ביוגה",
        "subheadline": "שיעורים לאורך כל השבוע — בחרו יום ושעה שמתאימים לכם",
        "cta_text": "הרשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif",
        "media_treatment": "אותו גיף כמו ה-hero, overlay כהה יותר — #1e1a16 בשקיפות 55% — תחושת ערב, חזרה הביתה",
        "meta_specs": []
      }
    },
    {
      "id": "contact",
      "archetype": "contact-minimal",
      "role_in_story": "פרטים מעשיים — כתובת, שעות, אפשרות לשאול שאלה",
      "ux_goal": "מבקר שמעוניין אבל עדיין לא בטוח יכול לפנות בקלות ולקבל מענה",
      "layout_rationale": "contact-minimal עם פיצול כפול — פרטי המיקומים (חיפה, עין הוד, בית אורן) בצד ימין בפריימים ברורים, ופורם קצר בצד שמאל בתוך glass container חמה. RTL: הפרטים מימין, הפורם משמאל.",
      "motion_intent": "reveal על שתי העמודות בסטגר — הפרטים נכנסים ראשון (100ms), הפורם אחריו (300ms)",
      "content": {
        "eyebrow": "דברו איתנו",
        "headline": "מוזמנים לפנות",
        "address": "דרך הים 14, חיפה | עין הוד | קיבוץ בית אורן",
        "phone": "",
        "email": "",
        "hours": "שיעורים לאורך כל השבוע — לוח זמנים מלא במערכת ההרשמה"
      }
    }
  ]
}

## Quality Check Review Feedback: Quality revised: GENERIC EFFECT: Backdrop blur/glass effects detected. Use only where it supports the design thesis., REPETITIVE CARD SYSTEM: Found 61 card-like/bordered elements across 8 sections. Reduce repeated card grids and vary composition.
## Revisions Loop Count: 1
