# Project--- AI Agent with Tool Calling

## 1. Project Introduction

This project, AI Agent with Tool Calling, demonstrates how an AI Agent can understand user instructions, select appropriate tools then execute particular tasks, and generate meaningful responses.

The application is designed with Python and Google Gemini API.It uses Gemini model to understand user prompts and then decide what tools should be selected to perform the requested task.

This project includes mainly two tools Calculator and File Lookup. The Calculator tool used for performing mathematical operations like addition, subtraction, multiplication and division. The FileLookup tool used to perform operations like searches matching keyword and retrive related information from the file stored in the project.

When user ask a question, Gemini determines wheather to call any available tools or answer the query directly. If the tool is required then the application execute the tool and send to Gemini and then Gemini generates the final response to the user.


## 2. Project Objectives

- Understand the basic concept of AI Agents.
- Implement tool calling using the Gemini API.
- Create and integrate at least two external tools.
- Enable automatic tool selection based on user queries.
- Handle invalid inputs and tool execution errors.
- Generate meaningful responses using tool results.

## 3. Features

- Gemini API integration.
- Automatic tool selection.
- Calculator for mathematical operations.
- File Lookup for searching text files.
- Direct responses for general questions.
- Error handling for division by zero.
- Handling of unavailable search information.
- Multiple tool-calling rounds with a maximum step limit.

## 4. Technologies Used

- Python 3.14
- Google Gemini API
- JSON
- Python urllib module
- Python os module
- python-dotenv
- VS Code

## 5. Project Structure

```text
Set2_AI_Agent/
│
├── agent.py
├── tools.py
├── test_calculator.py
├── test_file_lookup.py
├── README.md
│
└── sample_files/
    └── notes.txt
```

## 6. Tools Implemented

### A. Calculator Tool

The Calculator Tool performs basic mathematical calculations.

Supported operations:
- Addition
- Subtraction
- Multiplication
- Division

It also handles division-by-zero errors and invalid mathematical expressions.

Example:

Input: 250 * 40

Output: 10000

### B. File Lookup Tool

The File Lookup Tool searches for keywords inside text files stored in the sample_files folder.

It performs case-insensitive searches and returns matching lines.

Example:

Keyword: Machine Learning

Output: Matching information about Machine Learning from notes.txt.

If no matching information is found, the tool returns an appropriate message.

## 7. How the AI Agent Works

1. The user enters a question.
2. Gemini understands the user's request.
3. Gemini decides whether a tool is required.
4. The application executes the selected tool.
5. The tool returns its result.
6. The result is sent back to Gemini.
7. Gemini generates the final response.

If no tool is required, Gemini directly generates an answer.

## 8. API Configuration

The project uses the Gemini API key stored in the root project's `.env` file.

Example:

```text
GEMINI_API_KEY=my_api_key_here
```
`Can't share my GEMINI_API_KEY due to Security reasons. Please generate your OWN GEMINI_API_KEY from Google AI Studio and add it to your .env file`

## 9. How to Run the Project

Firstly, activate the existing virtual environment.

Install the required dependency if it is not already installed:

```bash
pip install python-dotenv
```

Run the AI Agent from the main project folder:

```bash
python Set2_AI_Agent/agent.py
```

Enter any question when prompted.

## 10. Sample Executions

### Example 1: Calculator Tool

User Input:

Calculate 250 multiplied by 40.

Tool Selected: calculator

Tool Result: 10000

Final Response: 250 multiplied by 40 is 10000.

### Example 2: File Lookup Tool

User Input:

Find information about Machine Learning in my notes.

Tool Selected: file_lookup

Tool Result: Matching information about Machine Learning.

Final Response: The notes explain that Machine Learning is a subset of Artificial Intelligence that allows computers to learn from data.

### Example 3: General Question

User Input:

What is Artificial Intelligence?

Tool Selected: No tool required.

Final Response: Gemini directly explains Artificial Intelligence.

### Example 4: Division by Zero

User Input:

Use the calculator tool to calculate 45 divided by 0.

Tool Result: Error: Cannot divide by zero.

Expected Behaviour: The Agent handles the error and provides an explanation without crashing.

### Example 5: Information Not Found

User Input:

Search for JavaScript in my notes.

Tool Selected: file_lookup

Tool Result: No matching information found.

Expected Behaviour: The Agent informs the user that the requested information is unavailable in the notes.

## 11. Error Handling

The application includes error handling for:

- Division by zero.
- Invalid mathematical expressions.
- Missing search information.
- API errors.
- Unexpected exceptions.
- Maximum tool-calling step limit.

These mechanisms help prevent common failures and improve application reliability.

## 12. Conclusion

The AI Agent with Tool Calling project successfully demonstrates how a Large Language Model can interact with external tools to perform different tasks.

By integrating the Google Gemini API with Python, the application can understand user queries, select suitable tools, execute their functions, and generate responses based on the returned results.

The project implements two important tools: a Calculator Tool for mathematical operations and a File Lookup Tool for retrieving information from text files. It also demonstrates how an AI Agent can answer general questions without calling any external tool.

Through this project, we learned about AI Agent architecture, function declarations, automatic tool selection, function execution, API communication, and error handling.

Overall, this project demonstrates how tool calling makes AI applications more useful by allowing language models to interact with external functions and perform practical tasks.