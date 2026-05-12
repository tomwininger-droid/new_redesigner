import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

load_dotenv()
model = ChatAnthropic(model="claude-sonnet-4-5-20250929")

try:
    print("Testing Anthropic API...")
    response = model.invoke([HumanMessage(content="Say 'Hello World'")])
    print(f"Response: {response.content}")
except Exception as e:
    print(f"Error: {e}")
