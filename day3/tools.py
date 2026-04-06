from datetime import datetime


def calculator_tool(user_input):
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


def date_tool(user_input):
    return str(datetime.now().date())


def greeting_tool(user_input):
    return "Hello!"


def summarizer_tool(user_input):
    # simple mock summarizer
    words = user_input.split()
    if len(words) <= 5:
        return user_input
    return " ".join(words[:5]) + "..."
