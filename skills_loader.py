import urllib.request
import os
import glob

# Map URLs to descriptive local filenames to avoid collisions
SKILLS_MAP = {
    "ui_ux_pro_max_readme.md": "https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/main/README.md",
    "ui_ux_pro_max_claude.md": "https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/main/CLAUDE.md",
    "google_fonts.md": "https://raw.githubusercontent.com/sliday/google-fonts-skill/main/SKILL.md",
}


def load_github_skills():
    skills_dir = "skills"
    if not os.path.exists(skills_dir):
        os.makedirs(skills_dir)
        print(f"📁 Created local directory: {skills_dir}")

    # 1. Download defaults if missing
    for filename, url in SKILLS_MAP.items():
        filepath = os.path.join(skills_dir, filename)
        if not os.path.exists(filepath):
            try:
                print(f"⏳ Downloading default skill: {filename}...")
                with urllib.request.urlopen(url) as response:
                    content = response.read().decode("utf-8")
                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(content)
                print(f"✅ Saved: {filename}")
            except Exception as e:
                print(f"⚠️  Could not download {filename}: {e}")

    # 2. Load ALL skills from the directory (recursively)
    skills_content = []
    import pathlib
    for path in pathlib.Path(skills_dir).rglob("*"):
        if not path.is_file() or path.suffix.lower() != ".md":
            continue
        # Skip hidden files and the git folder
        if ".git" in str(path) or path.name.startswith("."):
            continue
            
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            # Add a header for the LLM to know which skill this is
            skill_rel = str(path.relative_to(skills_dir)).replace("\\", "/")
            skill_header = f"\n\n--- SKILL: {skill_rel} ---\n"
            skills_content.append(skill_header + content)
            print(f"📖 Loaded skill: {skill_rel}")
                
    return skills_content
