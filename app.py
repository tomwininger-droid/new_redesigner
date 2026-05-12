from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import designer_node, scraper_node, writer_node, analyzer_node, spreadsheet_node, mockup_node, image_generator_node
from skills_loader import load_github_skills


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

graph = workflow.compile()

if __name__ == "__main__":
    # הרצה לדוגמה
    inputs = {
        "target_url": "https://yogalaya.co.il/",
        "available_skills": load_github_skills(),
        "messages": [],
        "scraped_content": "",
        "creative_brief": "",
        "generated_code": "",
        "generated_images": [],
    }


    print("🚀 Starting agent...")
    for output in graph.stream(inputs):
        node_name = list(output.keys())[0]
        print(f"\n✅ Node '{node_name}' finished.")
        if node_name == "writer":
            # Extract domain for filename consistency
            from urllib.parse import urlparse
            parsed = urlparse(inputs["target_url"])
            domain_name = parsed.netloc.replace("www.", "").split(".")[0]
            print(f"🎨 Redesign saved to {domain_name}.html!")
        elif node_name == "designer":
            code = output["designer"].get("generated_code", "")
            print(f"   Generated {len(code)} characters of HTML.")
        elif node_name == "mockup":
            print("🖼️  Visual mockup created (check artifacts).")

    print("\n✅ Done! Check the generated HTML file in your folder.")
