import math
from collections import Counter


class TextSimilarityUtil:
    """文本相似度工具：基于词频向量的余弦相似度，纯标准库实现，无额外依赖。"""

    @staticmethod
    def tokenize(text: str) -> list[str]:
        """中文按单字切分，英文/数字按词切分，简单够用。"""
        tokens = []
        buffer = ""
        for ch in text:
            if "\u4e00" <= ch <= "\u9fff":  # CJK 字符
                if buffer:
                    tokens.append(buffer.lower())
                    buffer = ""
                tokens.append(ch)
            elif ch.isalnum():
                buffer += ch
            else:
                if buffer:
                    tokens.append(buffer.lower())
                    buffer = ""
        if buffer:
            tokens.append(buffer.lower())
        return tokens

    @classmethod
    def cosine_similarity(cls, text_1: str | None, text_2: str | None) -> float:
        """余弦相似度，取值 0~1，越大越相似。

        任一入参为 None、空串或纯空白时返回 0.0（零向量无方向），不抛异常。
        """
        if not text_1 or not text_2 or not text_1.strip() or not text_2.strip():
            return 0.0

        vec_1 = Counter(cls.tokenize(text_1))
        vec_2 = Counter(cls.tokenize(text_2))

        # 只统计两个向量都出现过的词，其余乘积为 0
        dot = sum(count * vec_2[token] for token, count in vec_1.items())
        norm_1 = math.sqrt(sum(count * count for count in vec_1.values()))
        norm_2 = math.sqrt(sum(count * count for count in vec_2.values()))
        if norm_1 == 0 or norm_2 == 0:
            return 0.0
        return dot / (norm_1 * norm_2)
