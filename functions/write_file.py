

import os




def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))


        
    if os.path.isdir(abs_file_path):
        return f"Error: The specified path '{file_path}' is a directory, not a valid file."
        
    if not os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir:
        return "Error: The specified file is not within the working directory."
    crete_dir = os.path.dirname(abs_file_path)
    if not os.path.exists(crete_dir):
        os.makedirs(crete_dir)
    with open(abs_file_path, 'w') as f:
        f.write(content)

    return f"File '{file_path}' updated successfully."