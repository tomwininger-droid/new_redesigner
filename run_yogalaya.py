import os
from dotenv import load_dotenv
from app import graph

# Load environment variables
load_dotenv()

def run_redesign(url):
    print(f"🚀 Starting Autonomous Redesign for: {url}")
    
    # Initialize state
    initial_state = {
        "target_url": url,
        "scraped_content": "",
        "creative_brief": "",
        "design_audit": "",
        "generated_code": "",
        "spreadsheet_updated": False,
        "available_skills": [
            "art_director: Enforce premium, award-winning visual standards (Laette System).",
            "bencium_ux_designer: Optimize user journeys, conversion paths, and interactive flows.",
            "copywriter: Preserve authentic Hebrew voice while elevating narrative structure."
        ],
        "generated_images": []
    }
    
    # Run the graph
    for output in graph.stream(initial_state):
        for key, value in output.items():
            print(f"Node '{key}' completed.")

if __name__ == "__main__":
    target_url = "https://www.yogalaya.co.il/"
    run_redesign(target_url)
