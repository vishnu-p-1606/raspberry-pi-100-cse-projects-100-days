import os
import shutil

# Defining categories
EXTENSIONS_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".txt", ".docx", ".doc", ".csv"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".json"]
}

def organize_files():
    current_dir = os.getcwd()
    print(f"-- Organizing directory: {current_dir} ---")
    
    # Ensuring category folders exist
    for category in EXTENSIONS_MAP.keys():
        folder_path = os.path.join(current_dir, category)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"Created directory: {category}/")
            
    # Iterates through directory entries
    for entry in os.listdir(current_dir):
        full_path = os.path.join(current_dir, entry)
        
        # Skip directories, only process files
        if os.path.isfile(full_path):
            file_name, ext = os.path.splitext(entry)
            
            # Skip python scripts
            if ext == ".py":
                continue
                
            moved = False
            for category, extensions in EXTENSIONS_MAP.items():
                if ext.lower() in extensions:
                    target_folder = os.path.join(current_dir, category)
                    destination = os.path.join(target_folder, entry)
                    
                    # Move the file using shutil
                    shutil.move(full_path, destination)
                    print(f"Moved: {entry} ---> {category}/")
                    moved = True
                    break
                    
            if not moved:
                print(f"Skipped unknown file type: {entry}")

if __name__ == "__main__":
    organize_files()