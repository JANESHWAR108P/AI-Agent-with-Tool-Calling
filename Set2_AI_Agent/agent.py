
import os
import json
import urllib.request
import urllib.error

from dotenv import load_dotenv
from tools import calculator, file_lookup

# Load API key from root .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.1-flash-lite"


# Define available tools for Gemini
TOOL_DECLARATIONS = [
    {
        "name": "calculator",
        "description": "Use this tool to perform mathematical calculations.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "expression": {
                    "type": "STRING",
                    "description": "Mathematical expression, for example 25 * 4"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "file_lookup",
        "description": "Search for information inside sample text files.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "keyword": {
                    "type": "STRING",
                    "description": "Keyword to search inside text files."
                }
            },
            "required": ["keyword"]
        }
    }
]


# Send request to Gemini
def send_to_gemini(contents):

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent"
    )

    payload = {
        "contents": contents,
        "tools": [
            {
                "functionDeclarations": TOOL_DECLARATIONS
            }
        ]
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        print("API Error:", error.code)
        print(error.read().decode("utf-8"))
        return None

    except Exception as error:
        print("Unexpected Error:", error)
        return None


# Main AI Agent
def run_agent(user_prompt):

    contents = [
        {
            "role": "user",
            "parts": [
                {"text": user_prompt}
            ]
        }
    ]

    # Allow multiple tool-calling rounds
    for step in range(5):

        result = send_to_gemini(contents)

        if result is None:
            return

        candidate = result["candidates"][0]
        model_content = candidate["content"]
        parts = model_content.get("parts", [])

        # Check whether Gemini requested a tool
        function_calls = [
            part["functionCall"]
            for part in parts
            if "functionCall" in part
        ]

        # If no tool is requested, display final answer
        if not function_calls:

            answer = ""

            for part in parts:
                if "text" in part:
                    answer += part["text"]

            print("\nAI Agent Response:")
            print(answer)
            return

        # Save Gemini's tool request
        contents.append(model_content)

        function_responses = []

        # Execute requested tools
        for function_call in function_calls:

            tool_name = function_call["name"]
            arguments = function_call.get("args", {})

            print("\nTool Selected:", tool_name)

            if tool_name == "calculator":

                tool_result = calculator(
                    arguments.get("expression", "")
                )

            elif tool_name == "file_lookup":

                tool_result = file_lookup(
                    arguments.get("keyword", "")
                )

            else:
                tool_result = "Unknown tool requested."

            print("Tool Result:", tool_result)

            function_responses.append(
                {
                    "functionResponse": {
                        "name": tool_name,
                        "response": {
                            "result": str(tool_result)
                        }
                    }
                }
            )

        # Send tool results back to Gemini
        contents.append(
            {
                "role": "user",
                "parts": function_responses
            }
        )

    print("Agent stopped: Maximum tool-calling steps reached.")


# Start application
print("===== AI AGENT WITH TOOL CALLING =====")

if not API_KEY:
    print("API key not found! Check your root .env file.")

else:
    user_prompt = input("\nAsk your AI Agent: ")

    if user_prompt.strip():
        run_agent(user_prompt)
    else:
        print("Please enter a valid question.")
