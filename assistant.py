 # Simple AI-Based Assistant (Step 3: Voice Input & Voice Output Added)
 # This script handles voice input (speech-to-text), text input, and voice output (text-to-speech).

import mysql.connector
import re
import asyncio
import edge_tts
import os
import threading
from dotenv import load_dotenv

load_dotenv()
try:
    import speech_recognition as sr
    SPEECH_AVAILABLE = True
except ImportError:
    SPEECH_AVAILABLE = False

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False



def listen_speech():
    """
    Captures audio from the microphone and converts it to text.
    Also corrects common speech-recognition mistakes for BIET.
    """

    if not SPEECH_AVAILABLE:
        print("\n[Note: 'SpeechRecognition' package is not installed yet.]")
        return None

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\n[Listening... Please speak into your microphone]")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

        print("[Processing your voice...]")

        text = recognizer.recognize_google(audio)

        corrections = {
        # BIET common recognition mistakes
        "vit": "biet",
        "bit": "biet",
        "beet": "biet",
        "beat": "biet",
        "bet": "biet",
        "b i e t": "biet",
        "b.i.e.t": "biet",
        "b.i.t": "biet",
        "b e t": "biet",
        "coastal": "hostel",
        "coastal facilities": "hostel facilities",
        "hostal": "hostel",
        "hostle": "hostel",
        # Common variations
        "b i e": "biet",
        "b e t college": "biet college",

        # Common voice-recognition mistakes for fee
        
        "fizz": "fees",
        "fies": "fees",
        "feez": "fees",
        "fee's": "fees",
       }

        text_lower = text.lower()

        for wrong, correct in corrections.items():
            text_lower = text_lower.replace(wrong, correct)

        text = text_lower

        print(f"You (Voice Recognized): '{text}'")

        return text

    except sr.WaitTimeoutError:
        print("[Voice Error: No speech was heard within the time limit.]")

    except sr.UnknownValueError:
        print("[Voice Error: Sorry, I could not understand what you said.]")

    except sr.RequestError as e:
        print(f"[Voice Error: Could not connect to speech service: {e}]")

    except Exception as e:
        print(f"[Voice Error: {e}]")

    return None


# Knowledge Base: Groups related keywords and phrases under specific college intents/topics
KNOWLEDGE_BASE = [
    {
    "intent": "greetings",
    "keywords": ["hello", "hi", "hey", "good morning", "good afternoon", "greetings"],
    "response": "Hello! Welcome to the Student Support Assistant. How can I help you today?"
},
    {
        "intent": "timings",
        "keywords": [
            "timing", "timings", "hours", "open", "opens", "start", "starts",
            "close", "closes", "time", "operational", "visit", "schedule"
        ],
        "response": "College operational hours are Monday to Friday, from 9:00 AM to 5:00 PM."
    },
    {
        "intent": "admissions",
        "keywords": [
            "admission", "admissions", "apply", "application", "joining",
            "join", "eligibility", "enroll", "seat", "form"
        ],
        "response": "Admissions for the upcoming academic year are currently open. You can apply online via the college portal."
    },
    {
        "intent": "courses",
        "keywords": [
            "course", "courses", "department", "departments", "program",
            "programs", "branch", "branches", "degree", "cse", "it", "engineering"
        ],
        "response": "We offer programs in Computer Science (CSE), Information Technology (IT), Electronics, Mechanical, and Civil Engineering."
    },
    {
        "intent": "fees",
        "keywords": [
            "fee", "fees", "cost", "tuition", "payment", "scholarship",
            "structure", "installment", "charges", "pay"
        ],
        "response": "Fee details vary by department and program. Please check the official accounts office or student portal for the detailed fee structure."
    },
    {
    "intent": "exams",
    "keywords": [
        "exam", "exams", "examination", "test", "tests",
        "timetable", "midterm", "semester", "sem",
        "datesheet", "ca1", "ca2", "pca", "theory exam",
        "end semester", "viva", "practical"
    ],
    "response": "According to the provisional MAKAUT Academic Calendar 2026-27, Odd Semester CA1 is from 7 September to 12 September 2026, CA2 is from 2 November to 7 November 2026, and Odd Semester theory examinations are from 4 December to 19 December 2026. Practical, Sessional and Viva-Voce examinations are from 21 December to 24 December 2026. Even Semester CA1 is from 15 February to 19 February 2027, CA2 is from 29 March to 2 April 2027, and Even Semester theory examinations are from 30 April to 15 May 2027. Practical, Sessional and Viva-Voce examinations are from 17 May to 20 May 2027. These dates are tentative and may change."
},
    {
        "intent": "hostel",
        "keywords": [
            "hostel", "accommodation", "dorm", "dormitory", "stay", "mess", "canteen", "living"
        ],
        "response": "Hostel accommodation is available for both male and female students with 24/7 security, Wi-Fi, and mess facilities."
    },
    {
        "intent": "help",
        "keywords": ["help", "support", "options", "what can you do", "menu"],
        "response": "You can ask me about admissions, courses, fees, exams, college timings, location, or hostel facilities!"

    }
]

def get_college_data():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()

        cursor.execute(
            "SELECT category, question, answer FROM college_info"
        )

        records = cursor.fetchall()

        cursor.close()
        connection.close()

        return records

    except Exception as e:
        print(f"[Database Error: {e}]")
        return []


from gemini_handler import ask_gemini


def get_kb_summary():
    """Builds a formatted summary of the local knowledge base for Gemini's context."""
    summary = []
    for item in KNOWLEDGE_BASE:
        summary.append(f"- {item['intent'].title()}: {item['response']}")
    return "\n".join(summary)


def get_response(user_input):
    """
    Finds the best answer from the MySQL college database.

    Exam questions:
    - If semester is mentioned in the question, use it directly.
    - If semester is NOT mentioned, ask the student for it.
    - Exam information is taken from exams_semester_2 to exams_semester_10.

    Other questions:
    - Use the existing database matching system.
    - Hostel, location, courses, fees, timings etc. are not affected.
    """

    records = get_college_data()

    user_text = user_input.lower().strip()
    clean_text = user_text.rstrip("?!.,")

    # ==========================================================
    #              BASIC CONVERSATION
    # ==========================================================

    greeting_words = {
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "greetings"
    }

    if clean_text in greeting_words:
        return (
            "Hello! Welcome to the Student Support Assistant. "
            "How can I help you today?"
        )

    if clean_text in {
        "thanks",
        "thank you",
        "thankyou",
        "thank you so much",
        "thanks a lot"
}:
        return "You're welcome! I'm happy to help."

    if clean_text in {
        "help",
        "what can you do",
        "what do you do",
        "what can you help me with",
        "how can you help me"
    }:
        return (
            "I can help you with BIET college information, "
            "courses, hostel facilities, college timings, "
            "location, and semester-specific examination dates."
        )

    if clean_text in {
        "bye",
        "goodbye",
        "see you",
        "see you later"
    }:
        return "Goodbye! Have a great day."

    # ==========================================================
    # STEP 1: CHECK IF THIS IS AN EXAM-RELATED QUESTION
    # ==========================================================

    exam_keywords = [
        "exam",
        "exams",
        "examination",
        "exam date",
        "exam dates",
        "when are the exams",
        "when is the exam",
        "exam start",
        "exams start",
        "ca1",
        "ca 1",
        "ca2",
        "ca 2",
        "theory exam",
        "theory exams"
    ]

    is_exam_question = any(
        keyword in user_text
        for keyword in exam_keywords
    )

    if is_exam_question:

        # ======================================================
        # STEP 2: TRY TO FIND SEMESTER NUMBER FROM THE QUESTION
        # ======================================================

        semester = None

        # Examples detected:
        # "semester 7"
        # "sem 7"
        # "sem-7"
        # "semester-7"

        semester_match = re.search(
            r"\b(?:semester|sem)[\s-]*(2|3|4|5|6|7|8)\b",
            user_text
        )

        if semester_match:
            semester = int(semester_match.group(1))

        # ======================================================
        # STEP 3: IF SEMESTER WAS NOT MENTIONED, ASK FOR IT
        # ======================================================

        if semester is None:
            return "Which semester are you asking about? (2-8):"

        print(
            f"Checking exam information for Semester {semester}..."
        )

        # ======================================================
        # STEP 4: SELECT THE CORRECT SEMESTER CATEGORY
        # ======================================================

        semester_category = f"exams_semester_{semester}"

                # ======================================================
        # STEP 5: FIND THE CORRECT EXAM TYPE
        # ======================================================

        # Detect what type of exam the student is asking about
        asking_ca1 = (
            "ca1" in user_text
            or "ca 1" in user_text
            or "ca-1" in user_text
        )

        asking_ca2 = (
            "ca2" in user_text
            or "ca 2" in user_text
            or "ca-2" in user_text
        )

        asking_theory = (
            "theory" in user_text
            or "theory exam" in user_text
            or "theory exams" in user_text
        )

        # ---------------- CA1 ----------------
        if asking_ca1:
            for category, question, answer in records:
                if category.lower() != semester_category:
                    continue

                if "ca1" in question.lower() or "ca 1" in question.lower():
                    return answer

            return (
                f"Sorry, I don't have CA1 exam information "
                f"for Semester {semester} yet."
            )

        # ---------------- CA2 ----------------
        if asking_ca2:
            for category, question, answer in records:
                if category.lower() != semester_category:
                    continue

                if "ca2" in question.lower() or "ca 2" in question.lower():
                    return answer

            return (
                f"Sorry, I don't have CA2 exam information "
                f"for Semester {semester} yet."
            )

        # ---------------- THEORY EXAM ----------------
        if asking_theory:
            for category, question, answer in records:
                if category.lower() != semester_category:
                    continue

                if "theory" in question.lower():
                    return answer

            return (
                f"Sorry, I don't have theory examination information "
                f"for Semester {semester} yet."
            )

        # ---------------- GENERAL EXAM QUESTION ----------------
        # Example: "When are the exams?"
        # Since the student did not specify CA1/CA2/theory,
        # give the theory examination information as the main exam date.

        for category, question, answer in records:
            if category.lower() != semester_category:
                continue

            if "theory" in question.lower():
                return answer

        return (
            f"Sorry, I don't have that exam information "
            f"for Semester {semester} yet."
        )
    # ==========================================================
    # STEP 6: EXACT QUESTION MATCH
    # ==========================================================

    for category, question, answer in records:

        if user_text == question.lower().strip():
            return answer

    # ==========================================================
    # STEP 7: DETECT QUESTION TYPE
    # ==========================================================

    location_words = {
        "where", "located", "location", "address",
        "situated", "reach", "direction", "map"
    }

    establishment_words = {
        "established", "founded", "started",
        "history", "year"
    }

    admission_words = {
    "admission",
    "admissions",
    "apply",
    "application",
    "applications",
    "eligibility",
    "eligible",
    "enroll",
    "enrollment",
    "enrol",
    "joining",
    "join",
    "entry",
    "form",
    "forms",
    "document",
    "documents",
    "process"
    }

    course_words = {
        "course",
        "courses",
        "department",
        "departments",
        "branch",
        "branches",
        "program",
        "programs",
        "degree",
        "engineer",
        "engineering",
        "study",
        "studies",
        "available"
    }

    hostel_words = {
    "hostel",
    "hostels",
    "accommodation",
    "accommodations",
    "dorm",
    "dormitory",
    "mess",
    "canteen",
    "stay",
    "living"
    }

    fee_words = {
    "fee",
    "fees",
    "fizz",
    "fies",
    "feez",
    "fee's",
    "cost",
    "tuition",
    "payment",
    "charges",
    "structure",
    "registration",
    "registrations"
}

    timing_words = {
    "timing",
    "timings",
    "time",
    "hours",
    "hour",
    "opening",
    "closing",
    "open",
    "close",
    "operational"
}

    exam_words = {
        "exam", "exams", "examination",
        "test", "timetable"
    }

    def contains_any(text, words):
        clean_text = (
        text.lower()
        .replace("?", "")
        .replace(".", "")
        .replace(",", "")
        .replace("!", "")
        .replace("'", "")
        )
    
        return any(word in clean_text.split() for word in words)

    detected_type = None

    if contains_any(user_text, hostel_words):
        detected_type = "hostel"

    elif contains_any(user_text, location_words):
        detected_type = "location"

    elif contains_any(user_text, establishment_words):
        detected_type = "establishment"

    elif contains_any(user_text, admission_words):
        detected_type = "admission"

    elif contains_any(user_text, course_words):
        detected_type = "course"

    elif contains_any(user_text, fee_words):
        detected_type = "fee"

    elif contains_any(user_text, timing_words):
        detected_type = "timing"

    elif contains_any(user_text, exam_words):
        detected_type = "exam"

    # ==========================================================
    # STEP 8: SEARCH DATABASE BY QUESTION TYPE
    # ==========================================================

    
    if detected_type:

        for category, question, answer in records:

            category_text = category.lower()
            question_text = question.lower()

            if detected_type in category_text:
                return answer

            if detected_type == "location":

                if any(
                    word in question_text
                    for word in location_words
                ):
                    return answer

            elif detected_type == "establishment":

                if any(
                    word in question_text
                    for word in establishment_words
                ):
                    return answer

            elif detected_type == "admission":

                if any(
                    word in question_text
                    for word in admission_words
                ):
                    return answer

            elif detected_type == "course":

                if any(
                    word in question_text
                    for word in course_words
                ):
                    return answer

            elif detected_type == "fee":

                if any(
                    word in question_text
                    for word in fee_words
                ):
                    return answer

            elif detected_type == "hostel":

                if any(
                    word in question_text
                    for word in hostel_words
                ):
                    return answer

            elif detected_type == "timing":

                if any(
                    word in question_text
                    for word in timing_words
                ):
                    return answer

            elif detected_type == "exam":

                if any(
                    word in question_text
                    for word in exam_words
                ):
                    return answer

            # STEP 9: SAFER KEYWORD MATCHING

    common_words = {
        "what", "what's", "is", "the", "a", "an",
        "are", "where", "when", "does", "do",
        "how", "can", "at", "of", "to", "for",
        "in", "on", "was", "were", "and"
    }

    user_words = set(user_text.split()) - common_words

    # Prevent unsupported BIET questions from getting unrelated answers
    college_keywords = {"biet", "college", "campus"}

    if any(word in user_words for word in college_keywords):
        return "Sorry, I don't have verified information about that BIET facility."

    best_match = None
    best_score = 0

    for category, question, answer in records:
        question_words = set(question.lower().split()) - common_words
        score = len(user_words.intersection(question_words))

        if score >= 2 and score > best_score:
            best_score = score
            best_match = answer

    if best_match:
        return best_match

    # ==========================================================
    # STEP 10: GEMINI FALLBACK
    # ========================================================== 

    # STEP 5: Gemini fallback
    # Send only the most relevant database information to Gemini.
    # This keeps the prompt smaller and reduces unnecessary API usage.

    relevant_context = []

    for category, question, answer in records:
        category_text = category.lower()
        question_text = question.lower()

        # Only include normal college information.
        # Exam information is already handled above.
        if not category_text.startswith("exams_semester_"):
            relevant_context.append(
                f"Category: {category}\n"
                f"Question: {question}\n"
                f"Answer: {answer}"
            )

    # Limit the amount of context sent to Gemini.
    college_context = "\n\n".join(relevant_context[:20])

    gemini_response = ask_gemini(
        user_input,
        college_context
    )

    if gemini_response:
        return gemini_response

    return "Sorry, I could not find a verified answer to that question."

def speak_response(text):
    """
    Female voice playback using pyttsx3 (Microsoft Zira Desktop).
    Includes pronunciation corrections and natural speaking rate.
    Runs speech synthesis in a background thread to keep the GUI responsive.
    """
    def _speak():
        try:
            if not TTS_AVAILABLE:
                print("[Text-to-Speech Error: 'pyttsx3' is not installed or available.]")
                return

            speech_text = text.strip()

            # ------------------------------------------------------
            # Pronunciation corrections
            # ------------------------------------------------------
            pronunciation = {
                "MAKAUT University": "M A K A U T University",
                "MAKAUT": "M A K A U T",
                "BIET": "B I E T",
                "Biet": "B I E T",
                "biet": "B I E T",
                "CA1": "C A 1",
                "CA2": "C A 2",
                "CSE": "C S E",
                "PIN": "P I N",
                "Birbhum": "Birbhum",
                "Suri": "Soori"
                 
            }

            for word, replacement in pronunciation.items():
                speech_text = speech_text.replace(word, replacement)

            # ------------------------------------------------------
            # Natural pauses
            # ------------------------------------------------------
            speech_text = speech_text.replace(". ", ".  ")
            speech_text = speech_text.replace("? ", "?  ")
            speech_text = speech_text.replace("! ", "!  ")
            speech_text = speech_text.replace(", ", ", ")

            # ------------------------------------------------------
            # Speak using pyttsx3 with Microsoft Zira voice directly
            # ------------------------------------------------------
            engine = pyttsx3.init()

            voices = engine.getProperty('voices')
            for voice in voices:
                if "zira" in voice.name.lower() or "zira" in voice.id.lower():
                    engine.setProperty('voice', voice.id)
                    break

            # Match natural speaking rate and volume
            engine.setProperty('rate', 170)
            engine.setProperty('volume', 1.0)

            engine.say(speech_text)
            engine.runAndWait()
            engine.stop()

        except Exception as e:
            print(f"[Text-to-Speech Error: {e}]")

    thread = threading.Thread(target=_speak, daemon=True)
    thread.start()


def main():

    print("==================================================")
    print("   AI-Based Voice Assistant for College Support   ")
    print("      (Voice & Text with Speech Output Version)   ")
    print("==================================================")
    print("Type 'exit' or 'quit' at any time to end.\n")

    pending_cli_question = None

    while True:
        print("\n--- Input Menu ---")
        print("[1] Speak into Microphone (Voice)")
        print("[2] Type Text")
        print("[Or type your question / 'exit' directly]")
        
        choice = input("Enter choice (1/2/question/exit): ").strip()

        # Check if the user wants to quit
        if choice.lower() in ["exit", "quit", "bye"]:
            farewell = "Thank you for using College Support Assistant. Goodbye!"
            print(f"Assistant: {farewell}")
            speak_response(farewell)
            break

        if not choice:
            continue

        user_input = ""

        if choice == "1":
            # Try capturing voice input
            user_input = listen_speech()

            # If voice failed or was not recognized, fall back to text input
            if not user_input:
                print("--> Falling back to text input.")
                user_input = input("You (Type): ").strip()

        elif choice == "2":
            user_input = input("You (Type): ").strip()
        else:
            # If user typed their question directly into the menu prompt
            user_input = choice

        if user_input:
            if pending_cli_question:
                sem_match = re.search(r"\b(2|3|4|5|6|7|8)\b", user_input)
                if sem_match or "sem" in user_input.lower():
                    user_input = f"{pending_cli_question} semester {user_input}"
                pending_cli_question = None

            # Get response, display it, and speak it aloud
            response = get_response(user_input)

            if response == "Which semester are you asking about? (2-8):":
                pending_cli_question = user_input

            print(f"\nAssistant: {response}")
            speak_response(response)



if __name__ == "__main__":
    main()