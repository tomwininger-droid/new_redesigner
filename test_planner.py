import json
import os
from dotenv import load_dotenv

load_dotenv()

from nodes import copywriter_node

state = {
    "target_url": "https://www.s-plast.co.il/",
    "creative_brief": json.dumps({"brand": {"name": "S-Plast", "industry": "plastics", "personality": "technical"}}, ensure_ascii=False)
}

result = copywriter_node(state)
print("--- BLUEPRINT ---")
print(result['design_blueprint'])
