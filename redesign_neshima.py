import os
from dotenv import load_dotenv
load_dotenv()

from nodes import analyzer_node, image_generator_node, designer_node, writer_node
from skills_loader import load_github_skills

def main():
    # Load the local HTML file
    file_path = "Neshima Yoga.html"
    if not os.path.exists(file_path):
        print(f"File {file_path} not found.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    # Initial state
    state = {
        "target_url": "local:Neshima Yoga.html",
        "scraped_content": html_content,
        "available_skills": load_github_skills(),
        "messages": [],
        "generated_images": [],
    }

    print("🚀 Starting redesign for Neshima Yoga...")

    # Step 1: Analyze
    analysis_output = analyzer_node(state)
    state.update(analysis_output)

    # Step 2: Generate Images
    image_output = image_generator_node(state)
    state.update(image_output)

    # Step 3: Design
    design_output = designer_node(state)
    state.update(design_output)

    # Step 4: Write
    writer_node(state)

    print("\n✅ Redesign complete! Check Neshima_*.html")

if __name__ == "__main__":
    main()
