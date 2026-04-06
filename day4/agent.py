from tools import calculator_tool, summarizer_tool


def get_user_input():
    return input("Enter command: ").strip().lower()


def plan_steps(user_input):
    # Simple rule-based planner

    if "average" in user_input and "summarize" in user_input:
        return ["extract_numbers", "calculate_average", "summarize"]

    return ["unknown"]


def extract_numbers(user_input):
    numbers = []
    for word in user_input.split():
        if word.isdigit():
            numbers.append(int(word))
    return numbers


def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def summarize_result(result):
    return f"The average is {result}, which is a computed value."


def execute_plan(plan, user_input):
    data = None

    for step in plan:
        if step == "extract_numbers":
            data = extract_numbers(user_input)
            print(f"[STEP] Extracted numbers: {data}")

        elif step == "calculate_average":
            data = calculate_average(data)
            print(f"[STEP] Calculated average: {data}")

        elif step == "summarize":
            data = summarize_result(data)
            print(f"[STEP] Summary: {data}")

        else:
            return "I don't understand the task."

    return data


def main():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting agent...")
            break

        plan = plan_steps(user_input)
        result = execute_plan(plan, user_input)

        print("\nFinal Output:", result)


if __name__ == "__main__":
    main()
