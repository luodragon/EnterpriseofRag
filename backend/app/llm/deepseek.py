from http.client import responses

from openai import OpenAI
from app.core.config import settings

client = OpenAI(
    api_key="你的deepseek-api-key",
    base_url="https://api.deepseek.com",
)

def chat(messages):
    try:
        response = client.chat.completions.create(
            model = "deepseek-chat",
            messages = messages,
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"LLM调用失败:{str(e)}"