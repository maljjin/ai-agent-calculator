import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_work = os.path.abspath(working_directory)
    file_path = os.path.join(abs_work, directory)
    abs_joined = os.path.abspath(file_path)
    if abs_joined.startswith(abs_work) == False:
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"
    if os.path.isdir(abs_joined) == False:
        return f"Error: '{directory}' is not a directory"
    dir_content = os.listdir(abs_joined)
    try : 
        content_details = ""
        for element in dir_content:
            abs_element = os.path.join(abs_joined, element)
            size = os.path.getsize(abs_element)
            is_file = not os.path.isfile(abs_element)
            if content_details == "":
                element_text = f"- {element}: file_size={size} bytes, is_dir={is_file}"
            else:
                element_text = f"\n- {element}: file_size={size} bytes, is_dir={is_file}"
            content_details = content_details + element_text
        return content_details
    except Exception as e:
        print(f"Error: {e}")


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
    
