from datetime import datetime


def calculator_tool(user_input):
    try:
        parts = user_input.split()
        numbers = [int(word) for word in parts if word.isdigit()]

        if len(numbers) >= 2:
            return sum(numbers)
        else:
            return "Not enough numbers"
    except:
        return "Invalid calculation"


def date_tool(user_input):
    return str(datetime.now().date())


def greeting_tool(user_input):
    return "Hello!"


def summarizer_tool(user_input):
    words = user_input.split()
    if len(words) <= 5:
        return user_input
    return " ".join(words[:5]) + "..."
