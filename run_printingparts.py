from dotenv import load_dotenv
load_dotenv()

import os
from app import graph
from skills_loader import load_github_skills

# Load brief_printingparts3d_com_1959.md as the enriched scraped content and creative brief
brief_path = "/Users/tomwininger/Downloads/brief_printingparts3d_com_1959.md"
with open(brief_path, "r", encoding="utf-8") as f:
    enriched_brief = f.read()

# Available media from printingparts3d.com
scraped_media = """
AVAILABLE MEDIA FROM SITE:
https://static.wixstatic.com/media/c837a6_12191520cc14491e89ef1e75e5bbf40d~mv2.jpg/v1/fill/w_1905,h_1096,al_c,q_90,usm_0.66_1.00_0.01,enc_avif,quality_auto/c837a6_12191520cc14491e89ef1e75e5bbf40d~mv2.jpg
https://static.wixstatic.com/media/c837a6_03b0cbe8f66f4df2a8fe78df42e7bb0e~mv2.jpg/v1/fill/w_480,h_480,al_c,q_80,usm_0.66_1.00_0.01,enc_avif,quality_auto/c837a6_03b0cbe8f66f4df2a8fe78df42e7bb0e~mv2.jpg
https://static.wixstatic.com/media/c837a6_662f3f7215cc49f8a3ee2de6b726487e~mv2.png/v1/fill/w_480,h_480,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/c837a6_662f3f7215cc49f8a3ee2de6b726487e~mv2.png
"""

inputs = {
    "target_url": "https://www.printingparts3d.com/he",
    "available_skills": load_github_skills(),
    "messages": [],
    "scraped_content": enriched_brief + "\n\n" + scraped_media,
    "creative_brief": enriched_brief,
    "generated_code": "",
    "design_audit": "The current site looks like a 2010 Wix template with poor typography, generic stock photos, weak contrast, bad spacing, and terrible B2B flow. The redesigned site must follow the Dark Industrial Tech design direction with a carbon background, neon orange accents, status green highlights, Space Grotesk/Heebo titles, JetBrains Mono tech specs, and generous, unified spacing.",
    "critic_feedback": None,
    "retry_count": 0
}

print("🚀 Starting agent for Printing Parts 3D redesign with enriched creative brief...")
for output in graph.stream(inputs):
    node_name = list(output.keys())[0]
    print(f"\n✅ Node '{node_name}' finished.")
