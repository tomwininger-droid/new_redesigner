# Master Design System — Universal UX UI PRO MAX Framework
> The definitive operating procedure for the redesign agent. 
> This framework enforces high-end, cinematic web design while demanding STRICT BRAND ADAPTIVITY. 
> The aesthetic MUST change based on the client's industry, creative brief, and target audience.

---

## 1. Design Philosophy: Brand Adaptivity

The redesign agent produces **award-winning, cinematic websites** that feel like premium digital experiences. 
However, **there is no one-size-fits-all aesthetic**. You must dynamically adapt the visual DNA:

- **Fintech / Consulting / Tech**: Sleek dark modes (Navy/Teal/Black), metallic/gold accents, Glassmorphism (frosted glass cards), glowing neon drop-shadows, strict sans-serif typography, high-tech geometric animations.
- **Wellness / Art / Personal Brands**: Warm materiality (Cream/Burgundy/Olive), paper grain textures, organic SVG shapes, classic serif typography, breathing and flowing animations.
- **E-commerce / Retail**: Extreme minimalism, high-contrast black and white, massive product imagery, bold brutalist typography, ultra-fast snap scrolling.

Every output must have:
- **Visual storytelling** through scroll (Hook → Context → Transformation → Proof → Invitation)
- **Hierarchy through contrast** — massive display type vs. delicate body text
- **Premium Textures** — NEVER leave backgrounds flat. Use radial gradients, mesh gradients, glassmorphism, or grain.

---

## 2. Universal Scrollytelling Narrative

Every redesign must follow a compelling emotional arc, adapting the layout to the content provided:

1. **HOOK (Hero)** — Cinematic full-screen opener. Massive headline. Dynamic background (video iframe, 3D orb, or gradient mesh).
2. **THE PROBLEM / MANIFESTO** — Why does the user care? High contrast, large typography, scrub-reveals.
3. **THE SOLUTION (Story Scroll)** — Pinned scrolling section showing the process or product features.
4. **CREDIBILITY (Stats/Logos)** — Number counters (`data-target`) or client logos in an asymmetric grid.
5. **EVIDENCE (Testimonials/Gallery)** — Real photos or video iframes inside stylized cards (Bento grid or masonry).
6. **OFFERINGS (Services)** — What they do. Use interactive cards with hover states (color inversion or image zoom).
7. **HUMAN (About/Founder)** — Personal connection. Split-screen layout with an image on one side and story on the other.
8. **INVITATION (CTA)** — Final push. High-contrast accent background with a clear, engaging form or button.

---

## 3. Layout Patterns & UI Architecture

### The Bento Grid / Asymmetric Grid
NEVER make all cards the same size. Use asymmetric grids (e.g., 12-column grid with cards spanning 6, 4, and 3 columns, or 2 rows where the top is 1.4fr 1fr and the bottom is 1fr 1.4fr).

### Glassmorphism (Modern/Tech/Finance)
```css
.glass {
    background: rgba(255, 255, 255, 0.05); /* or rgba(0,0,0,0.4) for light mode */
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
```

### Warm Materiality (Wellness/Art)
```css
.grain-overlay::before {
    content: ''; position: fixed; inset: 0;
    background-image: radial-gradient(rgba(0,0,0,0.05) 1px, transparent 1px);
    background-size: 4px 4px; pointer-events: none; mix-blend-mode: multiply;
}
```

---

## 4. Typography System

**Select the typography pairing based on the brand's industry:**

| Mood / Industry | Display (Headlines) | Body (Text) | Vibe |
|---|---|---|---|
| **Fintech / Corporate** | Rubik (700/800) | Assistant (400) | Trust, Speed, Modernity |
| **Tech / SaaS** | Heebo (800) | Heebo (400) | Clean, Digital, Scalable |
| **Wellness / Luxury** | Frank Ruhl Libre (300/400) | Heebo (300) | Elegance, Calm, Heritage |
| **Editorial / Art** | Bellefair (400) | Assistant (300) | Artistic, High-End, Unique |

### Typography Hierarchy
- **Hero title**: clamp(3rem, 8vw, 7rem), tight line-height (0.95), tracking-tight.
- **Section title**: clamp(2.5rem, 5vw, 4.5rem).
- **Lead paragraph**: Text-xl or 2xl, using secondary text color.
- **Eyebrows**: Small (text-xs or text-sm), uppercase, extreme letter-spacing (tracking-widest), accent color.

---

## 5. Motion and Animation System (GSAP)

Use GSAP and ScrollTrigger to make the site feel alive. Match the animation style to the brand:
- **Finance/Tech**: Fast, snappy, directional reveals (slide up/left/right), glowing pulse effects.
- **Wellness/Art**: Slow, breathing, scale/opacity reveals, parallax images.

### Required Animation Patterns:
1. **Hero Reveal**: Staggered char-by-char or line-by-line reveal for the main headline.
2. **Scroll Triggers**: `.reveal` elements start at `opacity: 0, y: 40` and trigger when entering the viewport.
3. **Parallax**: Background images or floating elements moving at different speeds on scroll (`yPercent: -10`).
4. **Number Counters**: Animate stats from 0 to their target value on scroll.
5. **Micro-interactions**: Buttons should scale up on hover (`hover:scale-105`), cards should elevate or glow.

---

## 6. Absolute Bans (NEVER do these)

- **NEVER use the "Neshima Yoga" template layout or colors for a non-wellness client.** Adapt to the brand!
- **NEVER use flat, boring backgrounds.** Always use gradients, meshes, grain, or subtle patterns.
- **NEVER output generic AI placeholder text.** Use the EXACT content provided from the scraper.
- **NEVER make sections sparse.** A Cinematic UI requires density. Combine text, icons, background elements, and images.
- **ALWAYS use `gsap.to()` for reveal animations.** Since elements have `opacity: 0` in CSS, using `gsap.from()` will animate them from 0 to 0 (invisible). You MUST use `gsap.to(elem, {opacity: 1, y: 0})`.
- **NEVER leave the site looking like a generic Tailwind template.** Push the CSS boundaries (clip-paths, custom cursors, sticky positioning).
- **NEVER hallucinate fonts.** You MUST ONLY use the exact typography pairings defined in the Typography System section (Heebo, Assistant, Rubik, Frank Ruhl Libre, Bellefair). Do NOT use 'IBM Plex Sans Hebrew' or any other unlisted fonts.

---

## 7. Quality Checklist

Before completing the design, verify:
- [ ] Is the color palette appropriate for the specific industry? (e.g., No pink/cream for a rugged tech company).
- [ ] Are the fonts properly loaded from Google Fonts and correctly applied?
- [ ] Does the Hero section have a cinematic, high-impact "WOW" factor?
- [ ] Are there at least 8-10 distinct, visually dense sections?
- [ ] Do all sections flow naturally using GSAP ScrollTrigger?
- [ ] Is the visual hierarchy clear (massive headlines, readable body text, high contrast)?
