import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the working directory with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.join(working_dir_abs, file_path)
    target_file = os.path.normpath(target_file)
    absolute_file_path = os.path.abspath(target_file)

    # print(f"wd: {working_dir_abs}\ntf: {target_file}")

    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    # print(f"valid: {valid_target_file}")
    
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if os.path.splitext(target_file)[1] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    
    command = ["python", absolute_file_path]
    
    if args:
        command.extend(args)
    
    try:    
        completed_process = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)

        output_list = []
        if completed_process.returncode != 0:
            output_list.append(f"Process exited with code {completed_process.returncode}")
        if len(completed_process.stderr + completed_process.stdout) == 0:
            output_list.append("No output produced")
        else:
            output_list.append(f"STDOUT: {completed_process.stdout}")
            output_list.append(f"STDERR: {completed_process.stderr}")

    except Exception as e:
        return f"Error: executing Python file: {e}"

    
    return "\n".join(output_list)


    



