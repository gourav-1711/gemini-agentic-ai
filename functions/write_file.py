import os

from google.genai import types

def write_file(working_directory: str, file_path: str, content: str) -> str:
    if not os.path.exists(working_directory):
        return f'Error: Working directory "{working_directory}" does not exist'
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not abs_file_path.startswith(abs_working_dir):
        parent_dir = os.path.dirname(abs_file_path)
        try:
            os.makedirs(parent_dir, exist_ok=True)
        except Exception as e:
            return f'Error: Failed to create directory "{parent_dir}": {str(e)}'

    
    try:
        with open(abs_file_path, 'w') as f:
            f.write(content)
    except Exception as e:
        return f'Error: Failed to write file "{file_path}": {str(e)}'
    
    return f'Successfully wrote file "{file_path}" with {len(content)} characters'



schema = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file",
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
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file"
            )
        },
        required=["working_directory", "file_path", "content"]
    )
)