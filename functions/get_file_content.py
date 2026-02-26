from config import MAX_CHARS
import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        valid_target_file = os.path.commonpath([
            working_dir_abs, target_file
            ]) == working_dir_abs        
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        file_true = os.path.isfile(target_file)
        if not file_true:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'


        return file_content_string
    except Exception as e:
        return f"Error: Something went wrong: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Access contents of a specified file, will return error strings if designated object is not a file, will display the contents of the file as a text string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file within its directory",
            ),
        },
        required=["file_path"],
    ),
)