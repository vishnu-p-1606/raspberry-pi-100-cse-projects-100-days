def run_quiz():
    print("--- Pi Terminal Quiz ---")
    score = 0
    
    q1 = input("1. What command lists all files including the hidden ones in?").strip()
    if q1 == "ls -la":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The correct answer was 'ls -la'.\n")
        
    q2 = input("2. Which Python module is used to check os paths and directories?").strip().lower()
    if q2 == "os":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The correct answer is 'os'.\n")
        
    print(f"Quiz Over! Your final score is: {score} / 2")
    if score == 2:
        print("Nice work!")
    else:
        print("Good effort!")
        
if __name__ == "__main__":
    run_quiz()