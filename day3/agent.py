import os
from openai import OpenAI
from dotenv import load_dotenv

from tools import calculator_tool, date_tool, greeting_tool, summarizer_tool

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# --- Tool Mapping ---
tools = {
    "greeting": greeting_tool,
    "calculate": calculator_tool,
    "date": date_tool,
    "summarize": summarizer_tool,
}


def get_user_input():
    return input("Enter command: ").strip().lower()


def decide_tool_with_llm(user_input):
    # Simulated LLM decision (fallback)

    if any(word in user_input for word in ["hello", "hi"]):
        return "greeting"
    elif "calculate" in user_input:
        return "calculate"
    elif "date" in user_input:
        return "date"
    elif "summarize" in user_input:
        return "summarize"
    else:
        return "unknown"


def perform_action(tool_name, user_input):
    if tool_name in tools:
        return tools[tool_name](user_input)
    else:
        return "I don't understand."


def main():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting agent...")
            break

        tool_name = decide_tool_with_llm(user_input)
        result = perform_action(tool_name, user_input)

        # --- Logs (IMPORTANT for assignment) ---
        print(f"[LOG] Selected Tool: {tool_name}")
        print(f"[LOG] Output: {result}")

        print(result)


if __name__ == "__main__":
    main()
