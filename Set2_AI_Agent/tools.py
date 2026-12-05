
def calculator(expression):
    """
    Performs basic mathematical calculations.
    Supports addition, subtraction, multiplication and division.
    """

    try:
        allowed_characters = "0123456789+-*/(). "

        # Check invalid characters
        if not all(char in allowed_characters for char in expression):
            return "Error: Invalid mathematical expression."

        # Perform calculation
        result = eval(expression, {"__builtins__": {}}, {})

        return result

    except ZeroDivisionError:
        return "Error: Cannot divide by zero."

    except Exception:
        return "Error: Invalid calculation."


def file_lookup(keyword):
    """
    Searches for a keyword inside sample text files.
    Returns matching lines.
    """

    import os

    folder_path = os.path.join(
        os.path.dirname(__file__),
        "sample_files"
    )

    results = []

    try:
        for filename in os.listdir(folder_path):

            file_path = os.path.join(folder_path, filename)

            if filename.endswith(".txt"):

                with open(file_path, "r", encoding="utf-8") as file:
                    for line in file:
                        if keyword.lower() in line.lower():
                            results.append(line.strip())

        if results:
            return "\n".join(results)

        return "No matching information found."

    except Exception as error:
        return f"File lookup error: {error}"
