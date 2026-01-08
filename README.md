# OpenAI GenAI Demo

A simple Python demo that uses the OpenAI API to generate AI-powered responses.

## What This Demo Does

This script sends a prompt to OpenAI's GPT-3.5-turbo model asking it to explain photosynthesis in simple terms, and prints the AI-generated response.

## Prerequisites

- Python 3.7 or higher
- An OpenAI API key (get one at https://platform.openai.com/api-keys)

## Setup Instructions

### 1. Clone or Download This Repository

Navigate to your desired directory and download the project files.

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 4. Install Required Packages

```powershell
pip install openai
```

### 5. Add Your OpenAI API Key

Create a file named `api_key.txt` in the project root directory and paste your OpenAI API key into it:

```
sk-proj-your-api-key-here
```

**Important:** The `api_key.txt` file is already included in `.gitignore` to prevent accidentally committing your API key to version control.

### 6. Run the Demo

```powershell
python GenAI_demo.py
```

You should see an AI-generated explanation of photosynthesis printed to the console.

## Customizing the Demo

To ask the AI a different question, edit the `GenAI_demo.py` file and change the user message:

```python
{"role": "user", "content": "Your question here"}
```

You can also change the model, adjust parameters, or modify the system message to change the AI's behavior.

## Files

- `GenAI_demo.py` - Main Python script
- `api_key.txt` - Your OpenAI API key (you need to create this)
- `.gitignore` - Prevents sensitive files from being committed
- `README.md` - This file

## Troubleshooting

**Error: "No module named 'openai'"**
- Make sure you activated the virtual environment and ran `pip install openai`

**Error: "Incorrect API key provided"**
- Double-check that your API key in `api_key.txt` is correct and has no extra spaces or newlines

**Error: "You exceeded your current quota"**
- Your OpenAI account may need to add credits or billing information

## Learn More

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OpenAI Python Library](https://github.com/openai/openai-python)
