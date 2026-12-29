from utils.get_completion_base import get_completion

# Prompt
PROMPT = "Complete the following: Once upon a time there was a"

response = get_completion(PROMPT)

# print response
print(response)