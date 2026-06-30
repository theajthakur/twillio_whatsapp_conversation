# VijSolar WhatsApp AI Chatbot

An AI-powered WhatsApp customer support chatbot for VijSolar, a solar energy company in India. Built with FastAPI, Twilio, and Google Gemini AI, it automatically handles customer queries on WhatsApp and replies in a natural, conversational way — like a real support person would.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Prerequisites](#prerequisites)
- [Setup and Installation](#setup-and-installation)
- [Environment Variables](#environment-variables)
- [Running the App](#running-the-app)
- [API Endpoints](#api-endpoints)
- [Twilio Webhook Configuration](#twilio-webhook-configuration)
- [AI Behavior and Customization](#ai-behavior-and-customization)
- [Security Notes](#security-notes)

---

## Overview

This project is a backend webhook service that connects three things together: Twilio to receive and send WhatsApp messages, Google Gemini 2.5 Flash to generate smart replies, and FastAPI to handle the whole thing efficiently.

When a customer messages your Twilio WhatsApp number, the bot picks it up, sends it to Gemini with context about VijSolar, and replies with something that feels human — no robotic bullet lists, no stiff corporate language. Just a friendly, helpful response about solar panels, pricing, installation, EMI options, and whatever else the customer needs.

---

## Features

- Real-time WhatsApp messaging via Twilio's WhatsApp API
- Powered by Google Gemini 2.5 Flash for fast, accurate AI responses
- Responses are scoped to VijSolar's domain — it won't go off-topic
- Humanized, conversational tone — reads like a real person on WhatsApp
- Personalized replies using the customer's WhatsApp profile name
- Handles text messages and gracefully declines unsupported types like images or audio
- Logs message delivery status updates via a dedicated status webhook
- All secrets managed through a `.env` file — nothing hardcoded

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core runtime |
| FastAPI | HTTP webhook server |
| Uvicorn | ASGI server to run FastAPI |
| Twilio Python SDK | WhatsApp messaging via TwiML |
| Google GenAI SDK | Gemini 2.5 Flash AI responses |
| python-dotenv | Load environment variables from `.env` |

---

## Project Structure

```
whatsapp/
│
├── main.py          # FastAPI app — webhook endpoints for WhatsApp
├── ai_message.py    # Gemini AI client — generates smart replies
├── .env             # Secret keys (not committed to git)
├── .gitignore       # Ignores .env and other sensitive files
└── venv/            # Python virtual environment
```

---

## How It Works

```
Customer sends WhatsApp message
        |
        v
  Twilio receives it
        |
        v
  POST /webhook/whatsapp  <-- FastAPI endpoint
        |
        |-- Extracts: Body, ProfileName, From, MessageType
        |
        |-- If MessageType == "text"
        |       |
        |       v
        |  genMessage(query)  <-- ai_message.py
        |       |
        |       v
        |  Gemini 2.5 Flash generates reply
        |
        v
  TwiML response sent back to Twilio
        |
        v
  Customer receives reply on WhatsApp
```

Non-text messages (images, audio, stickers) get a simple "Not supported!" reply.

Message delivery status updates — sent, delivered, read, failed — are logged via the `/webhook/whatsapp/status` endpoint.

---

## Prerequisites

Before you get started, make sure you have the following ready:

- Python 3.10 or higher installed on your machine
- A Twilio account with a WhatsApp Sandbox or a verified WhatsApp number
- A Google AI Studio account with a Gemini API key
- ngrok (or any similar tunneling tool) to expose your local server during development

---

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/theajthakur/twillio_whatsapp_conversation.git
cd twillio_whatsapp_conversation
```

### 2. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn twilio google-genai python-dotenv
```

If you prefer using a requirements file, create `requirements.txt` with the following:

```
fastapi
uvicorn
twilio
google-genai
python-dotenv
```

Then install with:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root. This file is gitignored, so it will never be committed.

```env
GEMINI_KEY=your_google_gemini_api_key_here
```

| Variable | Description |
|---|---|
| `GEMINI_KEY` | Your Google Gemini API key from [Google AI Studio](https://aistudio.google.com/) |

Never commit your `.env` file. It is already listed in `.gitignore`, but it is worth double-checking before pushing anything.

---

## Running the App

Start the FastAPI server with Uvicorn:

```bash
uvicorn main:app --reload --port 8000
```

The server will be running at `http://127.0.0.1:8000`.

For local development, you need to expose this to the internet so Twilio can reach your webhook. Use ngrok for that:

```bash
ngrok http 8000
```

Copy the generated `https://xxxx.ngrok.io` URL — you will need it when setting up the Twilio webhook.

---

## API Endpoints

### POST /webhook/whatsapp

The main WhatsApp message webhook. Twilio calls this endpoint every time a customer sends a message to your WhatsApp number.

**Request** (form-encoded, sent automatically by Twilio):

| Field | Description |
|---|---|
| `Body` | The text content of the WhatsApp message |
| `ProfileName` | Sender's WhatsApp display name |
| `From` | Sender's WhatsApp number, e.g. `whatsapp:+919876543210` |
| `MessageType` | Type of message: `text`, `image`, `audio`, etc. |

**Response**: TwiML XML containing the AI-generated reply.

---

### POST /webhook/whatsapp/status

Delivery status callback endpoint. Twilio calls this to report updates on messages you sent.

**Logged fields:**
- `MessageSid` — unique Twilio message identifier
- `MessageStatus` — current status: `sent`, `delivered`, `read`, `failed`, etc.

---

## Twilio Webhook Configuration

1. Log in to your [Twilio Console](https://console.twilio.com/)
2. Go to **Messaging** and open your WhatsApp Sandbox or number settings
3. Set the **"When a message comes in"** URL to:
   ```
   https://your-ngrok-url.ngrok.io/webhook/whatsapp
   ```
   Method: POST

4. Optionally, set the **Status Callback URL** to:
   ```
   https://your-ngrok-url.ngrok.io/webhook/whatsapp/status
   ```
   Method: POST

---

## AI Behavior and Customization

The chatbot's personality and scope are defined by a system prompt in `ai_message.py`. The current setup tells Gemini to act as a VijSolar customer support agent — concise, natural, and focused on solar energy topics like panels, pricing, installation, and financing.

Here is what the bot does right now:

- Responds as a VijSolar customer support agent
- Keeps replies short — one to three sentences at most
- Sounds like a real person chatting on WhatsApp, not a corporate FAQ
- Stays on topic — solar energy, VijSolar products, pricing, installation, EMI
- Politely steers off-topic questions back toward VijSolar services

If you want to adapt this for a different business, just update the `SYSTEM_PROMPT` constant in `ai_message.py`. Change the company name, describe your services, and adjust the behavior rules to fit your context.

One thing worth noting: the bot uses a persistent chat session via `client.chats.create()`, which means Gemini retains conversation history within a single server session. If you restart the server, the history resets.

---

## Security Notes

- Keep your `.env` file private and never push it to a public repository.
- In production, validate Twilio request signatures to make sure incoming requests are genuinely from Twilio. The Twilio Python SDK provides a `RequestValidator` for this.
- Always use HTTPS in production. Twilio will warn you and may reject HTTP webhook URLs.
- For production deployments, consider hosting on a platform like Railway, Render, or Google Cloud Run instead of relying on ngrok.

---

## License

This project is open for educational and business use. Feel free to fork it and customize it for your own WhatsApp AI bot.

---

## Author

Vijay (VijSolar)  
GitHub: [@theajthakur](https://github.com/theajthakur)
