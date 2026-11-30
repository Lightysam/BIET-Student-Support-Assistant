# gemini_handler.py - Gemini AI Integration Module
# Handles querying Gemini AI model using the official google-genai SDK.

import os
from dotenv import load_dotenv

load_dotenv()

try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

# Set to True or set environment variable DEBUG_MODE=1 to view developer debug errors
DEBUG_MODE = os.environ.get("DEBUG_MODE", "0") in ["1", "true", "True"]

def ask_gemini(user_query, kb_summary=""):
    """
    Queries the Gemini AI model (gemini-3.6-flash) if local knowledge base doesn't have an answer.
    Uses environment variable GEMINI_API_KEY.
    """
    if not GENAI_AVAILABLE:
        return None

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return None

    try:
        # Create Gemini client using the API key
        client = genai.Client(api_key=api_key)

        # Build prompt with verified college context
        system_instructions = (
            "You are a Voice Support Assistant.\n\n"

            "VERIFIED COLLEGE INFORMATION:\n"
            f"{kb_summary}\n\n"

            "IMPORTANT RULES:\n"
            "1. The information above is the only verified source for college-specific information.\n"
            "2. Never invent, guess, assume, or make up college-specific facts.\n"
            "3. If the user asks about the college and the information is not present above, say exactly: "
            "\"I am sorry, that specific information is not available in the college records.\"\n"
            "4. Do not use general knowledge to answer a college-specific question.\n"
            "5. For general educational or general knowledge questions, answer normally and concisely.\n"
            "6. Keep responses short and suitable for voice output.\n"
            "7. Do not use Markdown, bullet points, tables, or complicated symbols.\n"
            "8. Answer only what the user asked. Do not provide unrelated information.\n\n"

            f"USER QUESTION:\n{user_query}"
        )

        # Ask Gemini
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=system_instructions
        )

        # Return Gemini's answer
        if response and response.text:
            return response.text.strip()
    except Exception as e:
        # Print simple user-friendly message
        print("[Gemini AI is currently unavailable. Continuing with local college data.]")

        if DEBUG_MODE:
            print(f"[Developer Debug]: {type(e).__name__} - {e}")
    return None
