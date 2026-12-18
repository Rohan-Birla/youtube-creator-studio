# 🎬 Creator Studio AI

An AI-powered YouTube content workspace built with **Streamlit** and **Groq**. Write scripts, generate thumbnail prompts, boost SEO, create voice-overs and make Shorts, all from one dashboard.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)

---

## ✨ Features

| Tool | What it does |
|------|--------------|
| ✍️ **AI Script Writer** | Full YouTube script (hook to CTA) in Hindi, Hinglish or English |
| 🖼️ **Thumbnail Studio** | Detailed image-generation prompt for click-worthy thumbnails |
| 🔎 **SEO Booster** | Titles, description, keywords, tags, hashtags and pinned comment |
| 🎙️ **AI Voice Studio** | Convert your script to an MP3 voice-over (gTTS) |
| ⚡ **Shorts Maker** | Fast-paced Shorts script with captions and visual suggestions |
| 🗂️ **My Projects** | Every generation is saved; view, download or delete anytime |
| 🔐 **User Accounts** | Signup/login with PBKDF2-hashed passwords (SQLite) |

---

## 🛠️ Tech Stack

- **Frontend / App:** Streamlit (custom dark theme)
- **LLM:** Groq API (default model: `openai/gpt-oss-120b`)
- **Database:** SQLite
- **Text-to-Speech:** gTTS
- **Config:** python-dotenv

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/creator-studio-ai.git
cd creator-studio-ai
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
# Optional: change the model
# GROQ_MODEL=openai/gpt-oss-120b
```

Get a free key from [console.groq.com](https://console.groq.com).

### 5. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## 📁 Project Structure

```
creator-studio-ai/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                 # API keys (not committed)
├── creator_studio.db    # SQLite database (auto-created, not committed)
├── .gitignore
└── README.md
```

---

## 🔒 Security Notes

- Passwords are hashed with **PBKDF2-HMAC-SHA256** (300,000 iterations) and a unique salt per user.
- Never commit your `.env` file or `creator_studio.db`. Both are listed in `.gitignore`.

---

## ⚠️ Notes

- The **Voice Studio** needs an internet connection (gTTS uses Google's service).
- gTTS supports Hindi (`hi`) and English (`en`). Hinglish text is read with the English voice.
- SEO output is a suggestion only; rankings are never guaranteed.

---

## 🗺️ Roadmap

- [ ] Image generation directly inside the app
- [ ] Multiple voice options
- [ ] Export projects as PDF
- [ ] Password reset flow

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

Made with ❤️ for YouTube creators.
