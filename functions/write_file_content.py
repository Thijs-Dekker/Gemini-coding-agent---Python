import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        absolute_path_working_directory = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(absolute_path_working_directory, file_path))
        is_valid_target_path = os.path.commonpath([absolute_path_working_directory, absolute_file_path]) == absolute_path_working_directory
        if not is_valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(absolute_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        target_directory = os.path.dirname(absolute_file_path)
        os.makedirs(target_directory, exist_ok=True)
        with open(absolute_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
# Information for LLM - Calling this function
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to files, overwriting any existing content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to point to the file, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file"
            )
        },
        required=["file_path", "content"],
    ),
)