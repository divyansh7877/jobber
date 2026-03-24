import os
from dotenv import load_dotenv
import litellm

load_dotenv()

print("--- Environment Check ---")
print(f"LLM_MODEL: {os.getenv('LLM_MODEL')}")
print(f"MINIMAX_API_KEY set: {'Yes' if os.getenv('MINIMAX_API_KEY') else 'No'}")
print(f"GEMINI_API_KEY set: {'Yes' if os.getenv('GEMINI_API_KEY') else 'No'}")

# Test a simple call
model = os.getenv('LLM_MODEL', 'gemini/gemini-1.5-flash')
print(f"\nAttempting test call to {model}...")

try:
    response = litellm.completion(
        model=model,
        messages=[{"role": "user", "content": "Say 'Connection Successful'"}],
    )
    print(f"Result: {response.choices[0].message.content}")
except Exception as e:
    print(f"Test failed: {e}")
