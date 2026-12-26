import asyncio

from agents import Agent, Runner
from openai.types.responses import ResponseTextDeltaEvent


import local_setting

agent = Agent(
    name ="AI助手",
    instructions ="你是一个有好的AI助手。使用中文进行问答",
)

async def main():
    result = Runner.run_streamed(agent, '讲一个故事，至少三百字')

    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end='', flush=True)


if __name__ == '__main__':
    asyncio.run(main())