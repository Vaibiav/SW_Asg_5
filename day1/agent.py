from datetime import datetime


def get_user_input():
    return input("Enter command: ").strip().lower()


def decide_intent(user_input):
    if "hello" in user_input or "hi" in user_input:
        return "greeting"
    elif "calculate" in user_input:
        return "calculate"
    elif "date" in user_input:
        return "date"
    else:
        return "unknown"


# --- Action Functions ---


def greeting_action(user_input):
    return "Hello!"


def calculate_action(user_input):
    try:
        parts = user_input.split()
        num1 = int(parts[1])
        operator = parts[2]
        num2 = int(parts[3])

        if operator == "+":
            return num1 + num2
        else:
            return "Only + is supported"
    except:
        return "Invalid calculation format"


def date_action(user_input):
    return str(datetime.now().date())


def unknown_action(user_input):
    return "I don't understand."


# --- Action Mapping ---

actions = {
    "greeting": greeting_action,
    "calculate": calculate_action,
    "date": date_action,
    "unknown": unknown_action,
}


def perform_action(intent, user_input):
    return actions[intent](user_input)


def main():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting agent...")
            break

        intent = decide_intent(user_input)
        response = perform_action(intent, user_input)

        print(response)


if __name__ == "__main__":
    main()
