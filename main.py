tasks = []

def addtask():
    task = input("enter the task name: ")
    tasks.append(task)
    print(f"task '{task}' added successfully")

def deletetask():
    listtasks()
    tasktodelete = input("enter the task to delete:")
    try:
        if tasktodelete >= 0 and tasktodelete < len(tasks):
            tasks.pop(tasktodelete)
            print(f"task '#{tasktodelete}' has been deleted successfully")
    except:
        print("Invalid task")

def listtasks():
    global tasks
    if not tasks:
        print("No tasks available")
    else:
        print("---------------------------------------")
        print("Current tasks:")
        for index, tasks in enumerate(tasks):
            print(f" #{index}. {tasks}")

if __name__ == "__main__":
    print("Hello, welcome to to-do list app ;")
    while True:
        print("\n")
        print("please select following options:")
        print("---------------------------------------")
        print("1. Add a task")
        print("2. Delete a task")
        print("3. List all tasks")
        print("4. Exit")
        print("---------------------------------------")

        choice = input("Enter your choice: ")

        if choice == "1":
            addtask()
        elif choice == "2":
            deletetask()
        elif choice == "3":
            listtasks()
        elif choice == "4":
            break
        else:
            print("Choice invalid")

    print("Goodbye👋🏻👋🏻")
