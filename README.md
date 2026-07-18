# Prompt Engineering with Google Gemini API

## Overview

This project demonstrates how to use the **Google Gemini API** with Python.

The program accepts a question from the user, creates a well-structured prompt, sends it to the Gemini API, and displays the AI-generated response in the terminal.

The API key is securely loaded from an environment variable instead of being hardcoded.

---

## Features

- Accepts user input from the terminal.
- Builds a structured prompt automatically.
- Uses the Google Gemini API.
- Prints beginner-friendly explanations.
- Handles empty input.
- Handles API errors gracefully.
- Uses environment variables for API key security.

---

## Technologies Used

- Python 3
- Google Gemini API
- google-genai Python SDK

---

## Project Structure

```
Prompt-Engineering-API/
│
├── haha.py
├── README.md
└── requirements.txt
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/prompt-engineering-api.git
cd prompt-engineering-api
```

---

### 2. Install the required package

```bash
pip install -r requirements.txt
```

---

### 3. Set your Gemini API Key

#### Linux / macOS

```bash
export GEMINI_API_KEY="your_api_key_here"
```

#### Windows (Command Prompt)

```cmd
set GEMINI_API_KEY=your_api_key_here
```

#### Windows (PowerShell)

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

---

## Running the Program

Run the following command:

```bash
python3 haha.py
```

Example:

```
Enter your question:
What is Python?
```

The program sends the prompt to Gemini and displays the AI-generated explanation.

---

## How It Works

1. Reads the Gemini API key from an environment variable.
2. Accepts a question from the user.
3. Creates a structured prompt.
4. Sends the prompt to the Gemini API.
5. Receives the response.
6. Displays the formatted answer.

---

## Example Prompt Sent to Gemini

```
You are an expert Python teacher.

Explain the following topic in simple words with a beginner-friendly example.

Topic: Variables

Structure your answer as:
1. Simple explanation
2. Short code example
3. One key takeaway
```

---

## Error Handling

The program handles:

- Missing API key
- Empty user input
- API request failures
- Missing response text

---

## Requirements

See `requirements.txt`

```
google-genai
```

---

## Learning Outcomes

By completing this project, you will learn:

- What an API is
- What an API Key is
- Prompt Engineering
- Calling Large Language Models (LLMs)
- Using the Google Gemini API
- Basic API error handling
- Secure API key management using environment variables

---

## Author

Created as part of the **VertexMind Prompt Engineering & APIs Mission**
