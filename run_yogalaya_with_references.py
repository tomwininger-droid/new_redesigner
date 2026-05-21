from dotenv import load_dotenv

load_dotenv()

from app import graph
from skills_loader import load_github_skills


REFERENCE_URLS = [
    "https://waabi.ai/",
    "https://oci.madebybuzzworthy.com/",
    "https://www.pieterkoopt.nl/",
    "https://amreaestheticswellness.com/",
]


def main():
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
        "current_style_guide": "",
        "email_draft": "",
        "video_path": "",
        "redesign_file": "",
        "cms": "",
        "screenshot_url": "",
        "tweak_mode": "full",
        "tweak_instruction": "",
        "design_blueprint": "",
        "generated_images": [],
        "reference_urls": REFERENCE_URLS,
        "designer_brain": "",
        "designer_brain_file": "",
    }

    print("Starting Yogalaya redesign with references:")
    for ref in REFERENCE_URLS:
        print(f"- {ref}")

    for output in graph.stream(inputs):
        for node_name, payload in output.items():
            print(f"NODE_DONE {node_name}")
            if isinstance(payload, dict):
                if payload.get("designer_brain_file"):
                    print(f"DESIGNER_BRAIN_FILE {payload['designer_brain_file']}")
                if payload.get("redesign_file"):
                    print(f"REDESIGN_FILE {payload['redesign_file']}")


if __name__ == "__main__":
    main()
