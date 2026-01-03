"""Test if Groq is working"""
import os
from groq import Groq

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
print(f"API Key present: {bool(GROQ_API_KEY)}")
print(f"API Key length: {len(GROQ_API_KEY)}")

if GROQ_API_KEY:
    client = Groq(api_key=GROQ_API_KEY)
    print("Groq client created successfully!")
    
    # Test a simple completion
    try:
        completion = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[{"role": "user", "content": "Say hello"}],
            max_tokens=50
        )
        print("Response:", completion.choices[0].message.content)
    except Exception as e:
        print(f"Error: {e}")
else:
    print("No API key found!")
