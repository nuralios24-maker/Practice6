import os

new_dir = "test_folder"

if not os.path.exists(new_dir):
    os.mkdir(new_dir)
    print("Directory created")
else:
    print("Directory already exists")

path = "."

print("\nContents of directory:")
for item in os.listdir(path):
    print(item)