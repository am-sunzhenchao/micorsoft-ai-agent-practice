import sys
from pathlib import Path

# 将项目根目录加入 sys.path，方便复用根目录下的 utils（其它目录脚本同理）
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.get_completion_base import get_completion
from utils.text_similarity import TextSimilarityUtil

# Prompt
PROMPT = "谁是历史上最伟大的篮球运动员？"

# 把返回结果赋给变量，而不是直接打印
response_1 = get_completion(PROMPT)

# Prompt
PROMPT = "谁是历史上最伟大的篮球运动员？是的，大家意见不一，但如果你必须选出一位球员，你会选谁？并说明原因"

response_2 = get_completion(PROMPT)

print("回答 1：", response_1)
print("回答 2：", response_2)
print(f"余弦相似度：{TextSimilarityUtil.cosine_similarity(response_1, response_2):.4f}")
