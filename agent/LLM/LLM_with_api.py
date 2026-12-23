import os
from openai import OpenAI

os.environ["OPENAI_BASE_URL"] = "https://api.deepseek.com"
os.environ["OPENAI_API_KEY"] = "sk-d555cd7dc949471a9e5aa1e9ecb4eaa2"

client = OpenAI()

completion = client.chat.completions.create(
    model ='deepseek-flash',
    messages=[
        {
            "role":"user",
            "content":"你是谁？"
        }
    ],
)

print(completion.choices[0].message.content)