friendly reminder to make the function description and parameter description in the schema as clear as possible since the model will look at that and NOT the syntax of the function itself to determine if it should run it.


# Code Explanation

```
<!-- gets absolute path of working directory -->
working_directory_abs = os.path.abspath(working_directory)

<!-- joins the absolute working directory with intended directory and then normalizes it -->
target_dir = os.path.normpath(os.path.join(working_directory_abs, directory))

<!-- check if target directory is within working directory -->
if os.path.commonpath([working_directory_abs, target_dir]) != working_directory_abs:
    return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
```
