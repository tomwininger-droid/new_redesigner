# Redesign Quality System

Use this workflow when redesigning a website.

## Objective

Turn a low-end or generic website into a polished, brand-specific commercial page with strong visual direction, reliable mobile behavior, and fewer small UI mistakes.

## Process

1. Analyze the existing site.
   - Extract real brand facts, services, proof, contact details, images, language, and direction.
   - Identify what makes the current site feel low-end.
   - Preserve useful brand signals instead of replacing everything with a generic template.

2. Choose a design thesis.
   - Define one visual metaphor or design direction.
   - Choose typography, color, image treatment, layout rhythm, and motion style that support that thesis.
   - Write explicit avoid rules for the brand.

3. Extract reference taste when front-end inspiration URLs are provided.
   - Scrape each reference URL for visible content, media, color values, font signals, class names, and HTML surface patterns.
   - Re-engineer a full design spec: composition, layout grammar, typography, palette logic, media treatment, motion, interaction, components, responsive behavior, and anti-copy rules.
   - Save the result under `designer_brain_specs/` and include it in the audit.
   - Treat references as taste intelligence only. Recompose their principles for the target brand URL; do not clone their layout, palette, copy, or identity.

4. Generate the page in sections.
   - Build the first viewport first.
   - Use real content and real images.
   - Give each section a distinct role and composition.
   - Keep CTAs disciplined.

5. Run a taste and UI quality review.
   - Check hierarchy, color, spacing, image crops, mobile stacking, RTL, accessibility, and conversion clarity.
   - Repair low-end details before saving.

6. Learn from feedback.
   - When the user points out a design issue, convert it into a reusable rule in `skills/design_quality_standard.md`.
   - Keep rules concrete: describe the visible mistake and the preferred behavior.

## Expected Outputs

- A complete HTML redesign.
- A matching audit file that records the brand analysis, designer-brain reference spec, blueprint, critic feedback, and revision count.
- A saved `designer_brain_specs/*.json` artifact whenever reference URLs are supplied.
- Updated quality rules when recurring mistakes are discovered.
