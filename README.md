BIET Student Support Assistant
1. Project Overview
BIET Student Support Assistant is an AI-based voice and text college support system.
It helps students get information about the college using text input or voice input.
2. System Architecture
Student
↓
Voice / Text Input
↓
GUI (gui.py)
↓
Main Assistant Logic (assistant.py)
↓
College Data / MySQL Database
↓
Gemini AI Fallback (gemini_handler.py)
↓
Final Response
↓
GUI Display + Text-to-Speech
3. -Features-

Voice Input
Text Input
AI-based question answering
MySQL College Database
Gemini AI Fallback
Semester-wise Examination Information
Text-to-Speech Response
College Information Support
Graphical User Interface

4. Technologies Used

Python
Tkinter
MySQL
Google Gemini API
SpeechRecognition
PyAudio
pyttsx3
edge-tts
python-dotenv

5. Project Files

gui.py - Handles the graphical user interface.
assistant.py - Contains the main assistant logic and responses.
gemini_handler.py - Handles Gemini AI responses.
gemini_test.py - Used for testing Gemini connectivity.
requirements.txt - Contains the required Python packages.
college_voice_ai_backup.sql - MySQL database backup.
.env - Stores database credentials and Gemini API key. Create your own file; do not share it.

6. How It Works

Student enters a question using text or voice.
The question is processed by the assistant.
College-related information is retrieved from the MySQL database.
If required information is unavailable, Gemini AI is used as a fallback.
The answer is displayed in the GUI.
The response can also be spoken using Text-to-Speech.

7. Installation and Setup
Step 1: Install Python
Install Python 3.12 and enable the option to add Python to PATH.
Step 2: Install MySQL
Install MySQL Server and MySQL Workbench.
Step 3: Open the Project
Open the project folder in Antigravity IDE or a terminal.
Step 4: Create a Virtual Environment
python -m venv .venv

Step 5: Activate the Virtual Environment
.\.venv\Scripts\Activate.ps1

Step 6: Install Dependencies
python -m pip install -r requirements.txt

Step 7: Configure Environment Variables
Create a .env file in the project folder and add your own credentials:
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=college_voice_ai

GEMINI_API_KEY=your_gemini_api_key

Replace the placeholder values with your own MySQL password and Gemini API key.
Step 8: Import MySQL Database

Open MySQL Workbench.
Connect to your MySQL Server.
Create a database named college_voice_ai.
Go to Server → Data Import.
Select Import from Self-Contained File.
Choose college_voice_ai_backup.sql.
Select the target database.
Click Start Import.

Step 9: Run the Application
python gui.py

8. Security Notes

Never share your actual .env file.
Keep your Gemini API key private.
Use your own MySQL credentials.
The .gitignore file excludes .env and .venv from Git tracking.

9. Author
BIET Student Support Assistant
Academic Project – Project II
