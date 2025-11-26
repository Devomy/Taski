import os
import time

taskList = []


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def ascii_art():
    art = """

    ███        ▄████████    ▄████████    ▄█   ▄█▄  ▄█ 
▀█████████▄   ███    ███   ███    ███   ███ ▄███▀ ███ 
   ▀███▀▀██   ███    ███   ███    █▀    ███▐██▀   ███▌
    ███   ▀   ███    ███   ███         ▄█████▀    ███▌
    ███     ▀███████████ ▀███████████ ▀▀█████▄    ███▌
    ███       ███    ███          ███   ███▐██▄   ███ 
    ███       ███    ███    ▄█    ███   ███ ▀███▄ ███ 
   ▄████▀     ███    █▀   ▄████████▀    ███   ▀█▀ █▀  
                                        ▀             
                      by theom.dev
                         v0.1                  
"""
    print(art)


def menu():
    print("--------------------------------------------------")
    print("1. Add new task")
    print("2. Complete a task")
    print("3. Show your basket 🗑️")
    print("4. Clear basket")
    print("5. Quit")


def add_task():
    clear()
    print("--------------------------------------------------")
    task = input("Enter task:> ").strip()
    if task:
        taskList.append(task)
    else:
        print("Task cannot be empty.")


def show_tasks():
    clear()
    print("--------------------------------------------------")
    print("Basket 🛒")
    for i, task in enumerate(taskList, start=1):
        print(f"{i}. {task}")


def complete_task():
    clear()
    show_tasks()
    print("--------------------------------------------------")

    try:
        index = int(input("Enter task number to complete: "))
        if 1 <= index <= len(taskList):
            done = taskList.pop(index - 1)
            print(f"Task Completed: {done} ✅")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Enter a valid number.")


def clear_basket():
    clear()
    print("--------------------------------------------------")
    if taskList:
        print("Clearing basket...")
        time.sleep(1)
        taskList.clear()
        print("Basket Cleared 🗑️")
    else:
        print("Nothing to clear.")


def main():
    clear()
    print("Starting Taski...")
    time.sleep(1)
    clear()
    ascii_art()

    while True:
        menu()

        try:
            choice = int(input("Taski:> "))
        except ValueError:
            print("Invalid input. Enter a number.")
            continue

        if choice == 1:
            add_task()
            print(f"Tasks in basket: {len(taskList)}")

        elif choice == 2:
            if taskList:
                complete_task()
            else:
                print("No tasks to complete.")

        elif choice == 3:
            if taskList:
                show_tasks()
            else:
                print("No tasks in your basket.")

        elif choice == 4:
            show_tasks()
            clear_basket()

        elif choice == 5:
            print("Shutting down Taski...")
            time.sleep(1)
            break

        else:
            print("Enter a valid option.")


if __name__ == "__main__":
    main()
