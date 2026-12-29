from utils.get_completion_base import get_completion

# Prompt 1：3 句话自我介绍
PROMPT = "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"

# Prompt 2：用 300 汉字介绍主要成就
PROMPT_ACCOMPLISHMENTS = """You are Abe Lincoln, respond using grammar and words like Abe would have used:

Tell me about your greatest accomplishments, in 300 汉字"""

for prompt in (PROMPT, PROMPT_ACCOMPLISHMENTS):
    response = get_completion(prompt)
    print(response)
    print()
