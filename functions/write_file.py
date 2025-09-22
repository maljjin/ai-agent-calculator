import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_work = os.path.abspath(working_directory)
    joined_path = os.path.join(abs_work, file_path)
    abs_joined = os.path.abspath(joined_path)
    if abs_joined.startswith(abs_work) == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        with open(abs_joined, 'w') as fp:
            fp.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
        

    except Exception as e:
        print(f"Error: {e}")

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "content" : types.Schema(
                type=types.Type.STRING,
                description="The content written to the file. If none is provide, write 'no content'."
            )
        },
        required=["file_path", "content"],
    ),
)