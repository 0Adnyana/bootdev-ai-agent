import os

from google.genai import types

def write_file(working_directory, file_path, content):
  try:
      working_directory_abs = os.path.abspath(working_directory)

      target_file = os.path.normpath(os.path.join(working_directory_abs, file_path)) 

      if os.path.commonpath([working_directory_abs, target_file]) != working_directory_abs:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

      if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

      os.makedirs(os.path.dirname(target_file), exist_ok=True)
      
      with open(target_file, "w") as f:
        f.write(content)
      
      return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

  except Exception as err:
      return f"Error: {err}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites specified file relative to the working directory (or creates file, if specified file doesn't exist) with the specified content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Required. Path to the specified file that will be written, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Required. String to write on the specified file.",
            ),
        },
        required=["file_path", "content"]
    ),
)