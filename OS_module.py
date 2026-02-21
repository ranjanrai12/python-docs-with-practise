import os 
from datetime import datetime

# print(dir(os))clear
# print(os.getcwd())

print('Before Change', os.getcwd())
# os.chdir('/Users/ranjanrai/Documents/Study-Folder')
print('After Change', os.getcwd())


# os.mkdir('Demo')
# os.makedirs('DemoNew/SubFolder/folder-1')

# os.rmdir('Demo/SubFolder/folder-1')

# os.rename('Demo', 'DemoNew')
# os.removedirs('Demo/SubFolder')

# print(datetime.fromtimestamp(os.stat('DemoNew').st_mtime))
# print('List all dir', os.listdir())

# for path, dirs, file in os.walk('/Users/ranjanrai/Documents/Study-Folder/DemoNew'):
#     print("Path:", path)
#     print("Dirs:", dirs)
#     print("File", file)

# ✅ 1. Print Current Working Directory
import os

print(os.getcwd())

# ✅ 2. List All Files & Folders

print(os.listdir())

# ✅ 3. Create a Folder

# os.mkdir('practice_folder')
print(os.listdir())

# ✅ 4. Check Path Exists
is_folder_exists = os.path.isdir('practice_folder')
print(is_folder_exists)

is_file_exists = os.path.isfile('test.txt')
print(is_file_exists)

# 5. Create Nested Folders

# os.makedirs('Projects/Python/Beginner')
print(os.listdir())

# ✅ 6. Rename a Folder
# os.rename('practice_folder', 'my_practice')
# print(os.listdir())

# ✅ 7. Check File or Directory

def is_file_folder(input):
        if(os.path.isdir(input)):
            print("It is a Directory")
        elif(os.path.isfile(input)):
            print("It is a File")
        else:
            print("Unknown input")

is_file_folder('theory')

# 8. Display Only .txt Files

def list_txt_files_loop(dir_path = '.'):
    text_files = []

    for filename in os.listdir():
        if filename.endswith('.py') and os.path.isfile(os.path.join(dir_path, filename)):
            text_files.append(filename)
    return text_files

list_all_files = list_txt_files_loop()
print(list_all_files)