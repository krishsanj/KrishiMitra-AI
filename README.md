# KrishiMitra AI 🌱

KrishiMitra AI is a multilingual, voice-first farming assistant prototype
designed to make basic farming guidance easier to access.

## Features

- English, Kannada and Hindi interface support
- Voice input using browser speech recognition
- Spoken answers using browser text-to-speech
- Crop selection: Tomato, Rice, Ragi, Maize, Cotton and All crops
- General farming guidance for common crop concerns
- Responsive interface for desktop and mobile
- Flask backend and Docker support
- No paid API key required

## Technology

- Python
- Flask
- HTML
- CSS
- JavaScript
- Browser Web Speech API
- Docker

## Run locally

1. Install Python 3.11 or newer.
2. Open a terminal in the project folder.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate it on Windows:

   `.venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Start the application:

   `python app.py`

7. Open:

   `http://localhost:3000`

## Run with Docker

Install Docker Desktop, open a terminal in the project folder and run:

`docker compose up --build`

Open `http://localhost:3000`.

## Health check

Visit `http://localhost:3000/health`.

## Important limitations

This is a rule-based prototype, not a trained generative AI model.
It provides general information and does not diagnose plant diseases
or prescribe fertilizers or pesticides. Farmers should consult qualified
local agricultural experts before making treatment decisions.

Voice features depend on browser support and microphone permission.