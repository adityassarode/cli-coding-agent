import os
from config import working_directory
from config import MAXS_CHARS

def get_file_content(file_path: str) -> str:
    print(f"Calling get_file_content: {file_path}")
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if not os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir:
            return "Error: The specified file is not within the working directory."

    if not os.path.exists(abs_file_path):
            return f"Error: The specified file '{file_path}' does not exist."
        
    if not os.path.isfile(abs_file_path):
        return f"Error: The specified path '{file_path}' is not a valid file."
        
    
    result = ""
    try:
        with open(abs_file_path, 'r') as f:
            result = f.read(MAXS_CHARS + 1)
            if len(result) > MAXS_CHARS:
                result += f"\nError: The specified file '{file_path}' exceeds the maximum allowed size of {MAXS_CHARS} characters."
        return result

    except Exception as e:
            return f"Error: failed to read file '{file_path}': {e}"

schema_get_file_content = {
    "type": "function",
    "name": "get_file_content",
    "description": "Retrieves the content of a specified file.",
    "parameters": {
        "type": "object",
        "properties": {

            "file_path": {"type": "string", "description": "The path to the file to retrieve content from, relative to the working directory."},

        },
        "required": ["file_path"]
    },
}
  