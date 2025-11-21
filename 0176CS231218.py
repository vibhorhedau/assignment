import os
import random
from datetime import datetime

student = {}
logged_user = ''
logged = False
SCORE_FILE = "scores.txt"

# Embedded quiz questions
QUIZ_DATA = {
    "python": [
        {
            "question": "Which of these is used to define a function in Python?",
            "options": ["func", "def", "function", "lambda"],
            "answer": 2
        },
        {
            "question": "Which data type is immutable?",
            "options": ["List", "Set", "Tuple", "Dictionary"],
            "answer": 3
        },
        {
            "question": "What is the output of print(2**3)?",
            "options": ["5", "6", "8", "9"],
            "answer": 3
        },
        {
            "question": "Which keyword is used for loop iteration?",
            "options": ["for", "loop", "iterate", "repeat"],
            "answer": 1
        },
        {
            "question": "Which function converts string to integer?",
            "options": ["int()", "float()", "str()", "input()"],
            "answer": 1
        }
    ],
    "dsa": [
        {
            "question": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"],
            "answer": 2
        },
        {
            "question": "Which data structure uses FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": 2
        },
        {
            "question": "Which sorting algorithm is best for small datasets?",
            "options": ["Merge Sort", "Quick Sort", "Insertion Sort", "Heap Sort"],
            "answer": 3
        },
        {
            "question": "Which traversal visits left subtree first?",
            "options": ["Inorder", "Preorder", "Postorder", "Level order"],
            "answer": 1
        },
        {
            "question": "Which data structure uses LIFO?",
            "options": ["Array", "Queue", "Stack", "Linked List"],
            "answer": 3
        }
    ],
    "dbms": [
        {
            "question": "Which of the following is a primary key property?",
            "options": ["Allows duplicates", "Can be null", "Unique and not null", "None of these"],
            "answer": 3
        },
        {
            "question": "Which language is used to create database schema?",
            "options": ["DML", "DDL", "DCL", "TCL"],
            "answer": 2
        },
        {
            "question": "Which command removes all rows from a table?",
            "options": ["DELETE", "REMOVE", "DROP", "TRUNCATE"],
            "answer": 4
        },
        {
            "question": "Which normal form removes transitive dependency?",
            "options": ["1NF", "2NF", "3NF", "BCNF"],
            "answer": 3
        },
        {
            "question": "Which of the following is not a DBMS?",
            "options": ["Oracle", "MySQL", "Python", "MongoDB"],
            "answer": 3
        }
    ]
}

def register():
    username = input("Enter username: ")
    if username in student:
        print("Username already exists! Try again.\n")
        return
    password = input("Enter password: ")
    name = input("Enter full name: ")
    course = input("Enter course: ")
    # store the data
    student[username] = {
        "password": password,
        "name": name,
        "course": course
    }
    print("Registration successful!\n")

def login():
    global logged, logged_user
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in student and student[username]["password"] == password:
        logged = True
        logged_user = username
        print(f"Login successful! Welcome {student[username]['name']}!\n")
    else:
        print("Invalid username or password.\n")

def show_profile():
    global logged_user, logged
    if not logged:
        print("You must login first!\n")
        return
    user = student[logged_user]
    print("\n--- Your Profile ---")
    for key, value in user.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    print()

def update_profile():
    global logged_user, logged
    if not logged:
        print("You must login first!\n")
        return

    print("\n--- Update Profile ---")
    print("Leave blank to keep current value")

    name = input(f"Enter new name (current: {student[logged_user]['name']}): ")
    course = input(f"Enter new course (current: {student[logged_user]['course']}): ")

    if name:
        student[logged_user]['name'] = name
    if course:
        student[logged_user]['course'] = course

    print("Profile updated successfully!\n")

def quiz():
    global logged_user, logged
    if not logged:
        print("You must login first!\n")
        return

    print("\n--- Quiz Section ---")
    print("1. Python")
    print("2. DSA")
    print("3. DBMS")

    choice = input("Choose a category (1-3): ")

    category_map = {
        "1": "python",
        "2": "dsa",
        "3": "dbms"
    }

    if choice not in category_map:
        print("Invalid choice!\n")
        return

    category = category_map[choice]
    questions = QUIZ_DATA[category].copy()
    random.shuffle(questions)

    score = 0
    total = len(questions)

    print(f"\n--- {category.upper()} Quiz ---")
    print(f"Total questions: {total}\n")

    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['question']}")
        for j, option in enumerate(q['options'], 1):
            print(f"  {j}. {option}")

        try:
            answer = int(input("Your answer (1-4): "))
            if answer == q['answer']:
                score += 1
                print("Correct!\n")
            else:
                print(f"Wrong! Correct answer: {q['answer']}\n")
        except ValueError:
            print("Invalid input! Skipping question.\n")

    print(f"Quiz completed! Your score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.2f}%\n")

    save_score(category, score, total, percentage)

def save_score(category, score, total, percentage):
    global logged_user
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(SCORE_FILE, "a") as f:
        f.write(f"{logged_user}|{category}|{score}/{total}|{percentage:.2f}%|{timestamp}\n")
    print("Score saved successfully!\n")

def view_scores():
    global logged_user, logged
    if not logged:
        print("You must login first!\n")
        return

    if not os.path.exists(SCORE_FILE):
        print("No scores found!\n")
        return

    print("\n--- Your Quiz Scores ---")
    found = False
    with open(SCORE_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if parts[0] == logged_user:
                found = True
                print(f"Category: {parts[1]}")
                print(f"Score: {parts[2]}")
                print(f"Percentage: {parts[3]}")
                print(f"Date: {parts[4]}")
                print("-" * 40)

    if not found:
        print("No scores found for your account.\n")
    print()

def logout():
    global logged, logged_user
    if not logged:
        print("You are not logged in!\n")
        return
    logged = False
    logged_user = ''
    print("Logged out successfully!\n")

def main_menu():
    while True:
        print("=== Student Quiz Management System ===")
        print("1. Register")
        print("2. Login")
        print("3. View Profile")
        print("4. Update Profile")
        print("5. Take Quiz")
        print("6. View Scores")
        print("7. Logout")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            show_profile()
        elif choice == "4":
            update_profile()
        elif choice == "5":
            quiz()
        elif choice == "6":
            view_scores()
        elif choice == "7":
            logout()
        elif choice == "8":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main_menu()
