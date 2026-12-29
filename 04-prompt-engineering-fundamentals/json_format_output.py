from utils.get_completion_base import get_completion

# Variable content
ANIMAL = "Cat"

# Prompt template with a placeholder for the variable content
# {
#   "first_line": "Curled soft fur breathes slow",
#   "second_line": "Paws bat at faint drifting motes",
#   "third_line": "Soft purr fills the hush"
# }
# PROMPT = f"Please write a haiku about {ANIMAL}.
# Use JSON format with the keys as \"first_line\", \"second_line\", and \"third_line\"."

PROMPT = f"Please write a haiku about {ANIMAL}. the result Use JSON format."

# Prefill for Claude's response
PREFILL = "{"

# Print Claude's response
print("--------------------------- Full prompt with variable substutions ---------------------------")
print("USER TURN")
print(PROMPT)
print("\nASSISTANT TURN")
print(PREFILL)
print("\n------------------------------------- Claude's response -------------------------------------")
print(get_completion(PROMPT))
