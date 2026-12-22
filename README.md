# 🤖 AI Chatbot with Groq API

A Python-based conversational AI chatbot powered by the **Groq API**. This project uses the OpenAI Python SDK to interact with a Large Language Model (LLM), providing real-time streaming responses and conversation history management.

## ✨ Features

- **Groq API Integration:** Connects to Groq's LLM inference API using the OpenAI Python SDK.
- **Streaming Responses:** Generates and displays responses in real time, chunk by chunk.
- **Conversation History:** Maintains conversation context throughout the session.
- **Token Counting:** Uses `tiktoken` to estimate input token consumption.
- **Token Usage Tracking:** Tracks input, output, and total token usage when provided by the API.
- **Input Validation:** Limits user input to a maximum of 1,000 estimated tokens.
- **Conversation Summarization:** Includes a mechanism for summarizing previous messages to help manage conversation context.
- **Session Reporting:** Displays conversation history and token usage statistics at the end of each session.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM inference |
| OpenAI Python SDK | API communication |
| python-dotenv | Environment variable management |
| tiktoken | Token estimation |
| Pipenv | Dependency and virtual environment management |

## 📁 Project Structure

```text
AI-Engineering/
│
├── Chatbot.py
├── Pipfile
├── Pipfile.lock
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-Chatbot.git
cd AI-Chatbot
```

### 2. Install Pipenv

```bash
python -m pip install pipenv
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

### 5. Configure environment variables

Create a `.env` file in the root directory:

```env
Groq_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Developer Console](https://console.groq.com/keys).

**Important:** Never upload your `.env` file or expose your API key in a public repository.

### 6. Run the application

```bash
python Chatbot.py
```

Alternatively, run it directly through Pipenv:

```bash
pipenv run python Chatbot.py
```

## 💬 Usage

Once the application starts, you can interact with the chatbot directly through your terminal.

**Example:**

```text
Ask me anything (Type 'quit' to exit): What is Artificial Intelligence?

Artificial Intelligence (AI) refers to the simulation of human intelligence
in machines that are designed to perform tasks such as learning,
reasoning, problem-solving, and decision-making.

Ask me anything (Type 'quit' to exit): quit

Exiting the chatbot. Goodbye!
```

When you exit the application, a session report displays the conversation history and token usage statistics.

## 🧠 How It Works

The application follows this workflow:

1. Loads API credentials from environment variables.
2. Initializes the Groq client using the OpenAI-compatible API.
3. Defines the system prompt and initializes conversation history.
4. Receives user input through the command-line interface.
5. Estimates input token consumption using `tiktoken`.
6. Sends the conversation history to the selected LLM.
7. Receives and displays the response using streaming.
8. Updates conversation history and token usage statistics.
9. Generates a session report when the user exits.

## 🔧 Model Configuration

The current implementation uses the following configuration:

| Parameter | Value |
|---|---|
| API Provider | Groq |
| API Endpoint | `https://api.groq.com/openai/v1` |
| Model | `openai/gpt-oss-20b` |
| Temperature | `0.7` |
| Maximum Output Tokens | `500` |
| Maximum Input Tokens | `1,000` |
| Tokenizer | `cl100k_base` |

These settings can be modified in `Chatbot.py`, depending on the models and parameters supported by the Groq API.

## 🚀 Future Improvements

- [ ] Improve conversation summarization and context management.
- [ ] Implement persistent conversation storage using SQLite.
- [ ] Add support for multiple LLM models.
- [ ] Build a web-based interface using Streamlit or FastAPI.
- [ ] Implement API error handling and rate-limit management.
- [ ] Add automated unit and integration tests.
- [ ] Containerize the application using Docker.

## ⚠️ Limitations

- The current application is terminal-based and does not include a graphical user interface.
- Conversation history is stored in memory and is lost when the application terminates.
- Token usage statistics depend on the usage information returned by the API.
- Conversation trimming and summarization require further testing before production use.
- Local token estimates may differ from the selected model's actual tokenizer.

## 🔐 Security

API credentials are loaded through environment variables using `python-dotenv`.

The `.env` file is excluded from version control through `.gitignore`. Use `.env.example` to document the required environment variables without exposing sensitive credentials.

## 📄 License

This project is currently available without a specified open-source license. A license can be added when reuse and distribution terms are defined.

---

**Developed with Python and Groq API.**
