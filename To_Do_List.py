tasks = []
print("Welcome to The To_Do_List App")
while True:
    print("---------------------")
    print("Choose an option : ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    print("----------------------")
    choice = input("Enter your choice (1,4): ")

    if choice == "1":
        value = input("Enter the task: ")
        tasks.append(value)
        print("✅️Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            i=1
            print("\nYour Tasks:")
            for data in tasks:
                print("i. data")
                i+=1

    elif choice == "3":
        if not tasks:
            print("No tasks to delete.")
        else:
            i=1
            print("Your tasks : ")
            for data in tasks: 
                print(i, data)
                i+=1
            task_number = input("Enter task number to delete: ")
            task_number=int(task_number)            
            if task_number >=1 and task_num <= len(tasks):
                deleted = tasks.pop(task_number-1)
              
                print(f"Deleted task is {deleted}")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
