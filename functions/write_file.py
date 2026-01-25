import os

def write_file(working_directory, file_path, content):

     abs_working_dir = os.path.abspath(working_directory)
     abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
     try:
        valid_target_dir = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir     
        file_is_dir = os.path.isdir(abs_file_path)

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if file_is_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)

        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
     except Exception as e:
         return f'Error: {e}'

                         
       



