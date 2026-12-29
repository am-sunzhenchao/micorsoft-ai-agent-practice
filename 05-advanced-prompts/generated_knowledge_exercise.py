from utils.get_completion_base import get_completion

# Prompt
PROMPT = """Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
"""
system_prompt = "please answer the quesiton directly"
# Print Claude's response
print(get_completion(PROMPT, system_prompt))
