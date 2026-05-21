---
name: luxury-federman-standard
description: The elite design system for high-end finance, executive personal branding, and luxury digital presence. Massive typography, cinematic motion, and editorial asymmetric layouts.
---

# The Luxury Federman Standard (Digital Art Direction)

## 1. The Core Philosophy: "Editorial Authority"
The Federman Standard is not a website; it's a digital monograph. It prioritizes **Authority, Legacy, and Sophistication**. It rejects all standard "SaaS" or "Startup" UI patterns (e.g., rounded buttons, centered 3-card grids, generic icons).

## 2. Typographic Supremacy
Typography is the design. Elements like borders and shadows are secondary.
- **Scale**: Headlines must be massive. Use `clamp(5rem, 15vw, 12rem)`.
- **Character**: Pair a heavy, authoritative Sans-Serif (e.g., 'IBM Plex Sans Hebrew', 'Inter' ExtraBold) with a refined, high-contrast Serif for pull-quotes and signatures (e.g., 'Frank Ruhl Libre', 'Playfair Display').
- **Spacing**: Negative letter-spacing on large headlines (`-0.03em`). Generous line-height for body (`1.7`).
- **Layout**: Headlines should often be "staggered" or split across lines with different weights or colors to create rhythm.

## 3. Cinematic Motion (The GSAP Manifesto)
The site must feel like a film sequence.
- **Hero Entry**: A slow, immersive zoom on a high-end background (Ken Burns effect). Text should reveal word-by-word or character-by-character with a slight stagger.
- **Scroll-Driven Soul**: Content should not just "fade in". It should slide, scale, or transform based on ScrollTrigger progress. 
- **Parallax Layers**: Foreground and background must move at different speeds to create deep spatial depth.
- **Hover States**: Interaction must feel "magnetic". Buttons should have a subtle expansion or a complex internal transition (e.g., a background sweep).

## 4. Color & Texture: "Monastic Luxury"
- **Palette**: Deep Charcoal (#121212), Warm Bone (#F9F7F2), and ONE decisive accent (e.g., Antique Gold #D4AF37 or Deep Navy #1B263B).
- **Substrate**: Use a subtle noise/grain overlay (fixed position) to break the digital flatness and give a "printed" feel.
- **Glassmorphism**: Only use for high-end navigation or floating cards. Must be "True Glass" (blur + 1px white border at 0.1 opacity).

## 5. Layout Archetypes (Anti-Pattern Rules)
- **NO Centered Hero**: Centered text on an image is the "AI Slop" fingerprint. Use asymmetric hero layouts (text left, image right, or overlapping).
- **NO 3-Column Card Rows**: Replace with a horizontal scroll gallery, a masonry grid with varying card sizes, or a single large feature section that stacks.
- **Negative Space**: At least 40% of the screen should be "empty" to allow the key messages to breathe.

## 6. Implementation Checklist (Technical)
- **Framework**: Tailwind for layout, GSAP for the "soul".
- **Self-Contained**: Everything in one file (CSS in `<style>`, JS at the bottom).
- **SEO**: Semantic H1-H3 hierarchy, even in complex layouts.
- **Typography Logic**:
  ```css
  .display-title {
    font-size: clamp(4rem, 12vw, 10rem);
    line-height: 0.9;
    letter-spacing: -0.04em;
    font-weight: 800;
  }
  ```
- **Motion Logic**:
  ```javascript
  gsap.from(".reveal-text", {
    y: 100,
    opacity: 0,
    duration: 1.2,
    stagger: 0.2,
    ease: "power4.out"
  });
  ```
