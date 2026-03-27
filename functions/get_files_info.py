import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        absolute_path_working_directory = os.path.abspath(working_directory)
        directory_path = os.path.normpath(os.path.join(absolute_path_working_directory, directory))
        is_valid_target_dir = os.path.commonpath([absolute_path_working_directory, directory_path]) == absolute_path_working_directory
        if not is_valid_target_dir:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(directory_path):
            return (f'Error: "{directory}" is not a directory')
        information = []
        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            try:
                size = os.path.getsize(item_path)
            except Exception as e:
                return f"Error: {e}"
            is_dir = os.path.isdir(item_path)
            information.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(information)
    except Exception as e:
        return f"Error: {e}"

# Information for LLM - Calling this function
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

