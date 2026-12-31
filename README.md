# Medical AI Assistant

A web app where you upload medical PDF documents and ask questions about them in a chat window.

> **Disclaimer:** This project is for learning and information only. It is not a substitute for advice, diagnosis or treatment from a qualified doctor.

## Features

- Upload PDF documents
- Ask questions about the uploaded documents
- Chat interface with sidebar

## Tech Stack

- **Frontend:** React, Vite, Tailwind CSS
- **Backend:** Python, FastAPI
- **Package managers:** npm, uv

## Project Structure

```
Medical_AI_assistant/
├── client/                 # Frontend
│   └── src/
│       ├── components/     # ChatWindow, Header, Sidebar
│       └── services/       # API calls
└── server/                 # Backend
    ├── middleware/         # Exception handling
    ├── modules/            # LLM, PDF, vector store and query logic
    ├── routes/             # Upload and question endpoints
    ├── logger.py
    └── main.py
```

## Getting Started

### Prerequisites

- Node.js
- Python
- [uv](https://docs.astral.sh/uv/)

### 1. Clone the repository

```bash
git clone https://github.com/Mohammed-Shahnan/medical-AI-assistant.git
cd medical-AI-assistant
```

### 2. Start the backend

```bash
cd server
uv sync
uv run uvicorn main:app --reload
```

Create a `.env` file in the `server` folder with the API keys the project needs.

### 3. Start the frontend

Open a second terminal:

```bash
cd client
npm install
npm run dev
```

Open the URL shown in the terminal (usually `http://localhost:5173`).
