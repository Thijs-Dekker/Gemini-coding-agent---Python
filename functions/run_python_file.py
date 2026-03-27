from google.genai import types
import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path_working_directory = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(absolute_path_working_directory, file_path))
        is_valid_target_path = os.path.commonpath([absolute_path_working_directory, absolute_file_path]) == absolute_path_working_directory
        if not is_valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", absolute_file_path]
        if args is not None:
            command.extend(args)
        subprocess_result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        subprocess_output = ""
        if subprocess_result.returncode != 0:
            subprocess_output += f"Process exited with code {subprocess_result.returncode}"
        if len(subprocess_result.stdout) == 0 and len(subprocess_result.stderr) == 0:
            subprocess_output += "No output produced"
        else:
            subprocess_output += f"STDOUT: {subprocess_result.stdout} STDERR: {subprocess_result.stderr}"
        return subprocess_output
    except Exception as e:
        return f"Error: executing Python file: {e}"        

# Information for LLM - Calling this function
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs Python files in a specified directory relative to the working directory, providing output such as STDOUT and STDERR",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to point to the file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments to pass into the Python script"
            )
        },
        required=["file_path"],
    ),
)