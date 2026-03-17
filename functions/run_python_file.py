import os
import subprocess
import sys

from google.genai import types

def run_python_file(working_directory: str, file_path: str , args: list[str] = []) -> str:
    if not os.path.exists(working_directory):
        return f'Error: Working directory "{working_directory}" does not exist'
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: File path "{file_path}" is outside working directory "{working_directory}"'
    
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" does not exist'
    
    if not abs_file_path.endswith('.py'):
        return f'Error: File "{file_path}" is not a Python file'
    
    try:
        result = subprocess.run([sys.executable, abs_file_path, *args],
                                timeout=30,
                                cwd=working_directory,
                                capture_output=True,
                                stdin=subprocess.PIPE,
                                text=True)
        final_result = f"""
        STDOUT:{result.stdout}
        STDERR:{result.stderr}
        """
    
        if not result.stdout and not result.stderr:
            final_result += "\nNo output produced by the program"
            
        if result.returncode != 0:
            final_result += f"\nProcess exited with code: {result.returncode}"
            
        return final_result
    except Exception as e:
        return f'Error: Failed to execute file "{file_path}": {str(e)}'
    
    
    
schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory where the file is located"
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="The arguments to pass to the file"
            )
        },
        required=["working_directory", "file_path"]
    )
)
