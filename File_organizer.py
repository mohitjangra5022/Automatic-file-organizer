
import os
import shutil
from pathlib import Path

print("===== AUTOMATIC FILE ORGANIZER =====")

# Select the test folder
folder_path = Path.home() / "Desktop" / "Organizer_Tes"
# Check whether the selected folder exists
if not folder_path.exists():
    print("Error: Selected folder does not exist!")
    exit()

if not folder_path.is_dir():
    print("Error: Selected path is not a folder!")
    exit()

# Define file categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav",".m4a"],
}

# Create category folders
# Create category folders
categories = list(file_types.keys()) + ["Others"]

for category in categories:
    (folder_path / category).mkdir(exist_ok=True)

# Generate a unique filename if one already exists

def get_unique_path(destination_path):

    counter = 1

    while destination_path.exists():

        new_name = (
            destination_path.stem
            + "_"
            + str(counter)
            + destination_path.suffix
        )

        destination_path = destination_path.with_name(new_name)

        counter += 1

    return destination_path


# STEP 1: Prepare a list of files to organize

file_plan = []

for file in os.listdir(folder_path):

    source_path = folder_path / file

    # Skip folders
    if not source_path.is_file():
        continue

    # Identify file extension
    extension = source_path.suffix.lower()

    # Find the category
    category = "Others"

    for folder, extensions in file_types.items():
        if extension in extensions:
            category = folder
            break

    # Find destination folder
    destination_folder = folder_path / category
    destination_path = destination_folder / file

    # Prevent duplicate filenames
    destination_path = get_unique_path(destination_path)

    # Store the information without moving anything
    file_plan.append((source_path, destination_path, category))


# STEP 2: Display preview

print("\n===== FILE ORGANIZATION PREVIEW =====")

if not file_plan:
    print("No files found to organize.")

else:
    for source, destination, category in file_plan:
        print(f"{source.name} ---> {category}")

    # STEP 3: Ask for confirmation
    choice = input("\nDo you want to proceed? (yes/no): ")

    if choice.lower() == "yes":

        print("\nOrganizing files...\n")

        # STEP 4: Move files
        for source, destination, category in file_plan:

            # Recheck destination to avoid overwriting
            destination = get_unique_path(destination)

            try:
                shutil.move(str(source), str(destination))

                print(f"Moved {source.name} to {category}")

            except PermissionError:
                print(f"Permission denied: {source.name}")

            except FileNotFoundError:
                print(f"File not found: {source.name}")

            except OSError as error:
                print(f"Could not move {source.name}: {error}")

        print("\nOrganization completed!")

    else:
        print("\nOperation cancelled. No files moved.")
