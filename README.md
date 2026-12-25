# 🤖 JARVIS – AI Voice Assistant

An intelligent Python-based voice assistant inspired by JARVIS from Iron Man. JARVIS listens to voice commands, responds through speech, performs everyday tasks, and provides AI-powered conversational assistance.

## ✨ Features

- 🎙️ **Voice Recognition** – Recognizes spoken commands using Speech Recognition.
- 🔊 **Text-to-Speech** – Responds with voice using Google Text-to-Speech (gTTS).
- 🌐 **Web Automation** – Opens websites such as Google, YouTube, Facebook, and LinkedIn.
- 🎵 **Music Playback** – Plays songs using a customizable music library.
- 📰 **News Updates** – Fetches the latest headlines using NewsAPI.
- 🧠 **AI Conversations** – Processes general questions using an AI integration.

## 🛠️ Technologies Used

- Python
- SpeechRecognition
- PyAudio
- gTTS
- Pygame
- Requests
- OpenAI API
- Python-dotenv

## 📁 Project Structure

```text
jarvis/
│
├── main.py
├── musicLibrary.py
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/jarvis-ai-assistant.git
```

### 2. Navigate to the project directory

```bash
cd jarvis-ai-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install SpeechRecognition PyAudio requests pygame python-dotenv gTTS openai
```

### 5. Configure environment variables

Create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_openai_api_key
NEWS_API_KEY=your_news_api_key
```

Replace the placeholders with your own API keys.

**Important:** Never upload your `.env` file or expose your API keys publicly.

### 6. Run JARVIS

```bash
python main.py
```

Say **"Jarvis"** to activate the assistant and then give your command.

## 🚀 Future Improvements

- Integrate a free local AI model using Ollama.
- Improve voice recognition accuracy.
- Add more natural conversational abilities.
- Introduce smart home automation.
- Add more voice-controlled system operations.

## 🎯 Project Goal

The goal of this project is to explore Python programming, speech recognition, artificial intelligence, and automation by building a practical voice-controlled personal assistant.

---

**Developed with ❤️ using Python.**
