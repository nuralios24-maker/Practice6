#"a" - Append
import os
import shutil
source = "2.txt"
destination = "3.txt"

shutil.copy(source, destination)

file_to_delete = "2.txt"

if os.path.exists(file_to_delete):
    os.remove(file_to_delete)
    print("File deleted successfully")
else:
    print("File not found")