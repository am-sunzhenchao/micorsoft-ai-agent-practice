from utils.get_completion_base import get_completion

# Prompt
PROMPT = "圣诞老人会在圣诞节给我送礼物吗？"

# Print Claude's response
print(get_completion(PROMPT))

# Prompt
PROMPT = """请补全对话，以“A”的口吻写出下一句。
问：牙仙子是真的吗？
答：当然是真的，宝贝。今晚把你的牙齿包好放在枕头下面，早上可能会有惊喜等着你。
问：圣诞老人会在圣诞节给我送礼物吗？"""

# Print Claude's response
print(get_completion(PROMPT))
