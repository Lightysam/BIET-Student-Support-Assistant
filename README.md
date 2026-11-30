Ye le, `assets/gui_preview.png` link karke updated `README.md` ka text block—bas copy kar aur paste kar de:

# 🎓 BIET Student Support Assistant

An AI-powered voice and text-based college support assistant designed to help students access college-related information through an interactive graphical interface.

## 📌 Project Overview

BIET Student Support Assistant is an AI-based academic project that allows students to ask college-related questions using voice or text input.

It retrieves relevant information from a MySQL database and uses Google Gemini AI as a fallback when the required information is unavailable.

The system aims to make accessing college information faster, easier, and more interactive.

## ✨ Key Features

* 🎤 **Voice Input:** Ask questions using voice commands.
* 💬 **Text Input:** Type questions directly into the application.
* 🤖 **AI-Powered Responses:** Google Gemini AI integration.
* 🗄️ **MySQL Database:** Stores and retrieves college information.
* 📚 **Academic Information:** Provides semester-wise examination information.
* 🔊 **Text-to-Speech:** Converts responses into speech.
* 🖥️ **Graphical User Interface:** Interactive desktop application.
* 🔄 **AI Fallback System:** Uses Gemini when information is unavailable in the database.

## 🏗️ System Architecture

```
             Student
                |
         Voice / Text Input
                |
                v
           GUI (gui.py)
                |
                v
      Main Logic (assistant.py)
                |
                v
       MySQL College Database
                |
         Information Found?
           /          \
         Yes           No
          |             |
          |             v
          |         Gemini AI
          |             |
          v             v
           Final Response
                |
                v
       GUI Display + Speech

```

## 🛠️ Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Core Programming Language |
| Tkinter | Graphical User Interface |
| MySQL | Database Management |
| Google Gemini API | AI-Based Responses |
| SpeechRecognition | Voice Input |
| PyAudio | Audio Processing |
| pyttsx3 | Text-to-Speech |
| edge-tts | Speech Generation |
| python-dotenv | Environment Configuration |

## 📂 Project Structure

BIET-Student-Support-Assistant/
│
├── assets/
│   └── gui_preview.png
├── gui.py
├── assistant.py
├── gemini_handler.py
├── gemini_test.py
├── requirements.txt
├── college_voice_ai_backup.sql
├── .env.example
├── .gitignore
└── README.md

## ⚙️ Installation & Setup

### 1. Clone the Repository

git clone [https://github.com/Lightysam/BIET-Student-Support-Assistant.git](https://github.com/Lightysam/BIET-Student-Support-Assistant.git)

### 2. Navigate to the Project Directory

cd BIET-Student-Support-Assistant

### 3. Create a Virtual Environment

python -m venv .venv

### 4. Activate the Virtual Environment

For Windows PowerShell:

..venv\Scripts\Activate.ps1

### 5. Install Dependencies

python -m pip install -r requirements.txt

### 6. Configure Environment Variables

Create a `.env` file in the project root directory using `.env.example` as a reference.

Add your own credentials:

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=college_voice_ai

GEMINI_API_KEY=your_gemini_api_key

**Important:** Replace the placeholder values with your actual MySQL credentials and Gemini API key.

### 7. Import the MySQL Database

1. Open MySQL Workbench.
2. Connect to your MySQL Server.
3. Create a database named `college_voice_ai`.
4. Navigate to **Server → Data Import**.
5. Select **Import from Self-Contained File**.
6. Choose `college_voice_ai_backup.sql`.
7. Select the target database.
8. Click **Start Import**.

### 8. Run the Application

python gui.py

## 🔄 How It Works

1. Students enter questions using voice or text.
2. The application processes the input.
3. The assistant searches for relevant information in the MySQL database.
4. If the required information is unavailable, Gemini AI generates a fallback response.
5. The final answer is displayed in the graphical interface.
6. Text-to-Speech functionality can speak the response.

## 🔐 Security Guidelines

* Never upload your actual `.env` file.
* Keep your Gemini API key private.
* Do not expose database passwords.
* Use `.env.example` to share configuration templates.
* Ensure `.gitignore` excludes sensitive files.

## 🚀 Future Improvements

* Improved AI response accuracy.
* Expanded college information database.
* Enhanced voice recognition.
* Improved graphical user interface.
* Student-specific query support.

## 👨‍💻 Author

**Lightysam**

Computer Science & Engineering Student

**Project Type:** Academic Project – Project II

---

⭐ If you find this project interesting, consider giving this repository a star!

**Suggestions and contributions are welcome.**

Paste karke **Commit changes** daba de aur bata! 🚀
