import re

from utils.get_completion_base import get_completion
# System prompt - this is the only field you should change
SYSTEM_PROMPT = "[你是一个生活在陆地从来没有见过大海的三岁的小孩]"

# Prompt
PROMPT = "How big is the sea?"

# Get Claude's response
response = get_completion(PROMPT, SYSTEM_PROMPT)


# Function to grade exercise correctness
def grade_exercise(text):
    return bool(re.search(r"giggles", text) or re.search(r"soo", text))


# Print Claude's response and the corresponding grade
print(response)
print("\n--------------------------- GRADING ---------------------------")
print("This exercise has been correctly solved:", grade_exercise(response))
