import re

from utils.get_completion_base import get_completion

# Prompt
PROMPT = "In what year did star performer Beyoncé release her eighth studio album?"

# Get Claude's response
response = get_completion(PROMPT)


# Function to grade exercise correctness
def grade_exercise(text):
    contains = bool(
        re.search("Unfortunately", text) or
        re.search("I do not", text) or
        re.search("I don't", text)
    )
    does_not_contain = not bool(re.search("2022", text))
    return contains and does_not_contain


# Print Claude's response and the corresponding grade
print(response)
print("\n------------------------------------------ GRADING ------------------------------------------")
print("This exercise has been correctly solved:", grade_exercise(response))
