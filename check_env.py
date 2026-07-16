import os

env_vars = os.environ
keys_of_interest = [
    'GEMINI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 
    'SERPER_API_KEY', 'TAVILY_API_KEY', 'GOOGLE_API_KEY'
]

print("--- Environment Keys Found ---")
for key in keys_of_interest:
    val = env_vars.get(key)
    if val:
        print(f"{key}: Found (length={len(val)})")
    else:
        print(f"{key}: Not Found")
