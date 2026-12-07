
# Import datetime to help us validate dates.
from datetime import datetime


# FUNCTION 1: Validate the task title.
def validate_task_title(title):

    # Check whether the title is empty.
    if len(title) == 0:

        # Raise an error if the title is empty.
        raise ValueError("Invalid title")

    # Return True if the title passes validation.
    return True


# FUNCTION 2: Validate the task description.
def validate_task_description(description):

    # Check whether the description is empty.
    if len(description) == 0:

        # Raise an error if the description is empty.
        raise ValueError("Invalid description")

    # Check whether the description exceeds 500 characters.
    if len(description) > 500:

        # Raise an error if the description is too long.
        raise ValueError("Description too long")

    # Return True if the description passes validation.
    return True


# FUNCTION 3: Validate the task due date.
def validate_due_date(due_date):

    try:
        # Attempt to convert the date string into a datetime object.
        # The expected format is Year-Month-Day.
        # Example: 2026-12-10
        datetime.strptime(due_date, "%Y-%m-%d")

        # Return True if the date is valid.
        return True

    except ValueError:

        # Catch invalid dates or incorrect date formats.
        # Raise a new error with a helpful message.
        raise ValueError("Invalid date format! Use YYYY-MM-DD")
