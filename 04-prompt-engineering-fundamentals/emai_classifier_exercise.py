import re

from utils.get_completion_base import get_completion

# Prompt template with a placeholder for the variable content
PROMPT = """These categories names are the following four:
(A) Pre-sale question
(B) Broken or defective item
(C) Billing question
(D) Other (please explain)

Please classify this email  {email}, only return the result
"""

# Prefill for Claude's response, if any
PREFILL = ""

# Variable content stored as a list
EMAILS = [
    "Hi -- My Mixmaster4000 is producing a strange noise when I operate it. It also smells a bit smoky and plasticky, like burning electronics.  I need a replacement.",

    "Can I use my Mixmaster 4000 to mix paint, or is it only meant for mixing food?",

    "I HAVE BEEN WAITING 4 MONTHS FOR MY MONTHLY CHARGES TO END AFTER CANCELLING!!  WTF IS GOING ON???",

    "How did I get here I am not good with computer.  Halp."
]

# Correct categorizations stored as a list of lists to accommodate the possibility of multiple correct categorizations per email
ANSWERS = [
    ["B"],
    ["A", "D"],
    ["C"],
    ["D"]
]

# Dictionary of string values for each category to be used for regex grading
REGEX_CATEGORIES = {
    "A": r"A\) P",
    "B": r"B\) B",
    "C": r"C\) B",
    "D": r"D\) O"
}

correct_count = 0
incorrect_cases = []

# Iterate through list of emails
for i, email in enumerate(EMAILS):
    # Substitute the email text into the email placeholder variable
    formatted_prompt = PROMPT.format(email=email)

    # Get Claude's response
    response = get_completion(formatted_prompt, prefill=PREFILL)

    # Grade Claude's response
    grade = any([bool(re.search(REGEX_CATEGORIES[ans], response)) for ans in ANSWERS[i]])

    # Track results for the final summary
    if grade:
        correct_count += 1
    else:
        incorrect_cases.append({
            "index": i,
            "email": email,
            "expected": ANSWERS[i],
            "response": response,
        })

    # Print Claude's response
    print("--------------------------- Full prompt with variable substutions ---------------------------")
    print("USER TURN")
    print(formatted_prompt)
    print("\nASSISTANT TURN")
    print(PREFILL)
    print("\n------------------------------------- Claude's response -------------------------------------")
    print(response)
    print("\n------------------------------------------ GRADING ------------------------------------------")
    print("This exercise has been correctly solved:", grade, "\n\n\n\n\n\n")

# Overall accuracy
total = len(EMAILS)
accuracy = correct_count / total if total else 0.0
print(f"==================== 整体正确率：{correct_count}/{total} = {accuracy:.2%} ====================")

# Report incorrect cases at the end
print("\n============================ 不正确题目 ============================")
if not incorrect_cases:
    print("无")
for case in incorrect_cases:
    print(f"题目 {case['index'] + 1}（输入）：\n{case['email']}")
    print(f"期望分类：{case['expected']}")
    print(f"模型结果：\n{case['response']}\n")