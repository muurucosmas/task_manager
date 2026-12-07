
# Import validation functions from the validation.py module.
# These functions check whether the task information is valid.
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


# Create an empty list to store all tasks.
# Each task will be stored as a dictionary inside this list.
tasks = []


# FUNCTION 1: Add a new task.
# Parameters:
# title       -> The name of the task.
# description -> Details about the task.
# due_date    -> The task's deadline.
# tasks       -> The list where tasks will be stored.
def add_task(title, description, due_date, tasks=tasks):

    # Validate the information before creating the task.
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    # Create a dictionary representing one task.
    # Each key stores a specific piece of task information.
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False  # New tasks are incomplete by default.
    }

    # Add the newly created task dictionary to the tasks list.
    tasks.append(task)

    # Inform the user that the task was added successfully.
    print("Task added successfully!")


# FUNCTION 2: Mark a task as complete.
# index -> The position of the task in the list.
# tasks -> The list containing all tasks.
def mark_task_as_complete(index, tasks=tasks):

    # Check whether the tasks list is empty.
    if len(tasks) == 0:

        # No tasks exist to mark as complete.
        print("No tasks available.")
        return  # Stop executing this function.
    index -= 1

    # Check whether the provided index exists in the list.
    # The index must be greater than or equal to 0
    # and smaller than the total number of tasks.
    if 0 <= index < len(tasks):

        # Access the task at the given index.
        # Change its completed value from False to True.
        tasks[index]["completed"] = True

        print("Task marked as complete!")

    else:
        # Display an error if the index does not exist.
        print("Invalid task index.")


# FUNCTION 3: Display all pending tasks.
# A pending task is a task that has not been completed.
def view_pending_tasks(tasks=tasks):

    # Keep track of whether we have found any pending tasks.
    # Initially, we assume there are none.
    found = False

    # enumerate() gives us both the index and the task.
    # i represents the task's position.
    # task represents the task dictionary.
    for i, task in enumerate(tasks):

        # Check whether the current task is incomplete.
        if not task["completed"]:

            # Display the task's index, title and due date.
            print(f"{i}. {task['title']} - {task['due_date']}")

            # Update found because we have discovered a pending task.
            found = True

    # If found is still False, no pending tasks were discovered.
    if not found:
        print("No pending tasks.")


# FUNCTION 4: Calculate task completion progress.
# Returns the percentage of tasks that are completed.
def calculate_progress(tasks=tasks):

    # Check whether the list contains any tasks.
    if len(tasks) == 0:

        # Avoid dividing by zero.
        return 0

    # Initialize a counter to track completed tasks.
    completed = 0

    # Loop through every task in the tasks list.
    for task in tasks:

        # Check whether the current task is completed.
        if task["completed"]:

            # Increase the completed counter by 1.
            completed += 1

    # Calculate completion percentage.
    # Divide completed tasks by total tasks and multiply by 100.
    return (completed / len(tasks)) * 100
