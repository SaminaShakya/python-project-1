"""
To-Do List Application
Project 1 - Decode Labs Python Internship

Developed by: Samina Shakya
"""

tasks = []
while True:
    print("\n==== TODO LIST ====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        task = input("Enter the task: ").strip()
        if not task:
            print("Task cannot be empty!")
        else:
            tasks.append(task)
            print("Task added successfully!")
    elif choice == "2":
        if not tasks:
            print("No tasks added in the list. Add first")
        else:
            print("Tasks:")
            for i, task in enumerate(tasks, start = 1):
                print(f"{i}. {task}")
    elif choice == "3":
        print("Have a good time! Bye!")
    else:
        print("Invalid choice! Please try again.")