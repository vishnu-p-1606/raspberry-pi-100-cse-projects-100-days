import os

def inspect_desktop():
    print("--- File Automation Scanner ---")
    
    # Gets the current working directory
    current_dir = os.getcwd()
    print(f"Scanning directory: {current_dir}\n")
    
    # Lists all entries in the directory
    entries = os.listdir(current_dir)
    
    for entry in entries:
        # Builds the full path to check if it's a file or folder
        full_path = os.path.join(current_dir, entry)
        
        if os.path.isfile(full_path):
            # Extract file name and extension
            file_name, file_extension = os.path.splitext(entry)
            print(f"[FILE] {entry} -> Extension: '{file_extension}'")
        elif os.path.isdir(full_path):
            print(f"[FOLDER] {entry}")

if __name__ == "__main__":
    inspect_desktop()