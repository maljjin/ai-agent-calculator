import os
from google.genai import types

max_characters = 10000

def get_file_content(working_directory, file_path):
    abs_work = os.path.abspath(working_directory)
    joined_path = os.path.join(abs_work, file_path)
    abs_joined = os.path.abspath(joined_path)
    if abs_joined.startswith(abs_work) == False:
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"
    if os.path.isfile(abs_joined) == False:
        return f"Error: File not found or is not a regular file: '{file_path}'"
    try: 
        with open(abs_joined, "r") as f:
            data = f.read()
            total_characters = len(data)
            if total_characters > max_characters:
                partial_content = data[:max_characters]
                results =  partial_content + "[...File '{file_path}' truncated at 10000 characters]"
                return results
            return data
    except Exception as e:
        print(f"Error: {e}")

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {max_characters} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)