import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
  try:
      working_directory_abs = os.path.abspath(working_directory)

      target_file = os.path.normpath(os.path.join(working_directory_abs, file_path)) 

      if os.path.commonpath([working_directory_abs, target_file]) != working_directory_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

      if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

      if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

      command = ["python", target_file]
      if args is not None:
        command.extend(args)

      process = subprocess.run(command, capture_output=True, text=True, timeout=30)

      output_parts = []
      if process.returncode != 0:
        output_parts.append(f"Process exited with code {process.returncode}")
      if not process.stdout and not process.stderr:
        output_parts.append(f"No output produced")
      else:
        if process.stdout:
          output_parts.append(f"STDOUT: {process.stdout}")
        if process.stderr:
          output_parts.append(f"STDERR: {process.stderr}")
      
      return "\n".join(output_parts)

  except Exception as err:
      return f"Error: executing Python file: {err}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file relative to the working directory. Takes optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Required. Path to the specified python (.py) file to run, relative to the working directory.",
            ),
            "args": types.Schema(
              type=types.Type.ARRAY,
              description="Optional. Extra arguments to run on the python file.",
              items=types.Schema(
                type=types.Type.STRING
              )
            )
        },
        required=["file_path"]
    ),
)