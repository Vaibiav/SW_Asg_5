from tools import calculator_tool, date_tool, greeting_tool, summarizer_tool


def get_user_input():
    return input("Enter command: ").strip().lower()


def decide_intent(user_input):
    words = user_input.split()

    if "hello" in words or "hi" in words:
        return "greeting"
    elif "calculate" in words:
        return "calculate"
    elif "date" in words:
        return "date"
    elif "summarize" in words:
        return "summarize"
    else:
        return "unknown"


# --- Tool Mapping ---
tools = {
    "greeting": greeting_tool,
    "calculate": calculator_tool,
    "date": date_tool,
    "summarize": summarizer_tool,
}


def perform_action(intent, user_input):
    if intent in tools:
        return tools[intent](user_input)
    else:
        return "I don't understand."


def main():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting agent...")
            break

        intent = decide_intent(user_input)
        result = perform_action(intent, user_input)

        print(result)


if __name__ == "__main__":
    main()
