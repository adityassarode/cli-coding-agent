import os
from config import working_directory

def delete_path(path: str) -> str:
    print(f"Calling delete_path: {path}")
    abs_working_dir = os.path.abspath(working_directory)
    abs_path = os.path.abspath(os.path.join(abs_working_dir,path))

    if not os.path.commonpath([abs_working_dir, abs_path]) == abs_working_dir:
            return "Error: The specified file or directory is not within the working directory."
    
    if not os.path.exists(abs_path):
        return f"Error: The specified file or directory '{path}' does not exist."
    
    

    try:
        if os.path.isdir(abs_path):
            os.rmdir(abs_path)
            return f"Directory '{path}' deleted successfully"
        else:
            os.remove(abs_path)
            return f"File '{path}' deleted successfully"
    except Exception as e:
        return f"Error: failed to delete file or directory'{path}': {e}"


schema_delete_path = {
    "type": "function",
    "name": "delete_path",
    "description": "Deletes a specified file or directory.",
    "parameters": {
        "type": "object",
        "properties": {

            "path": {"type": "string", "description": "The path to the file or directory to delete, relative to the working directory."},

        },
        "required": ["path"]
    },
}
  

        
    


        
