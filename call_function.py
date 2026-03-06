from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from google.genai import types

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
)

def call_function(function_call, verbose=False):
    function_name = function_call.name or ""

    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    function_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if not function_name in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )        
        
    args = dict(function_call.args) if function_call.args else {}

    # Set "working_directory" to "./calculator" in the args dictionary.
    args["working_directory"] = "calculator"
    function_result = function_map[function_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )




    # if function_name == "get_files_info":
    #     from functions.get_files_info import get_files_info
    #     result = get_files_info(working_directory="calculator", **arguments)
    # elif function_name == "get_file_content":
    #     from functions.get_file_content import get_file_content
    #     result = get_file_content(working_directory="calculator", **arguments)
    # elif function_name == "run_python_file":
    #     from functions.run_python_file import run_python_file
    #     result = run_python_file(working_directory="calculator", **arguments)
    # elif function_name == "write_file":
    #     from functions.write_file import write_file
    #     result = write_file(working_directory="calculator", **arguments)
    # else:
    #     result = f"Error: Function '{function_name}' is not recognized."

    # if verbose:
    #     print(f"Function call result: {result}")
    
    # return result