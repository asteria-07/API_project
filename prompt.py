import os
import sys
from google import genai

def get_api_key() -> str:
    """Fetch API key from environment variable (safer than hardcoding)."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: Please set the GEMINI_API_KEY environment variable.")
        print("Example (Linux/Mac): export GEMINI_API_KEY='your-key-here'")
        print("Example (Windows):   set GEMINI_API_KEY=your-key-here")
        sys.exit(1)
    return api_key

def build_prompt(topic: str) -> str:
    return f"""You are an expert Python teacher.
Explain the following topic in simple words with a beginner-friendly example.

Topic: {topic}

Structure your answer as:
1. Simple explanation (2-3 lines)
2. A short code example
3. One key takeaway
"""

def main():
    client = genai.Client(api_key=get_api_key())
    user_input = input("Enter your question: ").strip()
    if not user_input:
        print("Error: Question cannot be empty.")
        return
    prompt = build_prompt(user_input)

    try:
        response = client.models.generate_content(model="gemini-flash-latest",contents=prompt,)
        print("\n" + "=" * 50)
        print("Gemini Response")
        print("=" * 50)
        print(response.text if response and response.text else "No response text returned.")
        print("=" * 50)
    except Exception as e:
        print(f"\nError while contacting Gemini API: {e}")

if __name__ == "__main__":
    main()
