from pathlib import Path
import shutil
import argparse

script_path = Path(__file__).resolve()

file_types = { #File categories and their types
"Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
"Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".md"],
"Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
"Video": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
"Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
"Code": [".py", ".js", ".html", ".css", ".json", ".sql"]
}
skip_suffixes = {".crdownload", ".part", ".tmp", ".download"} #Temporary files to skip.

#____________+°+°+°+____________

extensions = {}
for category, suffix in file_types.items(): #Inverts the file_types dictionary to get categories per file type.
	for item in suffix:
		extensions[item] = category

#____________+°+°+°+____________

def get_unique_path(item): #Renames duplicates to avoid data/file overwriting.
	folder = item
	dupe_count = 0
	while folder.exists():
		dupe_count +=1
		folder = item.with_name(f"{item.stem} ({dupe_count}){item.suffix}")
	return folder
	
def resolve_category_folder(path, folder_name): #Renames the category folders if there is already a file or folder with their name.
	folder = path / folder_name
	count = 0
	while folder.exists() and folder.is_file():
		count += 1
		suffix = " Folder" if count == 1 else f" Folder ({count})"
		folder = path / f"{folder_name}{suffix}"
	return folder

#____________+°+°+°+____________

def sort_files(path, dry_run=False): #The actual sorter.
	
	moved = 0
	failed = 0
	skipped = 0
	
	folder = Path(path).expanduser() #Get the target folder and validate it as a directory.
	if not folder.is_dir():
		print(f"Not a folder: {folder}")
		return
		
	for item in list(folder.iterdir()):
		if item.suffix.lower() in skip_suffixes: #Skips files in the skip_suffixes dict.
			print(f"Ignored temporary file: {item.name}")
			skipped += 1
			continue
			
		if item.resolve() == script_path:
			print(f"Ignored script file: {item.name}")
			skipped +=1
			continue
			
		if item.name.startswith("."): #Skips hidden files.
			print(f"Ignored hidden file: {item.name}")
			skipped += 1
			continue
			
		if item.is_dir(): #Skips folders.
			continue
		
		extension = item.suffix.lower() #Store the file extensions in a variable.
		target_name = extensions.get(extension, "Others") #Get the categories in the "Extensions" dict, using the "extension" variable as the key and "Others" as a fallback.
		destination = resolve_category_folder(folder, target_name) #Get the destination of the files, using "Resolve_category_folder" 
		safe_destination = get_unique_path(destination / item.name) #Ensure any duplicate files get renamed, using "get_unique_path".
			
		if dry_run: #Run a preview in Dry run.
			print(f"[Preview] - {item.name} > {destination.name}")
			moved += 1
			
		else:
			try:
				destination.mkdir(parents=True, exist_ok=True) #Makes the destination folder for every file (runs per file).
				shutil.move(item, str(safe_destination)) #Move the files in the foldee to their destination.
				moved += 1
				print(f"{item.name} > {destination.name}") #Print the files being moved to their folders respectively.
			except OSError as error:
				failed += 1
				print(f"Failed to move {item.name}: {error}")
				
	verb = "processed" if dry_run else "moved" #Defines a verb to be used in the final output, "Processed" when in a dry run and "Moved if not."
	print("--------------------+°+°+°+--------------------")
	print(f"Done! {verb} {moved} file{'s.' if moved != 1 else '.'}")
	print(f"Failed to process {failed} file{'s.' if failed != 1 else '.'}")
	print(f"Skipped {skipped} item{'s.' if skipped != 1 else '.'}")
	return

#____________+°+°+°+____________

parser = argparse.ArgumentParser(prog="Cluttered File organizer", description="Automatically organize your files into categorized subdirectories based on file extensions")
parser.add_argument("sort", type=Path, help="Enter the folder you want to organize.")
parser.add_argument("-p", "--preview", action="store_true", help="Enable preview mode.")

if __name__ == "__main__":
	args = parser.parse_args()
	
	if args.sort:
		sort_files(args.sort, dry_run=args.preview)
