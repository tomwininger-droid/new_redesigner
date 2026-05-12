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

    # 2. Load ALL skills from the directory
    skills_content = []
    for filepath in glob.glob(os.path.join(skills_dir, "*.md")):
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            skills_content.append(content)
            print(f"📖 Loaded skill: {os.path.basename(filepath)}")
                
    return skills_content
