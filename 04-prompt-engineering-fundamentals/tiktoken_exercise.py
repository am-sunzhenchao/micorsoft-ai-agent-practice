# EXERCISE:
# 1. Run the exercise as is first
# 2. Change the text to any prompt input you want to use & re-run to see tokens

import json

import tiktoken
from tiktoken.model import MODEL_TO_ENCODING

print(json.dumps(MODEL_TO_ENCODING, indent=2, ensure_ascii=False))
print("")

# Define the prompt you want tokenized
text = """
木星是太阳系中距离太阳第五近的行星，也是太阳系中最大的行星。
它是一颗气态巨行星，质量约为太阳的千分之一，
但却是太阳系中其他所有行星质量总和的两倍半。
木星是夜空中肉眼可见的最亮天体之一，
自古以来就为人类文明所熟知。
"""

default_model_name = "gpt-4o"
# Set the model you want encoding for
model_name = "no-such-model-xxx"  # 故意用不存在的模型名，测试异常处理
try:
    encoding = tiktoken.encoding_for_model(model_name)
except KeyError as e:
    # 找不到模型时会抛 KeyError：捕获后不中断，改用默认编码继续往下走
    print(f"捕获到异常：模型 {model_name} 不存在")
    print(f"异常信息：{e}")
    print(f"改用默认模型 {default_model_name}，程序继续执行。\n")
    # default_model_name 是「模型名」，要用 encoding_for_model；
    # 若用 get_encoding，必须传「编码名」（如 o200k_base），否则会抛 ValueError。
    encoding = tiktoken.encoding_for_model(default_model_name)


# Encode the text - gives you the tokens in integer form
tokens = encoding.encode(text)
print(tokens)

# Decode the integers to see what the text versions look like
parts = []
for token in tokens:
    text_bytes = encoding.decode_single_token_bytes(token)
    text_piece = text_bytes.decode("utf-8", errors="replace")
    parts.append(text_piece)
decoded = "".join(parts)
print(decoded)
