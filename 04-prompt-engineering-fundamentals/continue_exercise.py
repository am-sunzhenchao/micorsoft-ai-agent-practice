from utils.get_completion_base import get_completion

# Prompt
PROMPT = "Write an ode to a fabulous student who has just completed a course on prompt engineering, in the form of a sonnet."
system_prompt = "please answer the quesiton using chinese"
# Print Claude's response
print(get_completion(PROMPT, system_prompt))
