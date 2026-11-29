# Import statments
import os
import platform

def print_environment_info():
    # Prints operating system, python version, and current directory path
    print("--- VS Code Remote-SSH Workspace Test ---")
    print(f"Operating System: {platform.system()} {platform.release()}")
    print(f"Python Version: {platform.python_version()}")
    print(f"Current Working Directory: {os.getcwd()}")

# Runs only when this script is run from terminal
if __name__ == "__main__":
    print_environment_info()