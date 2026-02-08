# Telegram Bot + Local AI API Backend

This repository contains a **Telegram bot** connected to a **locally running AI backend API**. The bot receives user messages from Telegram, forwards them to the backend, processes them (chat, resume generation, PDF creation, etc.), and sends responses (text or files) back to the user.

---

## High-Level Architecture

```
User (Telegram App)
        |
        v
Telegram Servers
        |
(Long Polling via Bot API)
        |
        v
Telegram Bot (Python)
        |
(HTTP Request)
        |
        v
Backend API (Local FastAPI/Node/etc.)
        |
(LLM / Resume / PDF Logic)
        |
        v
Response (Text or PDF)
        |
        v
Telegram Bot → User
```

---

## How Communication Works (Important)

### 1. Telegram → Bot (Long Polling)

* The bot uses **long polling**, not WebSockets and not webhooks.
* Internally, the bot continuously calls Telegram’s `getUpdates` API.
* Telegram holds the request open until a new message arrives.

This is handled automatically by:

```python
app.run_polling()
```

### 2. Bot → Backend API

* When a message arrives:

  * `chat_id` is used as `session_id`
  * Message text is forwarded to your backend `/chat` or `/resume` API

```json
{
  "message": "user input",
  "session_id": "telegram_chat_id"
}
```

### 3. Backend Processing

* Backend decides the **context** based on input:

  * Normal chat
  * Resume generation
  * PDF creation
* LLM generates structured output
* PDF is generated (ReportLab)

### 4. Backend → Bot → User

* Backend returns:

  * Text response, or
  * File path / binary (PDF)
* Bot sends:

  * `reply_text()` for messages
  * `reply_document()` for PDFs

---

## Why `chat_id` Is Important

* `chat_id` uniquely identifies a Telegram user or group
* Used as:

  * Session identifier
  * Memory key (conversation history)
  * Resume ownership

This allows **stateful conversations** without login.

---

## Project Components

### 1. Telegram Bot (Python)

* Library: `python-telegram-bot`
* Mode: **Polling**
* Responsibilities:

  * Receive messages
  * Call backend API
  * Send text / PDF responses

### 2. Backend API

* Runs locally (e.g. `localhost:8000`)
* Handles:

  * Chat
  * Resume parsing
  * LLM prompt logic
  * PDF generation

### 3. ngrok (Public Tunnel)

* Exposes your local backend to the internet
* Required because:

  * Telegram servers cannot reach `localhost`

---

## What is ngrok and Why It Is Needed

### Problem

* Your backend runs on:

  ```
  http://localhost:8000
  ```
* Telegram servers **cannot access local machines**

### Solution: ngrok

* ngrok creates a **secure public HTTPS URL**
* Traffic is tunneled to your local server

Example:

```bash
ngrok http 8000
```

Result:

```
https://abc123.ngrok.io → http://localhost:8000
```

You then set:

```bash
export BACKEND_URL="https://abc123.ngrok.io"
```

---

We are currently using **long polling**, which is ideal for development.

---

## Environment Setup

### 1. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Key libraries:

* `python-telegram-bot`
* `requests`
* `reportlab`
* `python-dotenv`

---

## Environment Variables

Create a `.env` file:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
BACKEND_URL=https://abc123.ngrok.io
```

---

## How to Start the System (Step-by-Step)

### Step 1: Start Backend API

```bash
uvicorn app.main:app --reload --port 8000
```

Verify:

```
http://localhost:8000/health
```

---

### Step 2: Start ngrok

```bash
ngrok http 8000
```

Copy the HTTPS URL and update `.env`.

---

### Step 3: Start Telegram Bot

```bash
python bot.py
```

You should see polling logs.

---

### Step 4: Test via Telegram

Send message:

```
RESUME:
JOB:
Java Backend Developer with Spring Boot

INFO:
3 years experience in Java and microservices
```

Expected flow:

* Bot receives message
* Backend generates resume
* PDF is created
* PDF is sent back to Telegram

---

## File & PDF Handling Notes

* PDFs are generated in:

  ```
  output/
  ```
* Ensure directory exists:

  ```bash
  mkdir -p output
  ```
* Telegram bot sends PDF using:

  ```python
  reply_document(open(path, "rb"))
  ```

---

## Common Issues

### 1. `FileNotFoundError: output/resume.pdf`

Fix:

```bash
mkdir output
```

### 2. Bot Receives Text Instead of PDF

* Backend must return file path or binary
* Bot must use `reply_document()`

### 3. ngrok URL Changes

* Free ngrok URLs change on restart
* Update `.env` every time

