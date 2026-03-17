from functions.run_python_file import run_python_file
from functions.get_file_path import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from google.genai import types

def call_function(function_call , verbose=False):
    if verbose:
        print(f"Function call: {function_call}")
    
    # Extract function name and arguments
    function_name = function_call.name
    function_args = function_call.args
    
    result = ""
    
    # Call the appropriate function based on name
    if function_name == "run_python_file":
        result = run_python_file(**function_args)
    elif function_name == "get_files_info":
        result = get_files_info(**function_args)
    elif function_name == "get_file_content":
        result = get_file_content(**function_args)
    elif function_name == "write_file":
        result = write_file(**function_args)
    
    if result == "":
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, 
            response={"Error": f"{function_name} Unexpected error occurred"}
        )])
    else:
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, 
            response={"result": result}
        )])