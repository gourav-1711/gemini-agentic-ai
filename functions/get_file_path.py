import os

from google.genai import types

def get_files_info(working_directory, directory=None):
    
    if not os.path.exists(working_directory):
        return f'Error: "{working_directory}" Is not in working directory'
    
    cwd = os.getcwd()
    abs_working_dir = os.path.abspath(working_directory)
    
    # TODO: Fix This Issue
    # if os.path.commonpath([cwd, working_directory]) != cwd:
    #     return f'Error: "{working_directory}" is outside the current working directory'
    
    
    if directory is None:
        abs_directory = abs_working_dir
    else:
        abs_directory = os.path.abspath(os.path.join(working_directory, directory))

    if not abs_directory.startswith(abs_working_dir):
        return f'Error: "{directory}" is not in working directory'
        
    final_response = ""
    contents = os.listdir(abs_directory)
    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"
        
    return final_response


schema = types.FunctionDeclaration(
    name="get_files_info",
    description="Get the list of files and directories in a specified directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory where the file is located"
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The path to the directory relative to the working directory"
            )
        },
        required=["working_directory"]
    )
)