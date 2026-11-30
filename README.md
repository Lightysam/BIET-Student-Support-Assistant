# 🎓 BIET Student Support Assistant

An AI-powered **College Student Support Assistant** that helps students access college-related information through voice and text interaction.

The application uses Python, MySQL, and Google Gemini AI to provide information about semester-wise examinations and other college-related queries.

## ✨ Features

- 🎙️ **Voice Interaction:** Ask questions using your voice.
- 💬 **Text Interaction:** Type questions and get responses.
- 🤖 **AI-Powered Responses:** Uses Google Gemini API for AI-generated answers.
- 🗄️ **MySQL Database:** Retrieves college information from a MySQL database.
- 🔊 **Text-to-Speech:** Converts responses into speech.
- 📚 **Semester-Wise Information:** Helps students access examination-related information.
- 🖥️ **Graphical User Interface:** Simple desktop interface built using Tkinter.

## 🖥️ Application Preview

![BIET Student Support Assistant GUI](assets/gui_preview.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical User Interface |
| MySQL | Database management |
| Google Gemini API | AI-powered responses |
| SpeechRecognition | Voice input |
| PyAudio | Audio processing |
| pyttsx3 | Text-to-speech |
| edge-tts | Text-to-speech support |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
BIET-Student-Support-Assistant/
│
├── assets/
│   └── gui_preview.png
│
├── .env.example
├── .gitignore
├── README.md
├── assistant.py
├── college_voice_ai_backup.sql
├── gemini_handler.py
├── gemini_test.py
├── gui.py
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Lightysam/BIET-Student-Support-Assistant.git
```

### 2. Open the Project Folder

```bash
cd BIET-Student-Support-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🗄️ Database Configuration

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Go to **Server → Data Import**.
4. Select **Import from Self-Contained File**.
5. Choose `college_voice_ai_backup.sql`.
6. Start the import process.

Make sure the database is imported successfully before running the application.

## 🔑 Environment Variables

Create a `.env` file in the root project directory.

Add the following configuration:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=college_voice_ai

GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual MySQL password and Gemini API key.

**Important:** Never upload your `.env` file or expose your API key and database password publicly.

## 🚀 Run the Application

After completing the setup, run:

```bash
python gui.py
```

The BIET Student Support Assistant application should launch.

## 🔒 Security

- API keys and database credentials are stored in environment variables.
- The `.env` file is excluded using `.gitignore`.
- Never share your private API keys or database passwords.
- Use `.env.example` as a template for configuration.

## 🔮 Future Improvements

- Improve AI response accuracy.
- Add more college-related information.
- Enhance the graphical user interface.
- Add multilingual voice interaction.
- Expand student support features.

## 👨‍💻 Author

**Sammy**

GitHub: [@Lightysam](https://github.com/Lightysam)

Project: [BIET Student Support Assistant](https://github.com/Lightysam/BIET-Student-Support-Assistant)

---

⭐ If you find this project interesting, consider giving the repository a star!
