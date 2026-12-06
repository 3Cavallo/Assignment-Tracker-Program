from datetime import datetime

from assignment import AssignmentTracker

from constants import (
    statuses,
    priorities,
    assignment_types,
    DATE_FORMAT,
    DEFAULT_STATUS,
    DEFAULT_PRIORITY
)

from course_manager import select_course
from storage import save_tasks

#-------------------------------
#Reusable Selection Menu
#-------------------------------
def select_option(title, options):

    if not options:
        print("No options available.")
        return None

    while True:

        print(f"\n----- {title} -----")

        for index, option in enumerate(options, start=1):

            print(f"{index}. {option}")

        print("0. Cancel")

        try:

            choice = int(input("Enter selection: "))

            if choice == 0:
                return None

            elif 1 <= choice <= len(options):
                return options[choice - 1]

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a valid number.")

#-------------------------------
#Priority Selection
#-------------------------------
def select_priority():

    return select_option("Select Priority", priorities)

#-------------------------------
#Assignment Type Selection
#-------------------------------
def select_type():

    return select_option("Select Assignment Type", assignment_types)

#-------------------------------
#Status Selection
#-------------------------------
def select_status():

    status_labels = []

    for code in statuses:

        status_labels.append(statuses[code]["label"])

    selected_label = select_option(
        "Select Assignment Status", status_labels
    )

    if selected_label is None:
        return None

    for code in statuses:

        if statuses[code]["label"] == selected_label:

            return code

#-------------------------------
#Display Registered Assignments
#-------------------------------
def view_assignments(tasks, courses):

    print("\n----- Registered Assignments -----")

    if not tasks:

        print("No assignments are currently registered.")
        return

    for task in tasks.values():

        task.display_info(courses)

#-------------------------------
#Assignment Selection Menu
#-------------------------------
def select_assignment(tasks):

    if not tasks:

        print("No assignments are available.")
        return None

    assignment_ids = list(tasks.keys())

    while True:

        print("\n----- Select an Assignment -----")

        for index, assignment_id in enumerate(
            assignment_ids, start=1
        ):

            task = tasks[assignment_id]

            print(
                f"{index}. {task.title} - "
                f"{task.course} - {task.due_date}"
            )

        print("0. Cancel")

        try:

            choice = int(input("Enter selection: "))

            if choice == 0:
                return None

            elif 1 <= choice <= len(assignment_ids):

                return assignment_ids[choice - 1]

            else:
                print("Invalid selection.")

        except ValueError:

            print("Please enter a valid number.")


#-------------------------------
#Add New Assignment
#-------------------------------
def add_assignment(tasks, courses):

    print("\n----- Add New Assignment -----")

    if not courses:

        print("You must register a course first.")
        return

    title = input("Enter assignment title: ").strip()

    if not title:

        print("Assignment title cannot be empty.")
        return

    while True:

        due_date = input(
            "Enter due date (YYYY-MM-DD): "
        ).strip()

        try:

            valid_date = datetime.strptime(
                due_date, DATE_FORMAT
            )

            due_date = valid_date.strftime(DATE_FORMAT)

            break

        except ValueError:

            print("Invalid date. Please use YYYY-MM-DD.")

    course = select_course(courses)

    if course is None:
        return

    assignment_type = select_type()

    if assignment_type is None:
        return

    priority = select_priority()

    if priority is None:
        return

    #--------------------------
    #Generate assignment ID
    #--------------------------
    if not tasks:

        assignment_id = 1

    else:

        assignment_id = max(tasks.keys()) + 1

    #---------------------------
    #Create assignment object
    #---------------------------
    task = AssignmentTracker(
        assignment_id=assignment_id,
        title=title,
        due_date=due_date,
        type=assignment_type,
        course=course,
        status=DEFAULT_STATUS,
        priority=priority,
        submitted_on=None
    )

    #Add object to assignment dictionary
    tasks[assignment_id] = task

    #Save updated assignments
    save_tasks(tasks)

    print("Assignment successfully added.")

#-------------------------------
#Edit Existing Assignment
#-------------------------------
def edit_assignment(tasks, courses):

    assignment_id = select_assignment(tasks)

    if assignment_id is None:
        return

    task = tasks[assignment_id]

    while True:

        print("\n----- Edit Assignment -----")

        task.display_info(courses)

        print("1. Change Assignment Title")
        print("2. Change Due Date")
        print("3. Change Course")
        print("4. Change Assignment Type")
        print("5. Change Status")
        print("6. Change Priority")
        print("7. Return to Assignment Menu")

        choice = input("Enter selection: ")

        try:

            if choice == "1":

                new_title = input(
                    "Enter new assignment title: "
                )

                task.change_name(new_title)

            elif choice == "2":

                new_date = input(
                    "Enter new due date (YYYY-MM-DD): "
                )

                task.change_dueDate(new_date)

            elif choice == "3":

                new_course = select_course(courses)

                if new_course is None:
                    continue

                task.change_class(new_course, courses)

            elif choice == "4":

                new_type = select_type()

                if new_type is None:
                    continue

                task.change_type(new_type)

            elif choice == "5":

                new_status = select_status()

                if new_status is None:
                    continue

                task.change_status(new_status)

            elif choice == "6":

                new_priority = select_priority()

                if new_priority is None:
                    continue

                task.change_priority(new_priority)

            elif choice == "7":

                break

            else:

                print("Invalid selection.")
                continue

        except ValueError as error:

            print("Unable to update assignment:", error)
            continue

        save_tasks(tasks)

        print("Assignment successfully updated.")

#-------------------------------
#Remove Assignment
#-------------------------------
def remove_assignment(tasks, courses):

    assignment_id = select_assignment(tasks)

    if assignment_id is None:
        return

    task = tasks[assignment_id]

    print("\n----- Remove Assignment -----")

    task.display_info(courses)

    confirm = input(
        "Remove this assignment? (Y/N): "
    ).strip().upper()

    if confirm == "Y":

        del tasks[assignment_id]

        save_tasks(tasks)

        print("Assignment successfully removed.")

    else:

        print("Assignment removal cancelled.")

#--------------------------------
#Quick Assignment Status Update
#--------------------------------
def update_assignment(tasks, courses):

    print("\n----- Update Assignment Status -----")

    assignment_id = select_assignment(tasks)

    if assignment_id is None:
        return

    task = tasks[assignment_id]

    task.display_info(courses)

    new_status = select_status()

    if new_status is None:
        return

    try:

        task.change_status(new_status)

    except ValueError as error:

        print("Unable to update status:", error)
        return

    save_tasks(tasks)

    print("Assignment status successfully updated.")

#-------------------------------
#Assignment Management Menu
#-------------------------------
def manage_assignments(tasks, courses):

    while True:

        print("\n================================")
        print("     ASSIGNMENT MANAGEMENT")
        print("================================")

        print("1. View All Assignments")
        print("2. Add New Assignment")
        print("3. Edit Existing Assignment")
        print("4. Remove Assignment")
        print("5. Return to Main Menu")

        choice = input("\nEnter selection: ")

        if choice == "1":

            view_assignments(tasks, courses)

        elif choice == "2":

            add_assignment(tasks, courses)

        elif choice == "3":

            edit_assignment(tasks, courses)

        elif choice == "4":

            remove_assignment(tasks, courses)

        elif choice == "5":

            break

        else:

            print("Invalid selection. Please try again.")