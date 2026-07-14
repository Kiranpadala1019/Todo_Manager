# main.py

from manager import TaskManager


def menu():

    manager = TaskManager()

    while True:

        print("\n========== TODO MANAGER ==========")

        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            title = input("Enter task title: ")

            manager.add_task(title)

        elif choice == "2":

            manager.view_tasks()

        elif choice == "3":

            manager.view_tasks()

            try:

                number = int(input("Enter task number: "))

                manager.complete_task(number - 1)

            except ValueError:

                print("Please enter a valid number.")

        elif choice == "4":

            manager.view_tasks()

            try:

                number = int(input("Enter task number: "))

                manager.delete_task(number - 1)

            except ValueError:

                print("Please enter a valid number.")

        elif choice == "5":

            print("Thank you!")

            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    menu()