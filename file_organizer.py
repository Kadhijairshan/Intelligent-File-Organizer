from pathlib import Path
import shutil

Organizer_file = Path(__file__).resolve()

File_Categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".php", ".sql"]
}

def get_file_category(file):

    extension = file.suffix.lower()

    for category, extensions in File_Categories.items():

        if extension in extensions:
            return category

        return "Others"

def get_unique_destination(destination):

    new_destination = destination

    counter = 1

    while destination.exists():
        file_name = destination.stem()
        extension = destination.suffix()
        folder = destination.parent()

        new_destination = folder/f"{file_name}_{counter}{extension}"

        counter += 1a
    return new_destination

def organize_files(folder_path):

    folder_path = Path(folder_path).expanduser().resolve()
    
    if not folder_path.exists():
        print("Error: The selected folder does not exist.")

        return

    if not folder_path.is_dir():

        print("Error: The selected path is not a folder.")

        return 

    files = [file for file in folder_path.iterdir() if file.is_file()]

    planned_tasks = []

    for file in files:

        if file.resolve() == Organizer_file:
            continue

        category = get_file_category(file)

        destination_folder = folder_path / category

        destination = destination_folder / file.name

        destination = get_unique_destination(destination)

        planned_tasks.append((file, destination))

    if not planned_tasks:

        print("No files available to organize.")    
        
        return
    
    print("\nFiles to be organized: ")
    print("-" * 45)

    for source, destination in planned_tasks:

        print(f"{source.name} -> {destination.parent.name}/")

    confirmation = input("\nDo you want to continue? (yes/no): ").strip().lower()

    if confirmation not in ["yes", "y"]:

        print("File organization cancelled.")

        return

    moved_count = 0

    skipped_count = 0

    for source, destination in planned_tasks:

        try:

            destination.parent.mkdir(parents=True, exist_okay=True)

            shutil.move(str(source), str(destination))

            moved_count += 1

            print(f"Moved: {source.name}")

        except OSError as error:

            skipped_count += 1

            print(f"Could not move {source.name}: {error}")

    print("\nOrganization Summary")
    print("-" * 45)

    print(f"Files moved: {moved_count}")

    print(f"Files skipped: {skipped_count}")

    print("Files organization completed.")              