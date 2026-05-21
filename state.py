from typing import TypedDict, Annotated, List, Optional
import operator

class AgentState(TypedDict):
    # רשימת הודעות לשמירת היסטוריה
    messages: Annotated[List, operator.add]
    # כתובת האתר שאנחנו מנתחים (למשל yogalaya.co.il)
    target_url: str
    # רשימת הסקילים (הקוד מה-GitHub) שהמעצב יכול להשתמש בהם
    available_skills: List[str]
    # הקוד הסופי שנוצר
    generated_code: str
    # תוכן האתר שנסרק
    scraped_content: str
    # בריף יצירתי לניתוח המותג
    creative_brief: str
    # דו"ח ביקורת עיצוב (שיפורים נדרשים)
    design_audit: str
    # פידבק מהמבקר (אם יש)
    critic_feedback: Optional[str]
    # מספר ניסיונות חוזרים
    retry_count: int
    # מדריך סגנון נוכחי (צבעים, פונטים)
    current_style_guide: str
    # טיוטת אימייל לשיווק
    email_draft: str
    # נתיב לקובץ הוידאו שהוקלט
    video_path: str
    # שם קובץ העיצוב החדש
    redesign_file: str
    # סוג ה-CMS (WordPress, Wix וכו')
    cms: str
    # כתובת לתמונת המסך
    screenshot_url: str
    # מצב כיוונון ממוקד (למשל local_sections, global_styles, full)
    tweak_mode: Optional[str]
    # הנחיות כיוונון של המשתמש
    tweak_instruction: Optional[str]
    # Architect Output (NEW for v3)
    design_blueprint: str
    # Generated Images (NEW for v3)
    generated_images: List[str]
    # Front-end inspiration/reference URLs for designer-brain extraction
    reference_urls: List[str]
    # Re-engineered taste/design spec from inspiration URLs
    designer_brain: str
    # Saved JSON artifact path for the designer-brain spec
    designer_brain_file: str
