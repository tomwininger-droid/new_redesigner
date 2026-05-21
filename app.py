from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import (
    designer_node, scraper_node, writer_node, 
    analyzer_node, spreadsheet_node, critic_node,
    copywriter_node, recording_node, designer_brain_node
)
from skills_loader import load_github_skills


# בניית הגרף
workflow = StateGraph(AgentState)

workflow.add_node("scraper", scraper_node)
workflow.add_node("analyzer", analyzer_node)
workflow.add_node("designer_brain", designer_brain_node)
workflow.add_node("copywriter", copywriter_node)
workflow.add_node("designer", designer_node)
workflow.add_node("critic", critic_node)
workflow.add_node("writer", writer_node)
workflow.add_node("recording", recording_node)
workflow.add_node("spreadsheet", spreadsheet_node)

workflow.set_entry_point("scraper")
workflow.add_edge("scraper", "analyzer")
workflow.add_edge("analyzer", "designer_brain")
workflow.add_edge("designer_brain", "copywriter")
workflow.add_edge("copywriter", "designer")
workflow.add_edge("designer", "critic")

# פונקציה לבדיקה האם להמשיך לכתוב או לנסות שוב
def check_critic_result(state: AgentState):
    # We proceed directly to writer so the critic's repaired code (in generated_code) is preserved,
    # rather than overwriting it by regenerating from scratch in the designer node.
    return "writer"

workflow.add_conditional_edges(
    "critic",
    check_critic_result,
    {
        "designer": "designer",
        "writer": "writer"
    }
)

workflow.add_edge("writer", "recording")
workflow.add_edge("recording", "spreadsheet")
workflow.add_edge("spreadsheet", END)

graph = workflow.compile()

# הרצה
if __name__ == "__main__":
    inputs = {
        "target_url": "https://yogalaya.co.il/",
        "available_skills": load_github_skills(),
        "messages": [],
        "scraped_content": "",
        "creative_brief": "",
        "generated_code": "",
        "design_audit": "",
        "critic_feedback": None,
        "retry_count": 0,
        "reference_urls": [],
        "designer_brain": "",
        "designer_brain_file": ""
    }

    print("🚀 Starting agent with DESIGN CRITIC loop...")
    for output in graph.stream(inputs):
        node_name = list(output.keys())[0]
        print(f"\n✅ Node '{node_name}' finished.")
