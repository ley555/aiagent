import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs=os.path.abspath(working_directory)
        target_dir=os.path.normpath(os.path.join(working_dir_abs,directory))
        valid_target_dir=os.path.commonpath([working_dir_abs,target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        # return f'Success: "{directory}" is within the working directory'
        entries=os.listdir(target_dir)
        if not entries:
            return "(empty directory)"#如果目录是空的
        lines=[]
        for entry in entries:
            entry_path=os.path.join(target_dir,entry)
            is_dir=os.path.isdir(entry_path)
            file_size=os.path.getsize(entry_path)
            lines.append(f" -{entry}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {str(e)}"
    
