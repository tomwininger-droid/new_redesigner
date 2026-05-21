from dotenv import load_dotenv
load_dotenv()

import os
from app import graph
from skills_loader import load_github_skills

inputs = {
    "target_url": "https://nirzer.co.il/",
    "available_skills": load_github_skills(),
    "messages": [],
    "scraped_content": "",
    "creative_brief": "",
    "generated_code": "",
    "design_audit": "",
    "critic_feedback": None,
    "retry_count": 0
}

print("🚀 Starting agent for Nir Zer high-end coaching redesign...")
for output in graph.stream(inputs):
    node_name = list(output.keys())[0]
    print(f"\n✅ Node '{node_name}' finished.")
