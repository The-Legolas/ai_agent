from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists the content within a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "list_content": types.Schema(
            type=types.Type.STRING,
            description="lists the content of the specified file",)
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified Python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path to the Python file to be executed.",)
        },
    ),
)

schema_write_file = types.FunctionDeclaration(
    name="write_file_content",
    description="Writes inside a specific file and if the given file does not exist it also creates the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path to the file where content will be written.",),
            "contents": types.Schema(
            type=types.Type.STRING,
            description="What is supposed to be written within the given file.",)
        },
    ),
)
