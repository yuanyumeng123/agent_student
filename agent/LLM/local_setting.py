import os

from openai import AsyncOpenAI
from dotenv import load_dotenv
from agents import (
    set_default_openai_api,
    set_default_openai_client,
    set_tracing_disabled,
)

load_dotenv()

model_name = 'glm-4.6v-flash'  # 免费且较稳定；GLM-4.7-Flash 高峰期频繁 429
os.environ['OPENAI_DEFAULT_MODEL'] = model_name  # agents 0.30 通过环境变量读取默认模型

client = AsyncOpenAI(
    base_url=os.environ['ZHIPU_BASE_URL'],
    api_key=os.environ['ZHIPU_API_KEY'],
)

set_default_openai_client(client=client, use_for_tracing=False)  # 使用自定义客户端
set_default_openai_api("chat_completions")  # 使用兼容的 chat completions 模式
set_tracing_disabled(disabled=True)  # 禁用 openai 的跟踪功能