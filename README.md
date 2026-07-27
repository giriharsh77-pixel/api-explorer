# AI Chatbot using NVIDIA Llama 3.1 API

A simple command-line chatbot built in Python that uses the NVIDIA AI API to interact with the **Meta Llama 3.1 8B Instruct** model. The chatbot maintains conversation history by saving messages to a local JSON file, allowing users to continue previous conversations across sessions.

---

## Features

- Chat with the NVIDIA-hosted Llama 3.1 8B Instruct model
- conversation history using JSON
- Automatic loading of previous conversations
- Graceful error handling for common failures
- Clean and simple command-line interface

---

## Project Structure

```
project/
│
├── llm.py                 # Main chatbot program
├── .env                   # Stores NVIDIA API key
├── conversations/
│   └── chat1.json         # Saved conversation history
├── requirements.txt
└── README.md
```

---

## Requirements

- Python 3.9+
- NVIDIA API Key

Install the required packages:

```bash
pip install -r requirements.txt
```

or

```bash
pip install requests python-dotenv
```

---

## Environment Setup

Create a `.env` file in the project root.


NVIDIA_API_KEY=# your_api_key_here


Replace with your NVIDIA API key.

---

## Running the Chatbot

Run the program:

```bash
python llm.py
```

Start chatting:

```text
You: Hello
Assistant: Hello! How can I help you today?

You: Tell me a joke.
Assistant: ...
```

Type

```text
quit
```

to exit the program.

---

## Conversation History

All conversations are automatically stored in

```
conversations/chat1.json
```

When the program starts, it loads the existing conversation so the model remembers previous messages.

The conversation is automatically saved after every successful assistant response.

---

## Error Handling

The chatbot includes error handling for the following situations:

### 1. Missing API Key

If the `NVIDIA_API_KEY` is missing from the `.env` file, the program exits immediately with a clear error message.

### 2. Invalid API Key

If an incorrect API key is provided, the program displays an authentication error instead of crashing.

### 3. Connection Errors

Network failures or loss of internet connectivity are handled gracefully. The user is informed of the problem and can continue chatting once the connection is restored.

### 4. Request Timeout

If the API takes too long to respond, the request times out and an appropriate message is displayed.

### 5. Rate Limit Errors

If the API rate limit is exceeded (HTTP 429), the user is informed to wait before trying again.

### 6. API Errors

Unexpected HTTP or server-side errors are caught and displayed without terminating the application.

### 7. Corrupted Conversation File

If the saved JSON conversation file is missing or contains invalid JSON, the program warns the user and starts a fresh conversation instead of crashing.

### 8. Empty User Input

Pressing Enter without typing a message does not send an API request. The user is prompted to enter a valid message.

---

## Technologies Used

- Python
- Requests
- python-dotenv
- JSON
- NVIDIA AI API
- Meta Llama 3.1 8B Instruct

---

## Future Improvements

- Streaming responses
- Multiple chat sessions
- Conversation timestamps
- Automatic retries with exponential backoff
- Token usage statistics
- Command-line arguments for loading different conversations

---

## Author

Harsh Giri
