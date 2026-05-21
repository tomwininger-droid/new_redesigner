import json
from nodes import designer_node

blueprint = {
  "page_meta": {
    "lang": "he",
    "dir": "rtl",
    "title": "S-Plast | Advanced Plastic Solutions",
    "description": "Leading manufacturer of custom plastic and fiberglass solutions in Israel.",
    "palette_id": "swiss_industrial",
    "font_preset_id": "technical_swiss"
  },
  "sections": [
    {
      "id": "hero",
      "archetype": "hero-cinematic",
      "content": {
        "headline": "S-Plast Advanced Solutions",
        "subheadline": "Precision engineering for modern plastics.",
        "cta_text": "Get a Quote",
        "cta_url": "#contact",
        "meta_specs": ["[UNIT/PM-23]", "[LOC/2026]"]
      }
    },
    {
      "id": "services",
      "archetype": "bento-services",
      "content": {
        "headline": "Our Services",
        "lead_text": "We provide end-to-end solutions.",
        "items": [
          {"title": "CNC Machining", "desc": "High precision CNC machining."},
          {"title": "Fiberglass", "desc": "Durable fiberglass production."},
          {"title": "Custom Tanks", "desc": "Chemical resistant tanks."}
        ],
        "images": []
      }
    }
  ]
}

state = {
    "target_url": "https://www.s-plast.co.il/",
    "creative_brief": json.dumps({"brand": {"name": "S-Plast"}}, ensure_ascii=False),
    "design_blueprint": json.dumps(blueprint, ensure_ascii=False),
    "scraped_content": "",
    "available_skills": ["\n\n--- SKILL: master_design_system.md ---\nContent for master design system goes here. Create a 12-column grid and cinematic hero."],
    "retry_count": 0
}

result = designer_node(state)
print("--- OUTPUT LENGTH ---")
print(len(result['generated_code']))
