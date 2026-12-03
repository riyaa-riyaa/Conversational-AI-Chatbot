# 🤖 Conversational AI Chatbot with Gemini API

## 📌 Project Overview

A Python-based Conversational AI Chatbot integrated with Google's Gemini API. The chatbot maintains conversation history, allowing it to remember previous interactions and generate relevant, context-aware responses.

This project demonstrates how Large Language Models (LLMs) can be integrated with Python to build interactive AI-powered conversational applications.

## ✨ Key Features

- **Gemini API Integration:** Connects Python with Google's Gemini language model.
- **Conversational History:** Maintains previous user and chatbot interactions.
- **Context-Aware Responses:** Generates responses based on previous conversations.
- **Prompt Handling:** Processes user queries and generates AI-powered responses.
- **Secure API Authentication:** Uses environment variables to protect API credentials.
- **Interactive Chat Experience:** Enables continuous conversations between users and the AI chatbot.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## 📂 Project Structure

```text
Conversational-AI-Chatbot/
│
├── chatbot1.py
├── chatbot2.py
├── chatbot3.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Main Implementation:** `chatbot2.py` contains the conversational history functionality.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/riyaa-riyaa/Conversational-AI-Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd Conversational-AI-Chatbot
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 6. Run the Chatbot

```bash
python chatbot2.py
```

## 🔐 Security

- API credentials are stored in environment variables.
- Python-dotenv is used to load environment variables.
- The `.env` file is excluded from version control using `.gitignore`.
- Sensitive API credentials are not included in the source code.

## 🎯 Project Objective

The main objective of this project is to understand Large Language Model (LLM) integration with Python and explore how conversation history helps maintain context across multiple interactions.

It provides practical experience in working with Google's Gemini API, prompt handling, environment variables, and building conversational AI applications.

## 👩‍💻 Author

**Riya**

GitHub: [riyaa-riyaa](https://github.com/riyaa-riyaa)

---

⭐ If you find this project interesting, feel free to explore the repository!
