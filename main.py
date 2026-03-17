from google import genai
import os
import sys
from dotenv import load_dotenv
from call_function import call_function
from functions.run_python_file import schema as run_python_file_schema
from functions.get_file_path import schema as get_files_info_schema
from functions.get_file_content import schema as get_file_content_schema
from functions.write_file import schema as write_file_schema
from google.genai import types

load_dotenv()


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

system_instruction = """
You are an AI coding assistant. Your task is to help users write, debug, and improve their code. 

Check Which Function To Use:
- get_files_info: Get information about files and directories
- get_file_content: Get the content of a file
- write_file: Write content to a file
- run_python_file: Run a Python file

Do not go outside working directory

You should be able to understand the user's requirements and provide appropriate solutions. 
"""

availible_functions = types.Tool(
    function_declarations=[
        get_files_info_schema,
        get_file_content_schema,
        write_file_schema,
        run_python_file_schema
    ]
)

max_loop = 10

def main():
    print("Welcome to AI First Agent! ")
    
    if len(sys.argv) < 2:
        print("Usage: python main.py <Question | Task>")
        sys.exit(1)
    
    verbose = False
    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        verbose = True
        
    prompt = sys.argv[1]
    
    conversation_history = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    
    for i in range(max_loop):
        response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=conversation_history,
        config=types.GenerateContentConfig(
                system_instruction=system_instruction, 
                tools=[availible_functions]
            )
        )
    
        if response is None or response.usage_metadata is None:
            print("Error: Response is malformed")
            return
        
        if response.candidates:
            for candidate in response.candidates:
                if candidate and candidate.content:
                    conversation_history.append(candidate.content)
                    continue
        
        if response.function_calls:
            for function_call in response.function_calls:
                # print(call_function(function_call , verbose))
                result = call_function(function_call , verbose)
                conversation_history.append(result)
        else:
            print(response.text)
            break
        
        if verbose:
            # print(response)
            print("================================")
            print(f"Prompt: {prompt}")
            print(f"Token Count: {response.usage_metadata.total_token_count}")
            print(f"Prompt Token Count: {response.usage_metadata.prompt_token_count}")
            print(f"Candidates Token Count: {response.usage_metadata.candidates_token_count}")
            print(f"Thoughts Token Count: {response.usage_metadata.thoughts_token_count}")
            print("================================")

if __name__ == "__main__":
    main()
    # print(get_files_info("../" , "."))
    # print(get_file_content("quiz", "quiz.py"))
    # print(write_file("quiz" , "text.txt", "Hello World"))
    # print(run_python_file("quiz", "quiz.py", ["a" , "b" , "c"]))