tasks = []

while True:
    print("\nTO-DO LIST")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added!")

    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["completed"] else "Pending"
            print(i, task["task"], "-", status)

    elif choice == "3":
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed!")
        else:
            print("Invalid task number")

    elif choice == "4":
        break

    else:
        print("Invalid choice")