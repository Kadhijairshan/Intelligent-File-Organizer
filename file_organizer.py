
from pathlib import Path  # Imports Path so we can work with files and folders.
import shutil  # Imports shutil so we can move files between folders.

# Stores the file extensions that belong to each category.
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".html", ".css", ".js", ".cpp", ".c", ".sql"]
}

# Finds the Python file currently running this program.
ORGANIZER_FILE = Path(__file__).resolve()


def get_file_category(file):
    # Gets the file extension and converts it to lowercase.
    extension = file.suffix.lower()

    # Checks every category and its list of extensions.
    for category, extensions in FILE_CATEGORIES.items():

        # Checks whether the file extension belongs to this category.
        if extension in extensions:

            # Returns the matching category.
            return category

    # Returns Others if the extension is not recognized.
    return "Others"


def get_unique_destination(destination):
    # Checks whether a file with the same name already exists.
    if not destination.exists():

        # Returns the original destination if no conflict exists.
        return destination

    # Gets the filename without its extension.
    name = destination.stem

    # Gets the file extension.
    extension = destination.suffix

    # Gets the folder where the file should be placed.
    folder = destination.parent

    # Starts the alternative filename counter.
    counter = 1

    # Repeats while a file with the new name already exists.
    while True:

        # Creates an alternative filename such as photo_1.jpg.
        new_destination = folder / f"{name}_{counter}{extension}"

        # Checks whether the alternative filename is available.
        if not new_destination.exists():

            # Returns the available alternative destination.
            return new_destination

        # Increases the counter before trying another filename.
        counter += 1


def organize_files(folder_path):
    # Converts the supplied folder path into a Path object.
    folder = Path(folder_path).expanduser().resolve()

    # Checks whether the folder exists.
    if not folder.exists():

        # Displays an error if the folder does not exist.
        print("The specified folder does not exist.")
        return

    # Checks whether the selected path is actually a folder.
    if not folder.is_dir():

        # Displays an error if the path is a file.
        print("The specified path is not a folder.")
        return

    # Gets the files directly inside the selected folder.
    files = [item for item in folder.iterdir() if item.is_file()]

    # Excludes the organizer program itself from being moved.
    files = [item for item in files if item.resolve() != ORGANIZER_FILE]

    # Checks whether there are any files to organize.
    if not files:

        # Informs the user that the folder contains no eligible files.
        print("No files found to organize.")
        return

    # Stores the planned file movements before making changes.
    planned_moves = []

    # Examines each file in the selected folder.
    for file in files:

        # Determines the category of the current file.
        category = get_file_category(file)

        # Creates the destination folder path.
        destination_folder = folder / category

        # Creates the destination path using the original filename.
        destination = destination_folder / file.name

        # Finds an available filename if the destination already exists.
        destination = get_unique_destination(destination)

        # Stores the file, category and destination for later.
        planned_moves.append((file, category, destination))

    # Displays the files that are going to be moved.
    print("\nFiles to be organized:")

    # Displays each planned movement.
    for file, category, destination in planned_moves:

        # Shows the original filename and its destination category.
        print(f"{file.name} -> {category}/{destination.name}")

    # Asks the user to confirm before moving any files.
    confirmation = input("\nDo you want to continue? (yes/no): ").strip().lower()

    # Checks whether the user confirmed the operation.
    if confirmation not in ["yes", "y"]:

        # Stops the operation if the user did not confirm.
        print("Organization cancelled.")
        return

    # Initializes the number of successfully moved files.
    moved_count = 0

    # Initializes the number of files that could not be moved.
    skipped_count = 0

    # Processes every planned file movement.
    for file, category, destination in planned_moves:

        try:

            # Creates the category folder if it does not already exist.
            destination.parent.mkdir(parents=True, exist_ok=True)

            # Moves the file to its destination.
            shutil.move(str(file), str(destination))

            # Increases the successful movement count.
            moved_count += 1

            # Displays the successful movement.
            print(f"Moved: {file.name} -> {category}")

        except OSError as error:

            # Increases the skipped count if the file cannot be moved.
            skipped_count += 1

            # Displays the reason the file could not be moved.
            print(f"Could not move {file.name}: {error}")

    # Displays the final organization summary.
    print("\nOrganization completed.")

    # Displays the number of successfully moved files.
    print("Files moved:", moved_count)

    # Displays the number of files that could not be moved.
    print("Files skipped:", skipped_count)


def main():
    # Displays the application title.
    print("Intelligent File Organizer")

    # Asks the user to enter the folder path.
    folder_path = input("\nEnter the folder path to organize: ").strip()

    # Removes surrounding quotation marks if the user copies a quoted path.
    folder_path = folder_path.strip('"').strip("'")

    # Calls the function that organizes the selected folder.
    organize_files(folder_path)


# Checks whether this Python file is being run directly.
if __name__ == "__main__":

    # Starts the application.
    main()
