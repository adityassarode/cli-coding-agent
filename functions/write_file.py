

import os
from config import working_directory



def write_file(file_path: str, content: str) -> str:
    print(f"Calling write_file: {file_path}")
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))


    if not os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir:
            return "Error: The specified file is not within the working directory."
    
    if os.path.isdir(abs_file_path):
        return f"Error: The specified path '{file_path}' is a directory, not a valid file."
        
    
    crete_dir = os.path.dirname(abs_file_path)
    if not os.path.exists(crete_dir):
        os.makedirs(crete_dir)
    try:
        with open(abs_file_path, 'w') as f:
            f.write(content)

        return f"File '{file_path}' updated successfully."
    except Exception as e:
            return f"Error: failed to write file '{file_path}': {e}"

schema_write_file = {
    "type": "function",
    "name": "write_file",
    "description": "Writes content to a specified file.",
    "parameters": {
        "type": "object",
        "properties": {

            "file_path": {"type": "string", "description": "The path to the file to write content to, relative to the working directory."},
            "content": {"type": "string", "description": "The content to write to the file."},

        },
        "required": ["file_path", "content"]
    },
}
  