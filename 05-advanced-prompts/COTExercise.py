from utils.get_completion_base import get_completion

# Prompt
PROMPT = "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
system_prompt = "please answer the quesiton directly"
# Print Claude's response
print(get_completion(PROMPT, system_prompt))
