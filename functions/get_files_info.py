import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    
        valid_target_dir = os.path.commonpath([
            working_dir_abs, target_dir
            ]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        is_dir = os.path.isdir(target_dir)
        if not is_dir:
            return f'Error: "{directory}" is not a directory'
        contents = []
    
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            direc = os.path.isdir(item_path)
            item_info = f"- {item}: file_size={size} bytes, is_dir={direc}"
            contents.append(item_info)

    except Exception as e:
        return f"Error: Something went wrong: {e}"
    
    return "\n".join(contents)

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