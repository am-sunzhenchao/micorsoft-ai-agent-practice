import re

from sys import orig_argv

from utils.get_completion_base import get_completion
from utils import TextSimilarityUtil


def extract_answer(text: str) -> str | None:
    """从带 XML 标签的回复中提取 <answer> 标签内的答案。"""
    match = re.search(r"<sentiment_result>(.*?)</sentiment_result>", text, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1).strip()
    return None


PROMPT = """Is this movie review sentiment positive or negative? Only give me a word,not other.

This movie blew my mind with its freshness and originality. In totally unrelated news, I have been living under a rock since the year 1900."""

# Print Claude's response
orignal_result = get_completion(PROMPT)
print(orignal_result)

# System prompt
SYSTEM_PROMPT = "You are a savvy reader of movie reviews."

# Prompt
PROMPT = """Is this review sentiment positive or negative? Only give me a word,not other. First, write the best 
arguments for each side,and then answer,all content in XML tags.

This movie blew my mind with its freshness and originality. In totally unrelated news, I have been living under a rock since 1900."""

# Print Claude's response
add_step_result = get_completion(PROMPT, SYSTEM_PROMPT)
print(add_step_result)

add_step_answer = extract_answer(add_step_result)
print(f"提取的答案：{add_step_answer}")

print(f"余弦相似度：{TextSimilarityUtil.cosine_similarity(orignal_result, add_step_answer):.4f}")
