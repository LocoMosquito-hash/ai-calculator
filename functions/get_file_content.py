import os
from config import MAX_CHARS
from google.genai import types


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specified file relative to the working directory, with a maximum character limit to prevent excessive output. Returns a truncated version of the file content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)



def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.join(working_dir_abs, file_path)
    target_file = os.path.normpath(target_file)

    # print(f"wd: {working_dir_abs}\ntf: {target_file}")

    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    # print(f"valid: {valid_target_file}")
    
    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    
    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except FileNotFoundError:
        file_content_string = f"Error: The file '{file_path}' was not found."
        # return
    except PermissionError:
        file_content_string = f"Error: You do not have permission to access the file '{file_path}'."
        # return
    except Exception as e:
        file_content_string = f"Error: An unexpected error occurred: {e}"
        # return
    
    return file_content_string