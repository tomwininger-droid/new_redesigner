from typing import TypedDict, Annotated, List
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
    # צילום מסך של האתר (או מוקאפ)
    screenshot_url: str
    # סטטוס הלקוח (למשל 'open', 'contacted', 'closed')
    status: str
    # תמונות שנוצרו על ידי AI
    generated_images: List[str]
