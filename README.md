# Gemini Conversational AI Agent (CLI)

A beginner-friendly Python command-line conversational agent built using the official Gemini API (`google-genai` SDK). It maintains context by storing and reloading conversation history from a local `history.json` file.

---

## Features
- **Persistent Memory:** Conversations persist across sessions. If you close the terminal and run the agent again, it remembers your previous messages.
- **Config Protection:** API keys are loaded securely from a `.env` file instead of being hardcoded.
- **Graceful Error Handling:** If the API key is missing, the application outputs a friendly setup message and exits cleanly without crashing.

---

## File Structure
```text
First_AI_Agent/
├── .env.example       # Template for environment variables (copy to .env)
├── config.py          # Handles environment configuration & verification
├── agent.py           # Handles Gemini API client and conversation history persistence
├── main.py            # Console chat loop interface (You: / Agent:)
├── requirements.txt   # Third-party Python dependencies
└── README.md          # Setup and usage guide
```

---

## Setup Instructions

### 1. Clone or Open Project Folder
Make sure you are in the project folder:
```bash
cd First_AI_Agent
```

### 2. Create a Virtual Environment (Recommended)
It is best practice to run Python projects inside a virtual environment to avoid package conflicts:

- **Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Install Dependencies
Install the required packages (`google-genai` and `python-dotenv`):
```bash
pip install -r requirements.txt
```

### 4. Configure Your Gemini API Key
1. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/).
2. Copy the `.env.example` file to create a new file named `.env`:
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **macOS / Linux:**
     ```bash
     cp .env.example .env
     ```
3. Open the `.env` file in a text editor and replace `your_key_here` with your actual Gemini API key:
   ```text
   GEMINI_API_KEY=AIzaSy...your_actual_key...
   ```

---

## How to Run

Start the chat session:
```bash
python main.py
```

### Usage
- Type your message and press **Enter** to chat with the agent.
- To exit the program, type `exit` or `quit`, or press `Ctrl + C`.
- The conversation history is automatically saved to a file named `history.json` in this folder after every response. You can delete `history.json` to start a completely fresh conversation.
