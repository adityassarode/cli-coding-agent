import os

from config import MAXS_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if not os.path.exists(abs_file_path):
            return f"Error: The specified file '{file_path}' does not exist."
        
    if not os.path.isfile(abs_file_path):
        return f"Error: The specified path '{file_path}' is not a valid file."
        
    if not os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir:
        return "Error: The specified file is not within the working directory."
    result = ""
    with open(abs_file_path, 'r') as f:
        result = f.read(MAXS_CHARS + 1)
        if len(result) > MAXS_CHARS:
            result += f"\nError: The specified file '{file_path}' exceeds the maximum allowed size of {MAXS_CHARS} characters."
    return result