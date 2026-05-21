import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

load_dotenv()
try:
    model = ChatAnthropic(model="claude-3-5-sonnet-20240620", max_tokens=100)
    print(model.invoke([HumanMessage(content="Hello")]))
    print("SUCCESS 20240620")
except Exception as e:
    print("ERROR 20240620:", e)

try:
    model2 = ChatAnthropic(model="claude-3-sonnet-20240229", max_tokens=100)
    print(model2.invoke([HumanMessage(content="Hello")]))
    print("SUCCESS 20240229")
except Exception as e:
    print("ERROR 20240229:", e)
