# gemini_test.py - Testing Gemini API Connection
# This script verifies that the Gemini API connection works using the official google-genai SDK.

import os
from dotenv import load_dotenv

load_dotenv()

try:
    from google import genai
    GENAI_INSTALLED = True
except ImportError:
    GENAI_INSTALLED = False


def test_gemini():
    if not GENAI_INSTALLED:
        print("Error: The 'google-genai' library is not installed.")
        print("Please install it using: pip install google-genai")
        return

 # Read the API key from the GEMINI_API_KEY environment variable
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set.")
        print("\nPlease set your API key before running this script:")
        print("  Windows CMD:        set GEMINI_API_KEY=your_actual_api_key")
        print("  Windows PowerShell: $env:GEMINI_API_KEY=\"your_actual_api_key\"")
        return

    try:
        # Initialize the Gemini client (it automatically picks up GEMINI_API_KEY from environment)
        client = genai.Client(api_key=api_key)

        prompt = "Say hello and explain that you are the AI component of a college voice assistant in one short sentence."
        
        print("Sending test request to Gemini...\n")
        response = client.models.generate_content(
           model="gemini-3.5-flash-lite",
            contents=prompt
        )

        print("--- Gemini Response ---")
        print(response.text)
        print("-----------------------")
        print("\nSuccess! Gemini API connection is working properly.")

    except Exception as e:
        print(f"An error occurred while connecting to Gemini: {e}")


if __name__ == "__main__":
    test_gemini()
