import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        valid_target_file = os.path.commonpath([
            working_dir_abs, target_file
            ]) == working_dir_abs        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        file_true = os.path.isfile(target_file)
        if not file_true:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not str(file_path).endswith(".py"):
             return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args != None:
             command.extend(args)

        result = subprocess.run(
             command,
             cwd = working_dir_abs,
             capture_output=True,
             text=True,
             timeout=30
        )
        
        output_parts = []

        if result.returncode != 0:
             output_parts.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result. stderr:
             output_parts.append("No output produced")
        if result.stdout:
             output_parts.append(f"STDOUT: \n{result.stdout}")
        if result.stderr:
             output_parts.append(f"STDERR: \n{result.stderr}")
        
        final_string = "\n".join(output_parts)

        return final_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="executes another specified python file with given arguments(args)(defaults to args=None)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file within its directory",   
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="arguments to pass into target file functions"
            )
        },
        required=["file_path"]
    ),
)