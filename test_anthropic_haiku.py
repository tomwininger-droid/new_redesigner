import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

load_dotenv()
try:
    model = ChatAnthropic(model="claude-3-haiku-20240307", max_tokens=100)
    print(model.invoke([HumanMessage(content="Hello")]))
    print("SUCCESS HAIKU")
except Exception as e:
    print("ERROR HAIKU:", e)
