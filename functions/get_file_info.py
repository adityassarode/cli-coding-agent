import os
from google import genai
from config import working_directory

def get_file_info(directory: str = ".") -> str:
    print(f"Calling get_file_info: {directory}")
    abs_working_dir = os.path.abspath(working_directory)

    if directory == None or directory == "":
        abs_directory = abs_working_dir
    else:
        abs_directory = os.path.abspath(os.path.join(abs_working_dir, directory))

    if not os.path.commonpath([abs_working_dir, abs_directory]) == abs_working_dir:
            return "Error: The specified directory is not within the working directory."


    if not os.path.exists(abs_directory):
        return f"Error: The specified directory '{directory}' does not exist."
    
    if not os.path.isdir(abs_directory):
        return f"Error: The specified  directory '{directory}' is not a valid directory."
    
    

    try:
        file_info = []
        contents = os.listdir(abs_directory)
        for content in contents:
            file_path = os.path.join(abs_directory, content)
            file_size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            file_info.append(f"- {content}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(file_info)
    except Exception as e:
            return f"Error: failed to get file info '{directory}': {e}"



schema_get_file_info = {
    "type": "function",
    "name": "get_file_info",
    "description": "Retrieves information about the files in a specified directory.",
    "parameters": {
        "type": "object",
        "properties": {

            "directory": {"type": "string", "description": "The directory path to retrieve file information from, relative to the working directory. Use '.' for the working directory itself."},
            
        },
        "required": ["directory"]
    },
}
            



    