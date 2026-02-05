mport json
from datetime import datetime, timedelta

# DEFINE CONSTANTS FIRST
Data_File = "planner_data.json"

#-------- LOAD / SAVE ---------
def load_data():
    try:
        with open(Data_File, "r") as file:
            return json.load(file)
    except:
        return {}

def save_data(data):
    with open(Data_File, "w") as file:
        json.dump(data, file, indent=4)

def validate_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def login(data):
    username = input("Enter your username: ").lower()

    if username not in data:
        print("New user created.")
        data[username] = {"tasks": []}
    else:
        print(f"New profile created for {username}")
        save_data(data)

    return username

#--------- ADD TASK ---------
def add_task(tasks):
    title = input("Task name: ")
    category = input("Category (Class / assignment / Appointment / To-Do): ")
while True:
    due_date = input("Due date (YYYY-MM-DD): ")
    if validate_date(due_date):
        break
    print("Invalid date format. Try again silly.")

    task = {"title": title, "category": category, "due_date": due_date, "completed": False}

    tasks.append(task)
    save_data(task)
    print("Task added.")

#-------- VIEW TASKS ---------
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n Your Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "Y" if task["completed"] else "N"
        print(f"{i}. {task['title']} ({task['category']}) | Due: {task['due_date']} | {status}")

#-------- COMPLETE TASK ---------
def complete_task(tasks):
    view_tasks(tasks)
    choice = int(input("Mark which task as complete? #: ")) - 1

    if 0 <= choice < len(tasks):
        tasks[choice]["completed"] = True
        save_data(tasks)
        print("Task completed!")
    else:
        print("Invalid choice.")

def weekly_summary(tasks):
    today = datetime.today()
    week_end = today + timedelta(days=7)

    due_this_week = []
    completed = 0

    for task in tasks:
        due_date = datetime.strptime(task["due_date"], "%Y-%m-%d")

        if today <= due_date <= week_end:
            due_this_week.append(task)

        if task["completed"]:
            completed += 1

    print("\n Weekly Summary")
    print(f"Tasks due this week: {len(due_this_week)}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {len(tasks) - completed}")

    for task in due_this_week:
        status = "yes" if task["completed"] else "no"
        print(f"- {task['title']} | Due {task['due_date']} | {status}")

#--------- MAIN MENU ---------
def main():
    data = load_data()
    user = login(data)
    tasks = data[user]

    while True:
        print("\n=== Personal Planner ===")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Weekly summary")

        choice = input("choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            weekly_summary(tasks)
            break
        else:
            print("Invalid option")

main()


