from dotenv import load_dotenv
load_dotenv()

import os
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import designer_node, scraper_node, writer_node, analyzer_node, spreadsheet_node, mockup_node, image_generator_node
from skills_loader import load_github_skills

def main():
    # בניית הגרף
    workflow = StateGraph(AgentState)
    workflow.add_node("scraper", scraper_node)
    workflow.add_node("analyzer", analyzer_node)
    workflow.add_node("spreadsheet", spreadsheet_node)
    workflow.add_node("mockup", mockup_node)
    workflow.add_node("image_generator", image_generator_node)
    workflow.add_node("designer", designer_node)
    workflow.add_node("writer", writer_node)

    workflow.set_entry_point("scraper")
    workflow.add_edge("scraper", "analyzer")
    workflow.add_edge("analyzer", "spreadsheet")
    workflow.add_edge("spreadsheet", "mockup")
    workflow.add_edge("mockup", "image_generator")
    workflow.add_edge("image_generator", "designer")
    workflow.add_edge("designer", "writer")
    workflow.add_edge("writer", END)

    app = workflow.compile()

    # הגדרת הקלט עבור האתר החדש
    inputs = {
        "target_url": "https://www.yogadi.co.il/",
        "available_skills": load_github_skills(),
        "messages": [],
        "scraped_content": "",
        "creative_brief": "",
        "generated_code": "",
        "generated_images": [],
    }

    print("🚀 Starting redesign for Yogadi...")
    for output in app.stream(inputs):
        node_name = list(output.keys())[0]
        print(f"\n✅ Node '{node_name}' finished.")
        if node_name == "writer":
            print(f"🎨 Redesign for Yogadi complete!")

if __name__ == "__main__":
    main()
