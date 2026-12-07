# Member 1: [AWS BAHA ALDEEN AHMAD ALWADI] | Student ID: [447106101] | Section: [53184]
# Member 2: [RAKAN MOHAMMAD N ALBISHRI] | Student ID: [447103123] | Section: [53184]


# check that the text has only the digits 0-9
def only_digits(text):
    for ch in text:
        if ch < "0" or ch > "9":
            return False
    return True


# keep asking until the user types something
def get_text(question):
    text = input(question).strip()
    while text == "":
        print("Error: This field must not be empty.")
        text = input(question).strip()
    return text


# date must look like DD/MM/YYYY
def check_date(date):
    parts = date.split("/")
    if len(parts) != 3:
        return False
    day = parts[0]
    month = parts[1]
    year = parts[2]
    if len(day) != 2 or len(month) != 2 or len(year) != 4:
        return False
    if only_digits(day) and only_digits(month) and only_digits(year):
        return True
    return False


def get_date():
    date = input("Due date (DD/MM/YYYY): ").strip()
    while check_date(date) == False:
        print("Error: Use DD/MM/YYYY with digits 0-9.")
        date = input("Due date (DD/MM/YYYY): ").strip()
    return date


def get_priority():
    choice = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
    while choice != "1" and choice != "2" and choice != "3":
        print("Error: Choose 1, 2, or 3.")
        choice = input("Priority (1=High, 2=Medium, 3=Low): ").strip()

    if choice == "1":
        return "High"
    if choice == "2":
        return "Medium"
    return "Low"


# returns the ID as a number, or None if it is wrong
def get_id():
    text = input("Enter task ID: ").strip()
    if text == "" or only_digits(text) == False:
        print("Error: Task ID must contain digits 0-9 and be greater than zero.")
        return None
    number = int(text)
    if number == 0:
        print("Error: Task ID must be greater than zero.")
        return None
    return number


def show_menu():
    print("\nSTUDENT PLANNER")
    print("----------------------------------------")
    print("1. Add a task")
    print("2. Edit a task")
    print("3. Delete a task")
    print("4. Find a task by ID")
    print("5. List all tasks")
    print("6. List tasks by course")
    print("7. List tasks by priority")
    print("8. Mark a task as completed")
    print("9. View task summary")
    print("10. Exit")
    print("----------------------------------------")


def search_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


# asks for an ID and returns the task (or None if not found)
def ask_for_task(tasks):
    task_id = get_id()
    if task_id == None:
        return None
    task = search_task(tasks, task_id)
    if task == None:
        print("Task not found.")
    return task


def print_task(task):
    print("ID:", task["id"])
    print("Title:", task["title"])
    print("Course:", task["course"])
    print("Due date:", task["due_date"])
    print("Priority:", task["priority"])
    print("Status:", task["status"])
    print("----------------------------------------")


def add_task(tasks, task_id):
    task = {}
    task["id"] = task_id
    task["title"] = get_text("Task title: ")
    task["course"] = get_text("Course name: ")
    task["due_date"] = get_date()
    task["priority"] = get_priority()
    task["status"] = "Pending"
    tasks.append(task)
    print("Task added successfully. Task ID:", task_id)
    return task_id + 1


def edit_task(tasks):
    task = ask_for_task(tasks)
    if task == None:
        return

    print("1. Title")
    print("2. Course")
    print("3. Due date")
    print("4. Priority")
    print("5. Cancel")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        task["title"] = get_text("Task title: ")
        print("Task updated successfully.")
    elif choice == "2":
        task["course"] = get_text("Course name: ")
        print("Task updated successfully.")
    elif choice == "3":
        task["due_date"] = get_date()
        print("Task updated successfully.")
    elif choice == "4":
        task["priority"] = get_priority()
        print("Task updated successfully.")
    elif choice == "5":
        print("Edit cancelled.")
    else:
        print("Error: Invalid field choice.")


def delete_task(tasks):
    task = ask_for_task(tasks)
    if task != None:
        tasks.remove(task)
        print("Task deleted successfully.")


def find_task(tasks):
    task = ask_for_task(tasks)
    if task != None:
        print("--- Task Details ---")
        print_task(task)


def show_all_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("--- All Tasks ---")
        for task in tasks:
            print_task(task)


def show_by_course(tasks):
    course = get_text("Course name: ")
    count = 0
    for task in tasks:
        if task["course"].lower() == course.lower():
            print_task(task)
            count = count + 1
    if count == 0:
        print("No tasks found for this course.")


def show_by_priority(tasks):
    priority = get_priority()
    count = 0
    for task in tasks:
        if task["priority"] == priority:
            print_task(task)
            count = count + 1
    if count == 0:
        print("No tasks found with this priority.")


def complete_task(tasks):
    task = ask_for_task(tasks)
    if task == None:
        return
    if task["status"] == "Completed":
        print("Task is already completed.")
    else:
        task["status"] = "Completed"
        print("Task", task["id"], "marked as completed.")


def show_summary(tasks):
    total = len(tasks)
    done = 0
    for task in tasks:
        if task["status"] == "Completed":
            done = done + 1
    not_done = total - done

    print("--- Task Summary ---")
    print("Total tasks:", total)
    print("Pending tasks:", not_done)
    print("Completed tasks:", done)

    if total == 0:
        print("Completion percentage: 100%")
    else:
        percent = done / total * 100
        print(f"Completion percentage: {percent:.1f}%")


def main():
    tasks = []
    next_id = 1

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            next_id = add_task(tasks, next_id)
        elif choice == "2":
            edit_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            find_task(tasks)
        elif choice == "5":
            show_all_tasks(tasks)
        elif choice == "6":
            show_by_course(tasks)
        elif choice == "7":
            show_by_priority(tasks)
        elif choice == "8":
            complete_task(tasks)
        elif choice == "9":
            show_summary(tasks)
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Error: Invalid menu choice.")


main()
