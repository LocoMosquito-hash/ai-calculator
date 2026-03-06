import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory. If the file does not exist, it will be created. If the file already exists, its content will be overwritten.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.join(working_dir_abs, file_path)
    target_file = os.path.normpath(target_file)

    # print(f"wd: {working_dir_abs}\ntf: {target_file}")

    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    # print(f"valid: {valid_target_file}")
    
    if not valid_target_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    # Make sure that all parent directories of the file_path exist.
    # parent = target_file
    # while len(parent) > 0:
    #     parent = os.path.split(parent)[0]
    #     current_dir = os.path.split(parent)[1]
    parent_dir = os.path.dirname(target_file)
    if parent_dir:  # avoid "" for paths like "file.txt" in current dir
        os.makedirs(parent_dir, exist_ok=True)

    # Open the file at file_path in write mode ("w") and overwrite its contents with the content argument.
    exit_msg = f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    try:
        with open(target_file, "w") as f:
            f.write(content)
    except:
        exit_msg = f"Error: The file '{file_path}' could not be written to."

    return exit_msg
    
    

    
