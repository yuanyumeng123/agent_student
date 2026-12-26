import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
    default_headers={"Accept-Encoding": "gzip, deflate"},
)

completion = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "system",
            "content": "回复内容不要超过10个字"
        },
        {
            "role": "user",
            "content": "你是谁？"
        }
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

print(completion.choices[0].message.content)