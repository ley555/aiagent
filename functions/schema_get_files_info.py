schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the full content of a specified file relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory."
                }
            },
         }
    }
}

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file relative to the working directory and returns its standard output, standard error, and exit code.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory."
                },
                "args": {                                 # 👈 可选的数组参数
                    "type": "array",
                    "items": {
                        "type": "string"                  # 👈 数组元素是 string
                    },
                    "description": "Optional list of command-line arguments to pass to the script."
                }
            },
            "required": ["file_path"]                     # 👈 args 不是必填，所以只写 file_path
        }
    }
}

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes or overwrites the given content to a specified file relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {                            # 👈 属性 1
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory."
                },
                "content": {                              # 👈 属性 2
                    "type": "string",
                    "description": "The full content to write into the file."
                }
            },
            "required": ["file_path", "content"]          # 👈 两者都必填
        }
    }
}
