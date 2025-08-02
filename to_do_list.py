from datetime import date

def main():
    tasks = []

    while True:
        print("\n======== TO-DO-LIST MENU =======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as done")
        print("5. Delete Task")
        print("6. Exit")

        try:
            userchoice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if userchoice == 1:
            add_task(tasks)
        elif userchoice == 2:
            view_tasks(tasks)
        elif userchoice == 3:
            update_task(tasks)
        elif userchoice == 4:
            mark_as_done(tasks)
        elif userchoice == 5:
            delete_task(tasks)
        elif userchoice == 6:
            print("Thank you for using TO-DO-LIST!")
            break
        else:
            print("Invalid choice, select from the menu above.")


def add_task(tasks):
    print("\n+++++++ ADD TASK +++++++")

    name = input("Enter your task name: ").strip()
    description = input("Enter task's description: ").strip()
    created_date = date.today().isoformat()
    due_date = input("Enter due date (DD-MM-YYYY): ").strip()

    task = {
        "Task": name,
        "Description": description,
        "Created on": created_date,
        "Due Date": due_date,
        "Status": "pending"
    }

    tasks.append(task)
    print(f"Task '{name}' added successfully!")


def view_tasks(tasks):
    print("\n+++++++ VIEW TASKS +++++++")

    if not tasks:
        print("No tasks found.")
        return

    print("\nNo  | Task              | Status   | Created On   | Due Date")
    print("-" * 65)

    for i, task in enumerate(tasks, start=1):
        print(f"{i:<4}| {task['Task'][:15]:<17}| {task.get('Status', 'pending'):<9}| {task['Created on']} | {task['Due Date']}")


def update_task(tasks):
    print("\n+++++++ UPDATE TASK +++++++")

    if not tasks:
        print("No tasks found.")
        return

    view_tasks(tasks)

    task_num = int(input("\nEnter the task number to update: "))
    if task_num < 1 or task_num > len(tasks):
        print("Invalid Task Number!")
        return


    task = tasks[task_num - 1]

    print("\nLeave input blank to keep existing value")

    new_name = input(f"Current Name: {task['Task']}\nNew Name: ").strip()
    new_description = input(f"Current Description: {task['Description']}\nNew Description: ").strip()
    new_due_date = input(f"Current Due Date: {task['Due Date']}\nNew Due Date: ").strip()

    if new_name:
        task['Task'] = new_name
    if new_description:
        task['Description'] = new_description
    if new_due_date:
        task['Due Date'] = new_due_date

    print(f"Task {task_num} updated successfully!")


def mark_as_done(tasks):
    print("\n+++++++ MARK TASK AS DONE +++++++")

    if not tasks:
        print("No tasks available.")
        return

    view_tasks(tasks)

    task_num = int(input("Enter task number to mark as done: "))
    if task_num < 1 or task_num > len(tasks):
        print("Invalid Task Number!")
        return

    task = tasks[task_num - 1]

    if task.get('Status') == "done":
        print("This task is already marked as done.")
    else:
        task['Status'] = "done"
        print(f"Task '{task['Task']}' marked as done.")


def delete_task(tasks):
    print("\n+++++++ DELETE TASK +++++++")

    if not tasks:
        print("No tasks available to delete.")
        return

    view_tasks(tasks)

    
    task_num = int(input("\nEnter the task number to delete: "))
    if task_num < 1 or task_num > len(tasks):
        print("Invalid task number.")
        return


    confirm = input(f"Are you sure you want to delete task '{tasks[task_num - 1]['Task']}'? (y/n): ").lower()
    if confirm == 'y':
        removed_task = tasks.pop(task_num - 1)
        print(f"Task '{removed_task['Task']}' deleted successfully.")
    else:
        print("Task deletion cancelled.")


main()
