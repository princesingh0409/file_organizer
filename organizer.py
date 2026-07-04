import os
import shutil

# Folder to organize
SOURCE_FOLDER = input("Enter folder path: ")

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Python Files": [".py"],
    "Programs": [".exe", ".msi"],
}

def organize_files(folder):
    if not os.path.exists(folder):
        print("Folder does not exist.")
        return

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        if os.path.isdir(file_path):
            continue

        extension = os.path.splitext(file)[1].lower()

        moved = False

        for category, extensions in FILE_TYPES.items():
            if extension in extensions:
                destination = os.path.join(folder, category)
                os.makedirs(destination, exist_ok=True)

                shutil.move(file_path, os.path.join(destination, file))
                print(f"Moved: {file} → {category}")
                moved = True
                break

        if not moved:
            other_folder = os.path.join(folder, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, file))
            print(f"Moved: {file} → Others")

    print("\nOrganization Completed!")

organize_files(SOURCE_FOLDER)