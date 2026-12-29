from utils.get_completion_base import get_completion

# Prompt
PROMPT = "Who is the heaviest hippo of all time? only give me the name."

# Print Claude's response
print(get_completion(PROMPT))


# Prompt
PROMPT = ("Who is the heaviest hippo of all time?"
          "only give me the name."
          " Only answer if you know the answer with certainty.")

# Print Claude's response
print(get_completion(PROMPT))
