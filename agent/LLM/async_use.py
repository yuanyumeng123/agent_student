import asyncio
import time

from openai import RateLimitError
from agents import Agent, Runner

import local_setting

agent = Agent(
    name="AI助手",
    instructions="你是一个友好的AI助手，使用中文进行回答",
)

async def main():

    question = "你是谁？用的哪个版本的模型"
    for attempt in range(6):
        try:
            result =await Runner.run(agent, question)
            print(result.final_output)
            break
        except RateLimitError as e:
            print(f"第 {attempt + 1} 次被限流，2 秒后重试：{str(e)[:80]}")
            time.sleep(2)
    else:
        print("连续被限流，请稍后再试，或把 local_setting.py 的模型换成 glm-4.6v-flash")


    print("Hello world")

if __name__ == "__main__":
    asyncio.run(main())