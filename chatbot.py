import sys
from pathlib import Path

from llm import call_model, check_api_key, APIKeyMissingError
from history import load_history, save_history

CONVERSATION_DIR = Path("conversations")
CONVERSATION_FILE = CONVERSATION_DIR / "history.json"

SYSTEM_PROMPT = {
    "role": "system",
    "content": "You are a helpful assistant.",
}


def run_chat(messages):
    
    print("Type 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

      
        if not user_input:
            print("(Please type something before hitting enter.)")
            continue

        messages.append({"role": "user", "content": user_input})

        reply = call_model(messages)

        if reply is None:
  
            messages.pop()
            print("(That message wasn't sent — you can try again.)\n")
            continue

        messages.append({"role": "assistant", "content": reply})
        print(f"\nAssistant: {reply}\n")

    return messages


def main():
  
    try:
        check_api_key()
    except APIKeyMissingError as e:
        print(f"Error: {e}")
        sys.exit(1)

    messages = load_history(CONVERSATION_FILE, default_system_prompt=SYSTEM_PROMPT)

    messages = run_chat(messages)

    save_history(CONVERSATION_FILE, messages)
    print(f"Conversation saved to {CONVERSATION_FILE}")


if __name__ == "__main__":
    main()
