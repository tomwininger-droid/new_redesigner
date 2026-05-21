from dotenv import load_dotenv
load_dotenv()

import json
from app import graph
from skills_loader import load_github_skills

# Load prospects.json to get our enriched scraped content for lotemwinery
scraped_content = ""
with open("prospects.json", "r", encoding="utf-8") as f:
    prospects = json.load(f)
    for p in prospects:
        if p["id"] == "lotemwinery.co.il":
            scraped_content = p.get("scraped_content", "")
            break

inputs = {
    "target_url": "https://lotemwinery.co.il",
    "available_skills": load_github_skills(),
    "messages": [],
    "scraped_content": scraped_content,
    "creative_brief": "",
    "generated_code": "",
    "design_audit": "",
    "critic_feedback": None,
    "retry_count": 0
}

print("🚀 Starting agent for Lotem Winery redesign with pre-scraped rich content...")
for output in graph.stream(inputs):
    node_name = list(output.keys())[0]
    print(f"\n✅ Node '{node_name}' finished.")
