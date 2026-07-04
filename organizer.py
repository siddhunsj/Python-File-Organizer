import os
import shutil
source_folder = "test_files"
folders = ["Images", "Documents", "Spreadsheets", "Audio", "Videos", "Others"]
for folder in folders:
    folder_path = os.path.join(source_folder, folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)
print("Folders created successfully!")
files = os.listdir(source_folder)
for file in files:
    path = os.path.join(source_folder, file)
    if not os.path.isfile(path):
        continue
    if file.endswith((".jpg", ".png")):
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Images", file))
        print(f"Moved {file} to Images folder.")
    elif file.endswith((".pdf", ".docx")):
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Documents", file))
        print(f"Moved {file} to Documents folder.")
    elif file.endswith((".xls", ".csv")):
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Spreadsheets", file))
        print(f"Moved {file} to Spreadsheets folder.")
    elif file.endswith((".mp3", ".wav")):
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Audio", file))
        print(f"Moved {file} to Audio folder.")
    elif file.endswith((".mp4", ".avi")):
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Videos", file))
        print(f"Moved {file} to Videos folder.")
    else:
        shutil.move(os.path.join(source_folder, file),
                    os.path.join(source_folder, "Others", file))
        print(f"Moved {file} to Others folder.")