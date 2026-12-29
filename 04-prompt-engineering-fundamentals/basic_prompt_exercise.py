from utils.get_completion_base import get_completion

prompts = [
    "Hi Claude, how are you?",
    "Can you tell me the color of the ocean?",
    "What year was Celine Dion born in?",
]

for prompt in prompts:
    print(f"PROMPT: {prompt}")
    # print(f"RESPONSE: {get_completion(prompt)}")
    print()


SYSTEM_PROMPT = "Your answer should always be a series of critical thinking questions that further the conversation (do not provide answers to your questions). Do not actually answer the user question."

# Prompt
PROMPT = "Why is the sky blue?"

# Print Claude's response
print(get_completion(PROMPT, SYSTEM_PROMPT))
