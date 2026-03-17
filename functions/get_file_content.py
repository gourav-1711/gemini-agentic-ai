import os

from google.genai import types

max_chars = 1000

def get_file_content(working_directory , file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in working directory'
    
    if not os.path.exists(abs_file_path):
        return f'Error: "{file_path}" does not exist'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    
    file_content = ""
    try:
        with open(abs_file_path, 'r') as f:
            file_content = f.read(max_chars)
    except Exception as e:
        return f'Error: Failed to read file "{file_path}": {str(e)}'
    
    if len(file_content) == max_chars:
        file_content += "\n... (content truncated due to size limit)"
    
    return file_content


schema = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a file",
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
            )
        },
        required=["working_directory", "file_path"]
    )
)