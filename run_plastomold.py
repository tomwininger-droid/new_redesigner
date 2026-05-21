from dotenv import load_dotenv
load_dotenv()

from app import graph
from skills_loader import load_github_skills

inputs = {
    "target_url": "https://www.plastomold.com",
    "available_skills": load_github_skills(),
    "messages": [],
    "scraped_content": "",
    "creative_brief": "",
    "generated_code": "",
    "design_audit": "",
    "critic_feedback": None,
    "retry_count": 0
}

print("🚀 Starting agent for Plastomold redesign...")
for output in graph.stream(inputs):
    node_name = list(output.keys())[0]
    print(f"\n✅ Node '{node_name}' finished.")
