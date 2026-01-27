import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):

    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    valid_target_dir = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir     
    file_is_dir = os.path.isdir(abs_file_path)

    try:
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if args:
            command.extend(args)

        import subprocess

        result = subprocess.run(
                command,
                cwd=abs_working_dir,   # run inside the working directory
                capture_output=True,   # capture stdout and stderr
                text=True,             # decode bytes to strings
                timeout=30             # 30-second timeout
                )

        parts = []

        # non-zero return code
        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")
        # check for no output
        if not result.stdout and not result.stderr:
            parts.append("No output produced")
        else:
            if result.stdout:
                parts.append("STDOUT:" + result.stdout)
            if result.stderr:
                parts.append("STDERR:" + result.stderr)

        output = "\n".join(parts)
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"
