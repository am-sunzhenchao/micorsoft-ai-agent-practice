import logging
import os
import time

from dotenv import load_dotenv
from openai import OpenAI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

load_dotenv()

api_key = os.getenv("ARK_API_KEY")
deployment = "doubao-seed-2-1-lite-260915"

client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=api_key,
)


def get_completion(input_prompt: str, system_prompt="", max_output_tokens=16000, prefill="", temperature=0.7):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": input_prompt})
    if prefill:
        # Ark Responses API 预填续写要求：partial=true 必须写在最后一条
        # assistant 消息对象内；放在请求体顶层会被判为 MissingParameter。
        messages.append({"role": "assistant", "content": prefill, "partial": True})

    start = time.perf_counter()
    response = client.responses.create(
        model=deployment,
        max_output_tokens=max_output_tokens,
        input=messages,
        temperature=temperature,
        store=False,
    )
    elapsed = time.perf_counter() - start

    usage = response.usage
    input_cached = (
        usage.input_tokens_details.cached_tokens
        if usage.input_tokens_details
        else 0
    )
    output_reasoning = (
        usage.output_tokens_details.reasoning_tokens
        if usage.output_tokens_details
        else 0
    )
    logger.info(
        "tokens: input=%s (cached=%s), output=%s (reasoning=%s), total=%s, elapsed=%.2fs",
        usage.input_tokens,
        input_cached,
        usage.output_tokens,
        output_reasoning,
        usage.total_tokens,
        elapsed,
    )

    return response.output_text


if __name__ == "__main__":
    # ---------- Call the helper method

    # 1. Set primary content or prompt text
    text = f"""
oh say can you see
"""

    # 2. Use that in the prompt template below
    prompt = f"""
```{text}```
"""

    # 3. Run the prompt
    response = get_completion(prompt)
    print(response)
