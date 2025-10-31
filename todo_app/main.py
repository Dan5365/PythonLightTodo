import json
import os
from dataclasses import dataclass
from enum import Enum
from typing import Optional


@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False


class Filter(Enum):
    ALL = "all"
    DONE = "done"
    TODO = "todo"


def read_json():
    if not os.path.exists("../tasks/tasks.json"):
        return []
    try:
        with open("../tasks/tasks.json", "r", encoding="utf-8") as file:
            content = json.load(file)
            return content if content else []
    except json.decoder.JSONDecodeError:
        return []


arr_tasks = read_json()


def save_tasks():
    with open("../tasks/tasks.json", "w", encoding="utf-8") as file:
        json.dump(arr_tasks, file, ensure_ascii=False, indent=4)


def add_task():
    title = input("write a title: ")
    description = input("write a description: ")
    status_input = input("is task completed? (y/n) ").strip().lower()
    completed = True if status_input == "y" else False

    task_id = len(arr_tasks) + 1
    new_task = {
        "id": task_id,
        "title": title,
        "description": description,
        "completed": completed
    }
    arr_tasks.append(new_task)
    save_tasks()
    return f"Task {task_id}: {title} has been added"


def edit_task():
    get_id = int(input("choose task id: "))
    task_to_edit = None
    for task in arr_tasks:
        if task["id"] == get_id:
            task_to_edit = task
            break

    if not task_to_edit:
        print("Task with this ID not found.")
        return

    print("Choose what to change:")
    print("1. Only Title")
    print("2. Only Description")
    print("3. Both")

    choice = int(input("Enter a number: "))
    if choice == 1:
        selected_number = 1
    elif choice == 2:
        selected_number = 2
    elif choice == 3:
        selected_number = 3
    else:
        print("Введите корректный номер")
        selected_number = 1

    if selected_number == 1:
        new_title = input(f"Enter new title, (current: {task_to_edit['title']})")
        task_to_edit['title'] = new_title
        status_input = input(f"Is the task completed? (y/n) ").strip().lower()
        if status_input:
            task_to_edit['completed'] = status_input == "y"
        print(f"Title was changed to {new_title}")
        save_tasks()
    elif selected_number == 2:
        new_description = input(f"Enter new description, (current: {task_to_edit['title']['description']})")
        task_to_edit['description'] = new_description
        status_input = input(f"Is the task completed? (y/n) ").strip().lower()
        if status_input:
            task_to_edit['completed'] = status_input == "y"
        print(f"Description was changed to {new_description}")
        save_tasks()
    elif selected_number == 3:
        new_title = input(f"Enter new title, (current: {task_to_edit['title']['title']})")
        task_to_edit['title'] = new_title
        new_description = input(f"Enter new description, (current: {task_to_edit['description']})")
        task_to_edit['description'] = new_description
        status_input = input(f"Is the task completed? (y/n) ").strip().lower()
        if status_input:
            task_to_edit['completed'] = status_input == "y"
        print(f"title and description was changed to {new_title} and {new_description}")
        save_tasks()


def delete_task():
    get_id = int(input("choose task id "))
    for task in arr_tasks:
        if task["id"] == get_id:
            confirm = input(f"Are you sure you wanna delete {task['title']} (y/n) ").strip().lower()
            if confirm == "y":
                arr_tasks.remove(task)

                for index, t in enumerate(arr_tasks, start=1):
                    t["id"] = index
                save_tasks()
            break



def filter_tasks(arr_tasks):
    print("Choose filter:")
    print("1. All tasks")
    print("2. Only done")
    print("3. Only todo")

    choice = int(input("Enter a number: "))
    if choice == 1:
        selected_filter = Filter.ALL
    elif choice == 2:
        selected_filter = Filter.DONE
    elif choice == 3:
        selected_filter = Filter.TODO
    else:
        print("Enter a valid number")
        selected_filter = Filter.ALL

    if selected_filter == Filter.ALL:
        filtered = arr_tasks
    elif selected_filter == Filter.DONE:
        filtered = [t for t in arr_tasks if t["completed"]]
    elif selected_filter == Filter.TODO:
        filtered = [t for t in arr_tasks if not t["completed"]]
    else:
        filtered = []

    if not filtered:
        print("Нет задач для выбранного фильтра.")
    else:
        for task in filtered:
            status = "Completed!" if task["completed"] else "Not Completed"
            print(f"{task['id']}. {task['title']} ({status}) - {task.get('description', '')}")


def set_complete_or_todo():
    get_id = int(input("choose task id "))
    status_input = input("is task completed? (y/n) ").strip().lower()
    completed = True if status_input == "y" else False
    for task in arr_tasks:
        if task["id"] == get_id:
            task["completed"] = completed
            save_tasks()
            return


def main_menu():
    while True:
        print("\n===Welcome to my ToDo App ===")
        print("\n Created by Danmur")
        print("1. Add task")
        print("2. Edit task")
        print("3. Delete task")
        print("4. Filter tasks")
        print("5. Show all tasks")
        print("6. Edit status of task")
        print("7. Exit")

        choice = input("Enter a number: ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            edit_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            filter_tasks(arr_tasks)
        elif choice == "5":
            for task in arr_tasks:
                status = "Completed!" if task["completed"] else "Not Completed"
                print(f"{task['id']}. {task['title']} ({status}) - {task.get('description', '')}")
        elif choice == "6":
            set_complete_or_todo()
        elif choice == "7":
            save_tasks()
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


main_menu()
