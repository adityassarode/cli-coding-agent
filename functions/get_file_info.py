import os

def get_file_info(working_directory: str, directory: str = ".") -> str:
    abs_working_dir = os.path.abspath(working_directory)

    if directory == None or directory == "":
        abs_directory = abs_working_dir
    else:
        abs_directory = os.path.abspath(os.path.join(abs_working_dir, directory))

    if not os.path.exists(abs_directory):
        return f"Error: The specified directory '{directory}' does not exist."
    
    if not os.path.isdir(abs_directory):
        return f"Error: The specified  directory '{directory}' is not a valid directory."
    
    if not os.path.commonpath([abs_working_dir, abs_directory]) == abs_working_dir:
        return "Error: The specified directory is not within the working directory."

    try:
        file_info = []
        contents = os.listdir(abs_directory)
        for content in contents:
            file_path = os.path.join(abs_directory, content)
            file_size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            file_info.append(f"- {content}: file_size={file_size} bytes, is_dir={is_dir}")
        print(f"File information for directory '{directory}':")
        return "\n".join(file_info)
    except Exception as e:
        return f"Error: {e}"
        
            



    