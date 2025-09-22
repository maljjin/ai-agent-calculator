import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_work = os.path.abspath(working_directory)
    joined_path = os.path.join(abs_work, file_path)
    abs_joined = os.path.abspath(joined_path)
    if abs_joined.startswith(abs_work) == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_joined):
        return f'Error: File "{file_path}" not found.'
    if file_path[-3:] != ".py":
        f'Error: "{file_path}" is not a Python file.'

    full_command = ["python3", abs_joined]
    if args != []:
        for arg in args:
            full_command.append(arg)
    try:
        result = subprocess.run(full_command, timeout = 30, stdout=subprocess.PIPE , stderr=subprocess.PIPE, text=True)
        if result == None:
            return f"No output produced."
        readable_output = f"STDOUT: {result.stdout} \n STDERR: {result.stderr}"
        if result.returncode != 0:
            return f"Process exited with code {result.returncode} \n {readable_output}"
        return readable_output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python file with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),

        },
        required=["file_path"],
    ),
)