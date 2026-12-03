# CLI Coding Agent

A CLI coding agent built in Python using the Google GenAI SDK (google-genai). Give it a working directory and tell it what you want to do. It can explore your project, read and edit code, create or delete files and folders, and run Python scripts.

## Features

The agent uses five tools:

- **get_file_info:** Explore files and folders.
- **get_file_content:** Read file contents.
- **write_file:** Create new files or edit existing ones.
- **run_python_file:** Run Python files and check their output.
- **delete_path:** Delete files or directories.

## Requirements

- Python 3.12+
- Google Gemini API key
- [uv](https://docs.astral.sh/uv/)

## Installation

**1. Install uv**

On Linux or macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Check installation:

```bash
uv --version
```

**2. Clone the project**

```bash
git clone https://github.com/adityassarode/python-ai-agent.git
cd python-ai-agent
```

**3. Create a virtual environment**

```bash
uv venv
```

**4. Install dependencies**

```bash
uv add google-genai python-dotenv
```

**5. Set up your API key**

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

## Configure Working Directory

Open `config.py` and set the directory where you want the agent to work.

I've included a `calculator` folder so you can test the agent without creating your own project.

## Run the Agent

Use `uv run` followed by your instruction:

```bash
uv run main.py "your instruction here"
```

Here are a few things you can try:

**Explore a project**
```bash
uv run main.py "Explore the project and explain its structure"
```

**Find and fix bugs**
```bash
uv run main.py "Find bugs in the calculator project and fix them"
```

**Read a file**
```bash
uv run main.py "Read calculator.py and explain how it works"
```

**Create a file**
```bash
uv run main.py "Create a Python file that calculates factorial"
```

**Run a Python program**
```bash
uv run main.py "Run main.py and tell me its output"
```

**Delete a file**
```bash
uv run main.py "Delete the test.txt file"
```

**Delete a directory**
```bash
uv run main.py "Delete the old_directory folder"
```

The agent will decide which tools to use based on your instruction and return the result.

## Troubleshooting

**1. Gemini API key error**

Make sure your `.env` file exists in the project directory and contains a valid API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**2. Module not found**

Install the project dependencies:

```bash
uv sync
```

**3. File or directory not found**

Check that the path exists inside the working directory configured in `config.py`.

**4. Permission denied**

Make sure the agent has permission to read, write, execute, or delete the requested files.
