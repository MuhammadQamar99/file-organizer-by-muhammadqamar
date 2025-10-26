# Subject : File Organizer Program 
# Author : Muhammad qamar
# Date : 26th - Oct - 2025


# ************************  Pseudocode ************************
'''
1. Ask user for folder path
2. Get all files in that folder
3. For each file:
     a. Get the file extension
     b. Match it to a category (image, video, doc, etc.)
     c. Create that category folder if not exists
     d. Move file there
4. Print "Done!"
'''



# ******************** Python Code **********************
import os
import shutil
from pathlib import Path



Categories = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"},
    "videos": {".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm"},
    "documents": {".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".ppt", ".odt", ".rtf"},
    "audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "archives": {".zip", ".rar", ".tar", ".gz", ".7z", ".iso"},
    "code": {".py", ".js", ".html", ".css", ".cpp", ".c", ".java", ".php", ".json", ".ipynb"},
    "spreadsheets": {".csv", ".xls", ".xlsx"},
    "executables": {".exe", ".msi", ".bat", ".sh", ".apk"},
    "design": {".psd", ".ai", ".xd", ".fig", ".sketch"},
    "fonts": {".ttf", ".otf", ".woff", ".woff2"},
    "others": set()
}



def categorize_extension(ext):
    ext = ext.lower()

    for category , extension in Categories.items():     #### category => keys,   extension => value
        if ext in extension:   # check each extention in values
            return category    # if extension is present ("key")
    return "Others"




def organize_folder(folder_path):
    if not folder_path.exists() or not folder_path.is_dir():
        print("Invalid folder path!")
        return 
    
    summary = {} 


    for item in folder_path.rglob("*"):
        if item.is_dir() or item.name.startswith('.'):
            continue
    
        if item.parent.name.lower() in Categories.keys():
            continue

        ext = item.suffix
        category = categorize_extension(ext)

        target_folder = folder_path / category
        target_folder.mkdir(exist_ok=True)

        destination = target_folder / item.name
        destination = make_unique_path(destination)

        shutil.move(str(item), str(destination))

        summary[category] = summary.get(category, 0) + 1  # ✅ Count update
        
        print(f'Moved {item.name} to {category.capitalize()}/')

    print("All files organized successfully!")

# 🧾 Print summary report
    print("\n📊 Summary Report:")
    if summary:
        for category, count in summary.items():
            print(f"  {category.capitalize():<12} → {count} file(s)")
    else:
            print("  No files found to organize.")

def make_unique_path(dest : Path) -> Path:
    if not dest.exists():
        return dest
    
    stem = dest.stem
    suffix = dest.suffix
    parent = dest.parent

    counter = 1
    while True:
        new_name = f"{stem}({counter}){suffix}"
        new_path = parent / new_name

        if not new_path.exists():
            return new_path
        
        counter += 1

    

    


if __name__ == "__main__":
    path_input = input("Enter folder path to organize: ").strip()
    folder = Path(path_input)
    organize_folder(folder)