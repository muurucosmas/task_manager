
# Import the functions we need from the task_utils.py module.
# These functions handle the actual task operations.
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)


# Main function: controls the flow of our Task Management System.
def main():

    # Keep running the program until the user chooses to exit.
    while True:

        # Display the application menu.
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        # Collect the user's choice.
        # input() returns a string.
        choice = input("Enter choice (1-5): ")

        # OPTION 1: Add a new task.
        if choice == "1":

            # Collect task information from the user.
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due date (YYYY-MM-DD): ")

            # Call the add_task function and pass the collected information.
            add_task(title, description, due_date)

        # OPTION 2: Mark an existing task as complete.
        elif choice == "2":

            try:
                # Ask the user for the task index.
                # Convert the input from a string to an integer.
                index = int(input("Task index: "))

                # Call the function to mark the selected task as complete.
                mark_task_as_complete(index)

            # Catch ValueError if the user enters something
            # that cannot be converted into an integer.
            except ValueError:
                print("Invalid input")

        # OPTION 3: View all pending tasks.
        elif choice == "3":

            # Call the function responsible for displaying pending tasks.
            view_pending_tasks()

        # OPTION 4: View task completion progress.
        elif choice == "4":

            # Calculate the current task completion progress.
            # Store the returned result in the progress variable.
            progress = calculate_progress()

            # Display the calculated progress.
            print(progress)

        # OPTION 5: Exit the application.
        elif choice == "5":

            # Inform the user that the program is closing.
            print("Exiting program...")

            # Stop the while loop.
            break

        # Handle choices that are not between 1 and 5.
        else:

            print("Invalid choice")


# Check whether this file is being executed directly.
# If it is, call the main() function to start the application.
if __name__ == "__main__":
    main()
