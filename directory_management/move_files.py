import shutil
import os

source = "test_folder/sample.txt"
destination = "sample_moved.txt"

if os.path.exists(source):
    shutil.move(source, destination)
    print("File moved successfully")
else:
    print("Source file not found")