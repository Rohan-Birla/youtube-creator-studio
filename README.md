# YouTube Script Maker — Creator Studio AI

## Features in this starter project
- Login / signup (local SQLite database; passwords are salted and hashed)
- AI YouTube script generator
- Thumbnail template generator (locally designed PNG, not AI image synthesis)
- SEO title, description, tags and hashtags generator
- Hindi / English text-to-speech MP3 using gTTS
- YouTube Shorts script generator
- Per-user local history dashboard
- Dark premium Streamlit interface

## Setup (Windows / VS Code)

1. Open this folder in VS Code.
2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install packages:

   ```powershell
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env`.
5. Open `.env` and replace `put_your_groq_api_key_here` with your real Groq API key.
   Do not share `.env` or upload it to GitHub.
6. Run:

   ```powershell
   streamlit run app.py
   ```

## Important notes
- This is a local starter/MVP. SQLite stores accounts and history on this computer.
- Do not deploy this exact authentication setup publicly without adding production-grade authentication, HTTPS, secret management, rate limiting, and database backups.
- gTTS needs an internet connection and uses Google Translate text-to-speech; it is not a custom voice-cloning tool.
- Thumbnail Generator creates a polished text-based thumbnail template using Pillow. It does not generate AI photographs or artwork.
- Groq model availability can change. If the default model is unavailable for your account, set `GROQ_MODEL` in `.env` to a currently supported Groq chat model.
- AI output can contain mistakes. Verify facts, copyright, and claims before publishing.
