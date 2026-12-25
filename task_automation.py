import os
import shutil

print("===== JPG FILE ORGANIZER =====")

# Ask user for folder path
folder_path = input("Enter folder path: ")

if not os.path.isdir(folder_path):
    print("Folder does not exist!")

else:
    # Create a new folder
    new_folder = os.path.join(folder_path, "JPG_Files")
    os.makedirs(new_folder, exist_ok=True)

    count = 0

    # Find JPG files
    for file in os.listdir(folder_path):

        if file.lower().endswith(".jpg"):

            source = os.path.join(folder_path, file)
            destination = os.path.join(new_folder, file)

            # Avoid overwriting existing files
            if os.path.exists(destination):
                print("Already exists:", file)
                continue

            shutil.move(source, destination)
            count += 1

    print("\nAutomation Completed!")
    print("Total JPG files moved:", count)
    print("Files saved in:", new_folder)