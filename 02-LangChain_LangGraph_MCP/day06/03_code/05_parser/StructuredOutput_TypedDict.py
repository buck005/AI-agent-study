
import os
from typing import TypedDict, Annotated
from langchain.chat_models import init_chat_model
import httpx
from dotenv import load_dotenv

load_dotenv()

# 创建一个忽略SSL证书验证的客户端，并设置较长的超时时间
insecure_http_client = httpx.Client(verify=False, timeout=60.0)
llm = init_chat_model(
    model="qwen-plus",
    model_provider="openai",
    api_key=os.getenv("QWEN_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    http_client=insecure_http_client  # 注入自定义客户端
)

class Animal(TypedDict):
    animal: Annotated[str, "动物"]
    emoji: Annotated[str, "表情"]

class AnimalList(TypedDict):
    animals: Annotated[list[Animal], "动物与表情列表"] # List<Animal>

messages = [{"role": "user", "content": "任意生成三种动物，以及他们的 emoji 表情"}]

llm_with_structured_output = llm.with_structured_output(AnimalList)
resp = llm_with_structured_output.invoke(messages)
print(resp)


