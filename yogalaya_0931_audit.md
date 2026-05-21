# Design Audit & Blueprint: https://yogalaya.co.il/

## Brand Analysis
{
  "brand": {
    "name": "יוגה לאיה",
    "industry": "yoga studio",
    "personality": "contemplative, grounded, authentic, unhurried",
    "language": "he",
    "direction": "rtl",
    "target_audience": "Adults in Haifa seeking mind-body balance, stressed professionals, yoga beginners through advanced practitioners, parents seeking children's classes"
  },
  "current_design": {
    "colors": [
      "#ffffff",
      "#4a7c59",
      "#f5f5f5",
      "#333333",
      "#8ab89a"
    ],
    "color_mood": "mixed",
    "typography_quality": "poor",
    "layout_quality": "poor",
    "overall_impression": "A WordPress dump with no visual hierarchy — the spiritual depth of the content is completely betrayed by a generic blog template with no designed intention.",
    "biggest_problems": [
      "Zero visual hierarchy: the entire page reads as one long undifferentiated text block with no section rhythm, no breathing room, and no clear scan path",
      "RTL layout treated as an afterthought — text alignment and spacing feel like a translated LTR template, not a native Hebrew-first design",
      "The hero GIF (the strongest media asset on the page) is buried mid-content instead of leading the experience — the first impression is a text paragraph, not an atmosphere",
      "Typography is plain browser-default-adjacent: no display scale, no contrast between headline and body, no use of a Hebrew-capable characterful font",
      "Images are inserted inline like a WordPress photo dump — the two studio photos at 1024×577 could anchor a beautiful proof section but instead float loosely in flowing text",
      "No visual identity system: the logo images exist but the page has no consistent color accent, no token-driven palette, and no design signature that says 'this studio is premium'",
      "CTA is a single unstyled hyperlink with no button treatment, no visual weight, and no repeat at decision points",
      "The philosophical content (Patanjali quote, Sanskrit terminology, lineage story) is rich and differentiating but completely wasted in a wall of prose with no typographic emphasis"
    ]
  },
  "redesign_strategy": {
    "design_direction": "A (Editorial Luxury)",
    "why_this_direction": "The studio's lineage story, philosophical grounding, and Vipassana-meets-Vijnana teaching approach demand the unhurried authority of editorial luxury — warm paper, italic serif display type, and decisive restraint that mirrors the internal stillness yoga itself cultivates.",
    "elevated_palette": {
      "background": "#f7f3ee",
      "surface": "#ede8e1",
      "text_primary": "#1c1a17",
      "text_secondary": "#5a5046",
      "accent": "#7a6e5f",
      "accent_hover": "#4a3f30"
    },
    "font_pair": {
      "display": "Noto Serif Hebrew",
      "body": "Heebo",
      "google_fonts_url": "https://fonts.googleapis.com/css2?family=Noto+Serif+Hebrew:wght@300;400;700&family=Heebo:wght@300;400;500&display=swap"
    },
    "hero_strategy": "Full-viewport hero with the studio GIF (DSC_0229-MOTION-1.gif) as a living background at reduced opacity over warm-paper overlay, creating an atmospheric window into practice. The Patanjali quote anchors the hero as display text in italic Noto Serif Hebrew at large scale — not a marketing headline but a philosophical declaration. A single sharp CTA button in deep graphite sits below. The studio name appears as a wordmark, not a shout.",
    "emotional_arc": "Stillness invitation (hero quote + atmosphere) → What is yoga, really (philosophical grounding) → What we teach and why it's different (lineage + Laya's story) → Who can come (all levels, children, therapeutic) → Where we are (studio warmth + locations) → Come practice (contact CTA)"
  },
  "content_sections": [
    {
      "id": "hero",
      "type": "hero",
      "headline": "יוגה היא הגבלת תנודות התודעה",
      "subheadline": "אימון זה מכה שורש כשמבוצע כראוי, בהתמדה ולאורך זמן — יוגה סוטרות של פטאנג'לי",
      "cta_text": "הירשמו לשיעור היכרות",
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
        "pranayama — תרגילי נשימה",
        "מדיטציה",
        "לימוד עצמי — לימוד פילוסופיה וחקירה פנימית"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png"
      ]
    },
    {
      "id": "lineage",
      "type": "about",
      "headline": "אז איזו יוגה אנחנו עושים?",
      "content": "התחלתי לתרגל בגיל 15 ומאז זכיתי ללמוד ולהתאמן תחת מורים מדהימים ושונים מאוד. מכולם למדתי והם עיצבו את התפיסה שלי את היוגה והאימון. במשך שנים רבות למדתי עם אורית סן גופטה — המייסדת של ויג'נאנה יוגה, והוכשרתי כמורה לויג'נאנה יוגה. לאחר מכן הובילו אותי החיים ללמוד שנים ארוכות עם דודי מלכא, שמלמד שאדו יוגה, ויחד עם תרגול של שנים במדיטצית ויפאסנה — אני חושבת שהאימון וההוראה שלי הן בהשראת המורים וה'זרמים' האלה.",
      "items": [
        "ויג'נאנה יוגה — בהשראת אורית סן גופטה",
        "שאדו יוגה — בהשראת דודי מלכא",
        "מדיטציית ויפאסנה — תרגול שנים"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/logo_vijnana-1.png"
      ]
    },
    {
      "id": "services",
      "type": "services",
      "headline": "מחפשים קורס יוגה בחיפה?",
      "content": "במרכז יוגה לאיה שבחיפה מתקיימים מגוון שיעורי יוגה בסגנון ויג'נאנה יוגה, שאדו יוגה, ויניאסה יוגה לכל הרמות החל ממתחילים לגמרי ועד קורסי העמקה למתרגלי יוגה ותיקים ומורים ליוגה. ישנם שיעורים יותר עדינים ושיעורים יותר דינאמיים. כל אחד יוכל למצוא את השיעור, השעה והמורה המתאימים לו להתאמן ביוגה.",
      "items": [
        "ויג'נאנה יוגה — לכל הרמות",
        "שאדו יוגה",
        "ויניאסה יוגה",
        "יוגה לילדים",
        "יוגה לתינוקות ואמהות",
        "יוגה טיפולית",
        "שיעורים פרטניים",
        "קורסי העמקה למורים"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    },
    {
      "id": "studio",
      "type": "about",
      "headline": "הסטודיו שלנו",
      "content": "סטודיו הבית שלנו בחיפה נעים מאוד, עם רצפת עץ אמיתית ושפע של חניה חינמית בצמוד לסטודיו. הן ברחוב והן בחניון של בריכת מכבי הצמוד. ממוקם ברח' דרך הים 14 שבחיפה. כמו כן מתקיימים שיעורי ויג'נאנה יוגה, ויניאסה יוגה ושדו יוגה בכפר האומנים עין הוד ובקיבוץ בית אורן שבחוף הכרמל.",
      "items": [
        "דרך הים 14, חיפה",
        "כפר האומנים עין הוד",
        "קיבוץ בית אורן, חוף הכרמל",
        "חניה חינמית בצמוד",
        "רצפת עץ אמיתית"
      ],
      "media": [
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
        "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
      ]
    },
    {
      "id": "cta",
      "type": "cta",
      "headline": "להתראות ביוגה",
      "content": "אנחנו מזמינים אתכם לטייל באתר, להתרשם ממערכת השעות, וליצור קשר לקביעת שיעור ניסיון.",
      "cta_text": "הירשמו לשיעור היכרות",
      "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
      "media": []
    }
  ]
}

## Designer Brain Reference Spec
- Reference URLs: ["https://waabi.ai/", "https://oci.madebybuzzworthy.com/", "https://www.pieterkoopt.nl/", "https://amreaestheticswellness.com/"]
- Saved spec file: designer_brain_specs/yogalaya.co.il_20260521_092114.json

{
  "references": [
    {
      "url": "https://waabi.ai/",
      "positioning": "Primary reference for scroll-driven atmospheric storytelling, typographic boldness at display scale, and the rhythm of full-viewport media sections alternating with dense editorial copy blocks",
      "composition": [
        "Full-viewport hero with layered parallax image stack — extract the principle of stacking multiple images that reveal progressively as user scrolls, not a single static hero",
        "Content sections alternate between edge-to-edge media moments and constrained-width editorial text columns — creates breathing rhythm between immersion and reading",
        "Sticky left-rail text with scrolling right-rail media panel — a split composition technique for long-form narrative sections",
        "Section transitions use generous negative space (150vh scroll distance for a single panel) — unhurried pacing baked into layout math, not just padding",
        "Grid system anchored to a calc-based fluid column: `width: calc(100vw - padding)` with a max cap — prevents over-stretching on ultra-wide without rigid breakpoints",
        "Rounded pill/circle motifs appear as floating decorative elements between sections — creates visual punctuation without breaking flow",
        "Hierarchy of container widths: full-bleed (media) → 85% (wide editorial) → 60% (tight reading column) — three distinct densities used deliberately"
      ],
      "typography": [
        "Display headline rendered at fluid `min(14vw, 15rem)` — scales with viewport, never too small on mobile or too large on desktop",
        "Line height at 85% for display type — tighter than normal, creates compressed monumental quality",
        "Tracking at -0.288rem on display, negative tracking tightens at scale to avoid loose letterforms",
        "Two-font system: display serif (Zagma) at emotional/headline register vs. rounded grotesque (NeueHaas) for UI and body — contrast is about warmth vs. utility, not size alone",
        "Body text set at 1.6rem / 140% line-height — slightly large for comfortable reading density",
        "Section intros use an intermediate 'type-z-24 md:type-z-40' scale — bridges display and body without jumping",
        "Italic weight used for sub-labels and section classifiers, not for decoration — carries semantic weight"
      ],
      "color": [
        "Near-black background (#191818) with cream (#e8e6e3) and light parchment (#f9f6f8) surfaces — dark canvas with warm light accents, not pure black/white",
        "Single hot accent (#ff2c6b pink) used exclusively for micro-interactions: underline reveal on hover, active state dot — never used in text or backgrounds",
        "Image overlays use black/20 to black/50 opacity gradients — media never competes with text legibility",
        "Text on dark: white at full opacity for primary, black/50 for secondary labels — opacity-based hierarchy rather than color-based",
        "Color temperature is warm-dark: browns and creams rather than cold grays — aligns with automotive leather / premium material references"
      ],
      "media": [
        "Multiple images stacked absolutely, revealed via scroll parallax — motion gives life to still photography",
        "Images treated as atmospheric windows: large, cropped to composition not subject — sky, road, hands, not faces-front",
        "Video used for technology demonstration sections only, autoplay/muted/loop — functional media, not decorative loops",
        "All images use object-cover fill within rounded-corner containers — consistent containment regardless of source aspect ratio",
        "Image color grading skews slightly desaturated warm — editorial cohesion across different photo sources",
        "Partner logos rendered as SVG at low opacity on dark backgrounds — credibility signals, not visual clutter"
      ],
      "motion_interaction": [
        "Scroll-driven parallax: images translate vertically at different rates (will-change-transform on absolute positioned layers) — depth without JavaScript-heavy libraries",
        "Hero text appears character-by-character or word-by-word on load — the `no-js:opacity-100` class reveals the fallback approach",
        "View transitions API used for page navigation: `view-transition-name: root` with custom in/out animations — page feels like a single continuous document",
        "Hover on CTA: background color swap with 500ms transition, not instant — deliberate, unhurried interaction feedback",
        "Menu open/close: clip-path or height animation, links animate in staggered — theatrical reveal on navigation",
        "Easing functions: `cubic-bezier(.19,1,.22,1)` (ease-snappy) for UI snaps, `cubic-bezier(.25,.1,.25,1)` (ease-in-out-base) for page transitions — two distinct motion personalities"
      ],
      "components": [
        "Fixed pill-shaped header that floats above content — not full-width bar, creates negative space around it",
        "CTA button: circular pill with flat background fill, no border, no shadow — flat and confident",
        "Feature triptych: three attributes (Safe/Scalable/Practical) with rotating text reveal, single image behind — tab-like but scroll-triggered",
        "Insight cards: image top, category tag, date, headline — editorial card format with no shadow, no border, just spacing",
        "Partner logo marquee: no animation, simple horizontal list on dark band — anti-pattern of carousel marquees avoided",
        "Careers section: full-bleed image mosaic (4 images in 2x2) beneath a single large headline — photo proof before copy",
        "Quote/testimonial: large italic display text, source name + role below, partner logo alongside — not a boxed card"
      ],
      "responsive_notes": [
        "Mobile: single column, full-bleed images, display type drops to ~7.2rem from 15rem max",
        "Tablet: intermediate grid columns introduced, some absolute-positioned decorative elements hidden (md:opacity-0)",
        "Desktop: multi-column layouts unlock, sticky scroll panels activate, decorative circle elements appear",
        "The calc-based fluid width system means most sections resize gracefully without explicit breakpoint jumps",
        "Navigation collapses to hamburger menu with full-screen overlay on mobile — same links, different reveal"
      ],
      "do_not_copy": [
        "Dark (#191818) background — target brand uses warm paper (#f7f3ee), not dark canvas",
        "Pink accent (#ff2c6b) — is a tech/startup signal, incompatible with yoga studio warmth",
        "The autonomous vehicle / physical AI content references — extract layout only, not industry metaphors",
        "The floating circular pill header shape — too tech-product, not editorial luxury",
        "Sans-serif body typeface (NeueHaas) as primary — target uses Hebrew serif display as primary register",
        "High-saturation neon accents or any high-energy color moments",
        "Character-by-character text animation on load — too performative for contemplative brand"
      ]
    },
    {
      "url": "https://oci.madebybuzzworthy.com/",
      "positioning": "Secondary reference for grid-system rigor, typographic restraint with uppercase micro-labeling, staircase section transitions, and the discipline of using structural lines (1px rules) as the primary decorative language",
      "composition": [
        "12-column grid with explicit gap discipline: `gap-x-15` (desktop), `gap-x-3.5` (mobile) — consistent gutter rhythm across all sections",
        "Hero places headline at bottom-left of viewport (place-content-end) rather than center — asymmetric, directional, reads left-to-right as invitation not announcement",
        "Staircase transition between sections: stepped rectangular shapes in alternating colors descend at section boundaries — creates architectural section separation without hard lines",
        "Header as transparent floating grid element, not a solid bar — the nav columns are each independently bordered with 1px lines",
        "Vertical 1px rules (bg-white/bg-blue lines at col boundaries) used as structural decoration — zero-weight lines that imply columns without filling them",
        "Content sections use `min-h-100vh` as minimum, not fixed height — content determines section height, viewport height is a floor not a ceiling",
        "Two-panel hero: large title occupies ~60% width, tagline occupies ~40% in smaller type below and right — editorial split without explicit dividing element"
      ],
      "typography": [
        "Two-font discipline: PP Neue Montreal (humanist sans) for display and body, GT America Mono for micro-labels and UI metadata — personality contrast between warmth and precision",
        "Uppercase mono font (fs-10, fs-12) for section labels, categories, and navigation callouts — creates an information tier below body text",
        "Display headlines at 'fs-120' on mobile (120px), scaling via responsive utilities — unapologetically large, no apology for scale",
        "Tight line-height (lh-1.2) at display scale, letter-spacing 0 at headline (not negative) — structural but not compressed",
        "Body text minimal: short paragraphs, no more than 3-4 lines before visual interruption — density is low, breathing room is high",
        "Section headers announced by uppercase mono label above, then large display headline below — two-step section entry"
      ],
      "color": [
        "Deep navy (#0d1355 'blue') as primary brand color on white (#mercury/E8E6E0) backgrounds — strong contrast, professional authority",
        "Mercury (#E8E6E0 / warm off-white) as surface color — not pure white, has parchment quality similar to target brand's warm paper direction",
        "White text on deep navy sections — inverted blocks used for section emphasis, not the whole page",
        "Color used architecturally: entire sections flip between mercury/white and navy — macro color rhythm, not micro-accent logic",
        "No photographic color palette manipulation — images are documentary/editorial, not stylized",
        "1px rules in the section's text color — structural lines carry the accent color without filling surfaces"
      ],
      "media": [
        "Hero background image dithered/pixelated for atmosphere, not sharp clarity — medium is impressionistic, not documentary",
        "Images cropped to portrait 3:2 ratio in service grids — consistent framing across varied subject matter",
        "Photography is architectural/environmental: buildings, details, people in context — no studio shots or stock poses",
        "Images appear inside grid cells, not full-bleed behind text — contained rather than atmospheric in body sections",
        "Dither canvas effect on hero: JavaScript converts image to dithered pixel grid — creates texture that feels designed, not filtered"
      ],
      "motion_interaction": [
        "Staircase section reveal: stepped shapes animate from bottom on scroll entry — `js-stairs` elements track scroll position",
        "Navigation links animate in from overflow:hidden containers — clip reveal on menu open",
        "Vertical lines grow from 0 to full height on load — `js-home-intro-line` elements expand with CSS transition",
        "Hover on nav links: bullet dot scales from 0 with cubic-bezier — micro-feedback on hover",
        "Smooth scroll with lenis-prevent on specific containers — prevents scroll-jacking except where intentional",
        "Menu secondary links stagger-animate — not all at once, sequential entry with delay"
      ],
      "components": [
        "Navigation: transparent fixed header with columns defined by 1px vertical borders, not background fills — structural grid nav",
        "Menu CTA: square icon button (pen icon) in brand color at nav edge — not text CTA, icon only with aria-label",
        "Full-screen menu overlay: large display links stacked vertically, secondary links and contact in smaller type below a horizontal rule",
        "Newsletter in footer of menu overlay — form is borderless except bottom edge, no background — structural form",
        "Section intro pattern: small uppercase label → large display headline → short paragraph → link with arrow — 4-element section opening",
        "Services/project grid: portrait cards with image, category tag in mono, headline — no hover cards, static information density",
        "Staircase divider component: multiple rectangles at column widths, stepped heights — reusable between-section element"
      ],
      "responsive_notes": [
        "Mobile: 2-column grid reduces to single column, nav becomes hamburger with same full-screen overlay",
        "Desktop (lg): 12-column grid activates, nav shows all links inline with column separators",
        "Hero title: single span on mobile, split into grid-area title1/title2 on desktop for positioned layout",
        "Staircase widths calculated as fractions of 100% + gutter offset — responsive by formula not breakpoint",
        "Menu overlay: full-screen on all sizes, but layout shifts from stacked to flex-row at lg"
      ],
      "do_not_copy": [
        "Deep navy (#0d1355) brand color — wrong temperature for yoga, too corporate/authoritative",
        "GT America Mono for labels — works for building codes, feels technical for yoga studio",
        "Dither image effect on hero — pixelation aesthetic is digital/brutalist, wrong for contemplative brand",
        "The staircase section dividers — architectural metaphor doesn't translate to yoga context",
        "Transparent grid-column navigation structure — too complex and corporate for single-page yoga studio",
        "Square icon-only CTA button — needs text CTA for Hebrew-language clarity",
        "The overall civic/governmental visual authority — extract structural discipline, not the institutional tone"
      ]
    }
  ],
  "synthesized_taste_model": {
    "design_thesis": "An unhurried editorial page that uses scroll-driven atmospheric immersion (from Waabi) and structural grid discipline with section rhythm (from OCI) to transform a philosophy-rich yoga practice into a warm-paper contemplative experience where every visual decision mirrors the stillness the practice itself cultivates.",
    "layout_grammar": [
      "Full-viewport hero: the GIF plays as a living background behind a warm-paper overlay at 60-70% opacity — the practice is the first thing felt, not described",
      "Three container widths: full-bleed (media sections) → max-w-[85vw] centered (editorial narrative) → max-w-[65ch] (reading column) — use all three, never just one",
      "RTL-first grid: all flexbox and grid directions default to RTL; never use LTR-flipped layout as base",
      "Section rhythm follows emotional arc: full-bleed atmospheric moment → constrained text editorial → media proof → text → full-bleed CTA — alternating immersion and reading",
      "Generous vertical spacing: minimum 120px between sections, 200px on desktop — the space is part of the content, not wasted margin",
      "Use 1px horizontal rules (in accent color) as section openers, not section closers — the line introduces, doesn't summarize",
      "Philosophy/quote sections: text only, no image, centered column, italic display serif — the words are the medium",
      "Services presented as a clean vertical list with subtle left-border accent, not a card grid — list hierarchy over visual clutter",
      "Studio location section: paired images in a horizontal diptych with a short text column — proof before description",
      "Sticky header: minimal wordmark only, transparent until scroll triggers subtle paper-tone background — never blocks content"
    ],
    "type_system": [
      "Display: Noto Serif Hebrew, italic, weight 300-400, at fluid clamp(3.5rem, 8vw, 9rem) — philosophical declarations, not marketing headlines",
      "Section headline: Noto Serif Hebrew, regular/400, clamp(2rem, 4vw, 4.5rem) — smaller than display, still carries authority",
      "Body: Heebo, weight 300-400, 1.125rem / 1.875rem line-height (1.667 ratio) — open, unhurried, Hebrew-optimized spacing",
      "Micro-labels: Heebo, weight 500, 0.75rem, letter-spacing 0.15em, uppercase — section classifiers and category tags only",
      "Hebrew italic serif for the Patanjali quote at hero scale — the language is the design asset, not decoration",
      "Hierarchy enforced by weight AND size AND style: display=italic+large, headline=regular+medium, body=light+small, label=medium+tiny+uppercase",
      "No browser-default heading sizes — all headings reset and explicitly sized via design tokens",
      "Line-height tightens at display scale (1.1-1.2) and relaxes at body scale (1.6-1.7) — standard editorial typography rule",
      "Sanskrit/English terms (Asana, Pranayama, Vipassana) styled in italic Noto Serif Hebrew inline — semantic typographic differentiation",
      "CTA button text: Heebo 500, 1rem, not uppercase, not small — approachable, not commanding"
    ],
    "palette_logic": [
      "Background (#f7f3ee warm paper) is the dominant surface — 80%+ of page area uses this tone",
      "Surface (#ede8e1) used for inset sections, cards, or panels that need gentle separation from background",
      "Text primary (#1c1a17) never pure black — warmth must survive into text color",
      "Text secondary (#5a5046) for body text, captions, and secondary labels — warm mid-tone, high enough contrast on paper",
      "Accent (#7a6e5f) used for: 1px rules, CTA button background, active states, icon fills — one color doing all accent work",
      "Accent hover (#4a3f30) on interactive elements only — darkens on hover, no color shift",
      "No white (#ffffff) used anywhere — always warm paper or surface, never clinical white",
      "Media overlays: warm-paper color at 40-60% opacity over the GIF/images — not black overlay, the warmth must blend",
      "Section inversions: one section (the closing CTA) may use text_primary (#1c1a17) as background with paper text — single inversion for emphasis",
      "Never introduce a second accent color — the entire palette is monochromatic warm neutrals with one accent"
    ],
    "motion_system": [
      "Scroll-driven opacity: sections fade in from opacity 0 as they enter viewport — IntersectionObserver with 0.15 threshold",
      "Translate-up on entry: elements translate from translateY(24px) to translateY(0) on scroll reveal — subtle lift, not dramatic fly-in",
      "Duration: 600ms for section reveals, 300ms for hover states, 800ms for hero elements — unhurried timings",
      "Easing: cubic-bezier(0.25, 0.1, 0.25, 1) for reveals, cubic-bezier(0.4, 0, 0.2, 1) for hover — no bounce, no elastic",
      "The GIF hero plays on load at reduced opacity — no play/pause control needed, it is ambient not interactive",
      "Stagger delay on list items: 80ms between each item reveal — sequential not simultaneous",
      "No parallax on mobile — reserve scroll-linked transforms for desktop only (prefers-reduced-motion respected)",
      "Header background: transitions from transparent to rgba(247,243,238,0.92) on scroll past 80px — smooth not instant",
      "No loading animations or skeleton screens — content loads or it doesn't, no performance theater",
      "prefers-reduced-motion: all transforms disabled, transitions reduced to 1ms — complete accessibility compliance"
    ],
    "interaction_model": [
      "CTA button: background-color transition on hover (accent → accent_hover), no scale, no shadow — restrained confidence",
      "Navigation links: underline grows from 0 width to full on hover using scaleX transform — left-to-right in RTL context means right-to-left grow",
      "Image hover in studio/proof sections: subtle scale(1.02) on the image within overflow:hidden container — reveals depth without drama",
      "Phone/email links: color transition to accent on hover, no underline on default state",
      "Scroll-linked header: watches scroll position, applies backdrop-filter: blur(8px) + warm background on scroll — functional, not decorative",
      "The single CTA button appears 3 times in the page (hero, services section, closing CTA) — repetition is intentional, not redundancy",
      "No hover effects on the GIF hero — the motion is the interaction, no additional layer needed",
      "Focus states: 2px solid accent (#7a6e5f) offset 2px — visible and warm, not default browser blue",
      "Touch targets: minimum 44px height on all interactive elements — mobile-first despite RTL complexity"
    ],
    "section_recomposition": [
      "HERO: Full-viewport section. GIF as absolute positioned background (object-cover), warm-paper overlay div at opacity 0.65, hero text centered in column — quote in italic display serif, attribution in small Heebo, CTA button below. The GIF provides motion, the overlay provides warmth, the text provides meaning.",
      "PHILOSOPHY (מה זו יוגה): Two-column layout on desktop — left column: constrained text with the four pillars (Asana, Pranayama, etc.) as a styled vertical list with accent left-border; right column: the turtle image in a rounded-corner container with paper overlay. Mobile: stacked, image first.",
      "LINEAGE (אז איזו יוגה): Full editorial text section — wide centered column, no image beside text. The three lineage sources (Vijnana/Shado/Vipassana) displayed as large italic serif terms with small body description beneath each. The Vijnana logo appears as a small, low-opacity watermark rather than inline image.",
      "SERVICES (מחפשים קורס יוגה): Two-part section — top: the two studio photos as a horizontal diptych (each 50% width, slight gap, rounded corners); below: the eight service types as two columns of four, each with a small decorative dash prefix. No icons, no cards, just clean list typography.",
      "STUDIO (הסטודיו שלנו): Split section — left 60%: repeated studio image as atmospheric background with paper overlay; right 40%: the three locations listed with micro-label hierarchy, plus the amenities (parking, wood floor) as supporting detail. Map could be added as a simple inline iframe.",
      "CLOSING CTA (להתראות ביוגה): Inverted section — dark background (#1c1a17), warm paper text. Large centered display serif headline, short body paragraph, single prominent CTA button in accent color. Bottom of page, full-width. Footer below with minimal contact info."
    ],
    "quality_bar": [
      "Every section must pass the 'retreat brochure' test — would this look at home in a premium wellness magazine printed on uncoated paper?",
      "Hebrew text must never feel like translated LTR — all text-align, padding, icon positions, list markers must honor RTL flow natively",
      "The Patanjali quote in the hero must be the most visually commanding element on the entire page — if anything competes with it, redesign that thing",
      "No section may contain more than two media assets without explicit compositional justification — less is more, always",
      "CTA button must have sufficient contrast (WCAG AA minimum) against all backgrounds it appears on — test each of the three placements",
      "On mobile, the hierarchy must be immediately legible without horizontal scrolling — RTL mobile layout is a first-class concern",
      "Minimum 8px between any two text elements, minimum 32px between a text block and an image — breathing room is non-negotiable",
      "The GIF hero must not cause layout shift on load — reserve its dimensions with CSS aspect-ratio before the media loads",
      "All hover states must be perceptible within 150ms of cursor contact — delayed hover feedback destroys confidence",
      "Font loading must use font-display: swap with a system Hebrew fallback that doesn't cause FOUT layout shift — Heebo and Noto Serif Hebrew both need defined fallback metrics"
    ],
    "avoid": [
      "Any green (#4a7c59, #8ab89a from current palette) — the redesign palette is warm neutrals, not yoga-stereotype green",
      "Lotus flower, mandala, or generic yoga pose illustrations — the brand is philosophical and earned, not iconographic",
      "Card components with drop shadows or borders for the services list — this is not a SaaS pricing page",
      "WordPress-style inline images floating within paragraphs — all media is in designated layout slots",
      "Full-width text areas without max-width constraints — reading lines should never exceed 75 characters",
      "Multiple font weights/sizes in the same paragraph without semantic hierarchy — typography must mean something",
      "Any blue, purple, or cool-toned accent — the palette is exclusively warm",
      "Stock-photo quality imagery — only the studio's actual photos and the real GIF, no placeholders that look polished but false",
      "Animated gradient backgrounds, glassmorphism, or frosted-glass effects — these are tech/fintech design signals",
      "The pink accent (#ff2c6b) from Waabi — brilliant for AI trucking, catastrophic for contemplative yoga",
      "Cloning Waabi's dark canvas — extract the scroll-depth and typographic scale, not the dark-mode aesthetic",
      "Copying OCI's navy authority — extract the structural grid discipline and section rhythm, not the civic institutional tone",
      "Auto-playing music or ambient sound — the page must be silent, the GIF provides all the motion needed",
      "Countdown timers, urgency copy, or scarcity-based CTAs — antithetical to the unhurried brand personality"
    ]
  }
}

## Design Blueprint
{
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "יוגה לאיה — סטודיו יוגה בחיפה",
    "description": "סטודיו יוגה לאיה בחיפה מציע שיעורי ויג'נאנה יוגה, שאדו יוגה וויניאסה לכל הרמות. דרך הים 14, חיפה.",
    "palette_id": "warm_editorial",
    "font_preset_id": "fontup_wellness",
    "brand_positioning": "סטודיו יוגה בחיפה עם עומק פילוסופי אמיתי — לא פעילות גופנית, אלא דרך חיים שנבנתה לאט לאט תחת מורים מרכזיים בעולם הויג'נאנה ושאדו יוגה.",
    "visual_concept": "דף כנייר עיתון חם בלתי ממוהל — כל שקע ושטח לבן הם חלק מהתוכן, כמו שתנוחת שוואסאנה היא חלק מהתרגול. הטקסט הוא הנוף, הציטוט הוא הגיבור, והסטודיו מרגיש כמו ספר שרצית לקרוא לאט.",
    "conversion_goal": "הרשמה לשיעור היכרות דרך Arbox",
    "first_viewport_strategy": "הגיף של הסטודיו חי ברקע בעוצמה מופחתת מאחורי שכבת נייר חמה — הציטוט של פטאנג'לי בסרפי עברי איטלי גדול נמצא במרכז, מהווה הצהרה פילוסופית לא כותרת שיווקית. שם הסטודיו עדין מעל, כפתור CTA יחיד חד מתחת. הגולש מרגיש את האווירה לפני שקורא מילה.",
    "hero_media_strategy": "DSC_0229-MOTION-1.gif ממוקם כאלמנט רקע מלא מסך עם object-fit:cover. שכבת overlay בצבע נייר חם (#f7f3ee) ב-62% אטימות — לא שחור, לא טשטוש — כך שתנועת הגיף נשמרת כחוויה אמביינטית והטקסט קריא לחלוטין. הגיף לא זז בפרלקס — הוא עצמו התנועה.",
    "composition_strategy": "הדף בנוי משלוש רוחבי מיכל: מלא-מסך (מדיה), max-w-85vw (עריכה נרחבת), max-w-65ch (עמודת קריאה). הקצב מתחלף: חוויה אטמוספרית מלאה → עמודת טקסט עריכה → הוכחה ויזואלית (תמונות) → טקסט → CTA ממיר. לא כרטיסיות. לא גריד. רשימות נקיות, דיפטיך תמונות, מדורים לינאריים.",
    "experience_principles": [
      "כל ריק הוא חלק מהתוכן — whitespace לא בזבוז, הוא נשימה מכוונת",
      "העברית היא נכס עיצובי — הסרפי העברי האיטלי הוא הקול הויזואלי הראשי, לא תוספת",
      "CTA אחד בולט, שאר האלמנטים כפופים לו — לא כל כפתור נראה ראשי"
    ],
    "motion_strategy": "גילוי מבוסס-גלילה שקט — אלמנטים עולים מ-translateY(28px) ל-0 עם opacity fade ב-600ms, כמו שנשימה ארוכה מרגיעה את הגוף, לא כמו אנימציה שיווקית.",
    "avoid": [
      "כרטיסיות ירוקות עם איקונים — הפלטה הנוכחית של ירוק ולבן היא קלישאת יוגה, לא זהות המותג הספציפי הזה",
      "שלוש כרטיסיות זהות בשורה לתיאור השירותים — לרשימה מוגדרת וטיפוגרפית יש יותר סמכות",
      "overlay שחור על הגיף — שכבת הנייר החם היא חלק ממערכת הפלטה, לא מחיקה של המדיה"
    ]
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-full-media",
      "role_in_story": "להעביר את הגולש מיידית לתוך האווירה של הסטודיו — הציטוט של פטאנג'לי מציב את הסטודיו כמקום של עומק, לא פעילות.",
      "ux_goal": "לגרום לגולש להרגיש שהוא הגיע למקום שמבין אותו — ולחץ על כפתור ההרשמה.",
      "layout_rationale": "hero-full-media מאפשר לגיף לחיות כרקע אמביינטי מלא עם overlay חם — הטיפוגרפיה הגדולה תקבל את כל הכבוד בלי שהמדיה תתחרה בה.",
      "motion_intent": "הכותרת נכנסת ב-stagger עדין (שורה ראשונה → שורה שנייה → ייחוס → כפתור) עם opacity+translateY, ב-600ms כל שלב. הגיף ברקע לא מונפש — הוא עצמו החיות.",
      "content": {
        "headline": "יוגה היא הגבלת תנודות התודעה",
        "subheadline": "אימון זה מכה שורש כשמבוצע כראוי, בהתמדה ולאורך זמן — יוגה סוטרות של פטאנג'לי",
        "cta_text": "הירשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE",
        "media": "https://yogalaya.co.il/wp-content/uploads/2025/03/DSC_0229-MOTION-1.gif",
        "media_treatment": "object-fit:cover, object-position:center, overlay warm-paper #f7f3ee at 62% opacity — לא טשטוש, לא שחור, רק חמימות נייר על גבי תנועה.",
        "meta_specs": [
          "יוגה לאיה — חיפה",
          "ויג'נאנה · שאדו · ויניאסה"
        ]
      }
    },
    {
      "id": "philosophy",
      "archetype": "founder-editorial",
      "role_in_story": "להסביר מהי יוגה לפי הפילוסופיה הספציפית של הסטודיו — לא ספורט, אלא מסע פנימי עם כלים ממשיים.",
      "ux_goal": "לבנות הזדהות עם הגולש שמחפש עומק, לא רק כושר.",
      "layout_rationale": "founder-editorial מאפשר split אסימטרי — שורה ראשית של טקסט פילוסופי עשיר מצד ימין, ותמונת הצב העדינה מצד שמאל כאובייקט ויזואלי מינימלי עם padding נדיב.",
      "motion_intent": "הארבעה עמודי התרגול (Asana, Pranayama, מדיטציה, לימוד עצמי) נכנסים ב-stagger של 80ms כל אחד עם גלילה.",
      "content": {
        "eyebrow": "מה זו יוגה",
        "headline": "איחוד — גוף, נשימה ותודעה",
        "body_hint": "הסבר שמיקור המילה יוגה בסנסקריט ומשמעותה איחוד — תרגול שמחבר בין פעילות גופנית לחקירת התודעה, מומלץ לכל מי שחי בעומס יומיומי.",
        "items": [
          {
            "title": "Asana",
            "desc_hint": "תנוחות גוף ותנועה מכוונת"
          },
          {
            "title": "Pranayama",
            "desc_hint": "תרגילי נשימה להרגעה ולמיקוד"
          },
          {
            "title": "מדיטציה",
            "desc_hint": "נוכחות ושקט פנימי מתורגלים"
          },
          {
            "title": "לימוד עצמי",
            "desc_hint": "פילוסופיה וחקירה פנימית מעמיקה"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/turtle-208x300.png"
        ],
        "signature": "לאיה"
      }
    },
    {
      "id": "lineage",
      "archetype": "sticky-timeline",
      "role_in_story": "להוכיח שהסטודיו אינו generic — הוא נבנה על שנים של לימוד אצל מורים ספציפיים עם גישה מאוד מסוימת.",
      "ux_goal": "ליצור אמון עמוק דרך שקיפות על מסלול ההכשרה — לא תעודות, אלא מסע.",
      "layout_rationale": "sticky-timeline מאפשר לשלוש תחנות הלימוד (ויג'נאנה → שאדו → ויפאסנה) להיחשף בהדרגה בגלילה עם טקסט פינוי — תוצאת הלימוד היא לא שקף, אלא חיות.",
      "motion_intent": "כל תחנת לימוד מגיעה עם fade+translateY ב-pin scroll — הכותרת האיטלית הגדולה (שם הזרם) נכנסת ראשונה, הטקסט אחריה.",
      "content": {
        "headline": "השורשים של הדרך",
        "lead_text": "30 שנות תרגול עיצבו גישה שאינה ניתנת לשכפול",
        "items": [
          {
            "title": "ויג'נאנה יוגה",
            "desc_hint": "שנים של לימוד עם אורית סן גופטה, מייסדת הזרם — הכשרת מורה מוסמכת"
          },
          {
            "title": "שאדו יוגה",
            "desc_hint": "שנים ארוכות עם דודי מלכא — עבודה עמוקה עם הצל הפיזי והנפשי"
          },
          {
            "title": "מדיטציית ויפאסנה",
            "desc_hint": "תרגול שנים של ויפאסנה שנשזר לתוך הוראה וחיי יומיום"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/logo_vijnana-1.png"
        ]
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "role_in_story": "להראות שהסטודיו מציע מסלול לכל אחד — מתחיל, מתקדם, ילדים, אמהות, טיפולי.",
      "ux_goal": "לאפשר לגולש לזהות את עצמו באחת הקטגוריות ולהוביל לשיעור ניסיון.",
      "layout_rationale": "bento-services מאפשר גריד אסימטרי — שתי תמונות הסטודיו האמיתיות תופסות מקום גדול, השירותים שמסביבן פחות דומיננטיים — תמונות הוכחה לפני רשימה.",
      "motion_intent": "תמונות הסטודיו נכנסות ב-motion-scale עדין. פריטי הרשימה מתגלים ב-stagger קל בגלילה.",
      "content": {
        "headline": "מחפשים קורס יוגה בחיפה?",
        "lead_text": "שיעורים לכל הרמות — מתחיל מוחלט ועד קורסי העמקה למורים",
        "items": [
          {
            "title": "ויג'נאנה יוגה",
            "desc_hint": "לכל הרמות, גישה מדיטטיבית ומדויקת"
          },
          {
            "title": "שאדו יוגה",
            "desc_hint": "עבודה עמוקה עם מבנה הגוף והנשימה"
          },
          {
            "title": "ויניאסה יוגה",
            "desc_hint": "זרימה דינמית המחברת תנועה ונשימה"
          },
          {
            "title": "יוגה לילדים",
            "desc_hint": "שיעורים מותאמים לגיל בגישה משחקית"
          },
          {
            "title": "יוגה לתינוקות ואמהות",
            "desc_hint": "חיבור וחיזוק בתקופה הרגישה"
          },
          {
            "title": "יוגה טיפולית",
            "desc_hint": "עבודה אישית עם מגבלות ופציעות"
          },
          {
            "title": "שיעורים פרטניים",
            "desc_hint": "תרגול מותאם אישי לצרכים ספציפיים"
          },
          {
            "title": "קורסי העמקה למורים",
            "desc_hint": "לימוד מעמיק למורי יוגה מנוסים"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
        ]
      }
    },
    {
      "id": "studio",
      "archetype": "horizontal-gallery",
      "role_in_story": "להוכיח שהסטודיו הוא מקום אמיתי, נעים ומוכן לקבל — לא רק תיאור טקסטואלי.",
      "ux_goal": "לתת לגולש תחושת ביטחון לפני שהוא מגיע לראשונה.",
      "layout_rationale": "horizontal-gallery מאפשר לשתי תמונות הסטודיו הרחבות להיחשף בגלילה אופקית — מרגיש כמו סיור קטן בסטודיו עצמו.",
      "motion_intent": "גלילה אנכית מפעילה מעבר אופקי בין שתי התמונות — כל תמונה עם כיתוב מינימלי מתחתיה על רקע נייר.",
      "content": {
        "headline": "הסטודיו שלנו",
        "lead_text": "דרך הים 14, חיפה — רצפת עץ אמיתית, חניה חינמית",
        "items": [
          {
            "title": "דרך הים 14, חיפה",
            "desc_hint": "הסטודיו הראשי — עם רצפת עץ וחניה חינמית"
          },
          {
            "title": "כפר האומנים עין הוד",
            "desc_hint": "שיעורים בסביבה אמנותית ייחודית"
          },
          {
            "title": "קיבוץ בית אורן, חוף הכרמל",
            "desc_hint": "שיעורים בלב הכרמל"
          }
        ],
        "images": [
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240913_091121-1024x577.jpg",
          "https://yogalaya.co.il/wp-content/uploads/2025/02/20240526_092954-1024x577.jpg"
        ]
      }
    },
    {
      "id": "about_laya",
      "archetype": "founder-editorial",
      "role_in_story": "לחשוף את לאיה כאדם — לא כ'מנהלת סטודיו' אלא כמתרגלת שהפכה למורה מתוך מסע אמיתי.",
      "ux_goal": "ליצור חיבור אישי שמבדיל את הסטודיו מכל שאר האפשרויות בחיפה.",
      "layout_rationale": "founder-editorial עם split אסימטרי — הטקסט האישי מצד ימין, שטח חזק מצד שמאל עם תמונת הסטודיו כאלמנט ויזואלי מייצג (עד שתמונה אישית תהיה זמינה).",
      "motion_intent": "הטקסט נכנס ב-motion-fade עדין עם delay קל לאחר הכותרת — כמו מכתב שנפתח.",
      "content": {
        "eyebrow": "על המורה",
        "headline": "לאיה — 30 שנה על המחצלת",
        "body_hint": "התחלתי לתרגל בגיל 15. לאורך השנים למדתי עם אורית סן גופטה, דודי מלכא, ותרגול ויפאסנה — כל אחד עיצב חלק אחר של התפיסה שלי.",
        "team_members": [
          {
            "name": "לאיה",
            "role": "מורת יוגה מוסמכת, מייסדת הסטודיו",
            "phone": "",
            "email": ""
          }
        ],
        "signature": "לאיה"
      }
    },
    {
      "id": "quote_interlude",
      "archetype": "hero-statement",
      "role_in_story": "הפסקה פילוסופית שמחזקת את ה-positioning — הסטודיו עוסק בעיסקה פנימית, לא בביצוע.",
      "ux_goal": "להעמיק את הרצון לבוא לפני ה-CTA הסופי.",
      "layout_rationale": "hero-statement בגרסה עדינה — טקסט בלבד, ללא מדיה, על רקע surface (#ede8e1). ציטוט ראשי גדול באיטלי, ייחוס מתחת. אין תמונה, אין כרטיסיות — המילים הן העיצוב.",
      "motion_intent": "הציטוט נכנס ב-motion-split שורה-שורה עם stagger של 120ms — כמו מחשבה שנבנית.",
      "content": {
        "headline": "כשהתרגול שלך מגיע למקום שקט, זה לא סוף — זה ההתחלה",
        "subheadline": "לאיה, יוגה לאיה חיפה",
        "cta_text": "",
        "cta_url": "",
        "media": "",
        "media_treatment": "ללא מדיה — רקע surface בלבד",
        "meta_specs": []
      }
    },
    {
      "id": "contact_section",
      "archetype": "contact-minimal",
      "role_in_story": "הזמנה אחרונה ברורה — איפה אנחנו, מתי, ואיך מגיעים.",
      "ux_goal": "להמיר ביקור לשיעור ניסיון אמיתי.",
      "layout_rationale": "contact-minimal — split ברור עם פרטי יצירת קשר ומיקומים מצד ימין, טופס/לינק הרשמה מצד שמאל. ללא כרטיסיות ירוקות, ללא עיצוב מסוכסך.",
      "motion_intent": "פרטי הקשר נכנסים ב-stagger עדין. כפתור ה-CTA מקבל מאפיין magnetic.",
      "content": {
        "eyebrow": "בואו לתרגל",
        "headline": "להתראות ביוגה",
        "address": "דרך הים 14, חיפה | עין הוד | קיבוץ בית אורן",
        "phone": "",
        "email": "",
        "hours": "ראו מערכת שעות באתר",
        "cta_text": "הירשמו לשיעור היכרות",
        "cta_url": "https://bqjzg6h0.web.arboxapp.com/group?whitelabel=Arbox&lang=he&location=19381&referrer=SITE"
      }
    }
  ]
}

## Quality Check Review Feedback: Quality revised: UI POLISH: Heavy shadows detected. Low-end pages often overuse shadow instead of structure, spacing, and contrast.
## Revisions Loop Count: 1
