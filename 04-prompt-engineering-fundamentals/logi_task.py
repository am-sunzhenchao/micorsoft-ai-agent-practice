from utils.get_completion_base import get_completion

PROMPT = ("Jack is looking at Anne. Anne is looking at George. "
          "Jack is married, George is not, "
          "and we don’t know if Anne is married. "
          "Is a married person looking at an unmarried person?")

# Print Claude's response
print(get_completion(PROMPT, "", 1400))
