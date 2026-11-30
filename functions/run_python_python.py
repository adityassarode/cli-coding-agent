import os

import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    
    if not os.path.exists(abs_file_path):
        return f"Error: The specified file '{file_path}' does not exist."
            
    if not os.path.isfile(abs_file_path):
        return f"Error: The specified path '{file_path}' is not a valid file."
            
    if not os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir:
        return "Error: The specified file is not within the working directory."

    cmd = ["python", abs_file_path] 
    if args:
        cmd.extend(args)
    result = subprocess.run(
        cmd,
        cwd=abs_working_dir,
        timeout=30,
        capture_output=True,
        text=True
    )

    output = ""
    if result.returncode != 0:
        output += f"Process exited with code {result.returncode}\n"

    if not result.stdout and not result.stderr:
        output += "No output produced\n"
    else:
        if result.stdout:
            output += f"STDOUT: {result.stdout}"

        if result.stderr:
            output += f"STDERR: {result.stderr}"
    return output


    