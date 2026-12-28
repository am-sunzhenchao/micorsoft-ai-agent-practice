import logging
import os

from dotenv import load_dotenv
from openai import OpenAI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

load_dotenv()

api_key = os.getenv("ARK_API_KEY")
MODEL_NAME = "doubao-seed-2-1-lite-260915"

client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=api_key,
)

try:
    response = client.responses.create(
        model=MODEL_NAME,
        max_output_tokens=2000,
        temperature=0.0,
        input=[  # type: ignore
            {"Hi Claude, how are you?"}
        ],
        store=False,
    )
    logger.info(response.output_text)
except Exception as e:
    logger.error("API call failed: %s", e)

try:
    # 按照openAI的规范，不能连续出现两个user，但实际上豆包模型并不会报错
    response = client.responses.create(
        model=MODEL_NAME,
        max_output_tokens=2000,
        temperature=0.0,
        input=[  # type: ignore
            {"role": "user", "content": "What year was Celine Dion born in?"},
            {"role": "user", "content": "Also, can you tell me some other facts about her?"}
        ],
        store=False,
    )
    logger.info(response.output_text)
except Exception as e:
    logger.error("API call failed: %s", e)
