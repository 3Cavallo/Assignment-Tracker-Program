from datetime import datetime, timedelta
from constants import statuses, priorities, DATE_FORMAT
from course_manager import select_course

#---------------------------
#Seaching by course
#---------------------------
def search_course(tasks, courses):

    print("\n----- Search by Course -----")

    course_code = select_course(courses)

    if course_code is None:
        return

    found = False

    for task in tasks.values():

        if task.course == course_code:

            task.display_info(courses)
            found = True

    if not found:
        print("No assignments found for this course.")

#-------------------------------
#Seach by Date Range
#-------------------------------
def search_date(tasks, courses):

    print("\n----- Search by Date Range -----")

    try:

        start_input = input("Enter start date (YYYY-MM-DD): ")
        end_input = input("Enter end date (YYYY-MM-DD): ")

        start_date = datetime.strptime(
            start_input, DATE_FORMAT
        ).date()

        end_date = datetime.strptime(
            end_input, DATE_FORMAT
        ).date()

    except ValueError:

        print("Invalid date. Please use YYYY-MM-DD.")
        return

    if start_date > end_date:
        print("Start date cannot be after the end date.")
        return

    found = False

    for task in tasks.values():

        due_date = datetime.strptime(
            task.due_date, DATE_FORMAT
        ).date()

        if start_date <= due_date <= end_date:

            task.display_info(courses)
            found = True

    if not found:
        print("No assignments found within this date range.")

#-----------------------
#Search by Status
#-----------------------
def search_status(tasks, courses):

    status_codes = list(statuses.keys())

    while True:

        print("\n----- Search by Status -----")

        for index, code in enumerate(status_codes, start=1):

            print(f"{index}. {statuses[code]['label']}")

        print("0. Cancel")

        try:

            choice = int(input("Enter selection: "))

            if choice == 0:
                return

            elif 1 <= choice <= len(status_codes):

                selected_status = status_codes[choice - 1]
                break

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a valid number.")

    found = False

    for task in tasks.values():

        if task.status == selected_status:

            task.display_info(courses)
            found = True

    if not found:
        print("No assignments found with this status.")

#---------------------
#Seach by Priority
#---------------------
def search_priority(tasks, courses):

    while True:

        print("\n----- Search by Priority -----")

        for index, priority in enumerate(priorities, start=1):

            print(f"{index}. {priority}")

        print("0. Cancel")

        try:

            choice = int(input("Enter selection: "))

            if choice == 0:
                return

            elif 1 <= choice <= len(priorities):

                selected_priority = priorities[choice - 1]
                break

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a valid number.")

    found = False

    for task in tasks.values():

        if task.priority == selected_priority:

            task.display_info(courses)
            found = True

    if not found:
        print("No assignments found with this priority.")

#-----------------------------
#Display OverDue Assignments
#-----------------------------
def overdue_assignments(tasks, courses):

    print("\n----- Overdue Assignments -----")

    today = datetime.now().date()

    found = False

    for task in tasks.values():

        if task.is_overdue(today):

            task.display_info(courses)
            found = True

    if not found:
        print("There are no overdue assignments.")

#----------------------------------
#Display Assignment Stats
#----------------------------------
def assignment_summary(tasks):

    print("\n----- Assignment Summary -----")

    total = len(tasks)

    not_started = 0
    in_progress = 0
    completed = 0
    overdue = 0

    today = datetime.now().date()

    for task in tasks.values():

        if task.status == "TODO":
            not_started += 1

        elif task.status == "PROG":
            in_progress += 1

        elif task.is_complete():
            completed += 1

        if task.is_overdue(today):
            overdue += 1

    if total > 0:
        completion_rate = (completed / total) * 100

    else:
        completion_rate = 0

    print("Total Assignments:", total)
    print("Not Started:", not_started)
    print("In Progress:", in_progress)
    print("Completed:", completed)
    print("Overdue:", overdue)
    print(f"Completion Rate: {completion_rate:.1f}%")

#--------------------------------
#Display Upcoming Assignments
#--------------------------------
def due_assignments(tasks, courses):

    print("\n----- Assignments Coming Due -----")

    today = datetime.now().date()

    end_date = today + timedelta(days=7)

    found = False

    for task in tasks.values():

        due_date = datetime.strptime(
            task.due_date, DATE_FORMAT
        ).date()

        if today <= due_date <= end_date:

            if not task.is_complete():

                task.display_info(courses)

                found = True

    if not found:

        print("No incomplete assignments coming due.")

#------------------------------
#Reports Management Menu
#------------------------------
def reports_menu(tasks, courses):

    while True:

        print("\n================================")
        print("       ASSIGNMENT REPORTS")
        print("================================")

        print("1. Search by Course")
        print("2. Search by Date Range")
        print("3. Search by Status")
        print("4. Search by Priority")
        print("5. View Overdue Assignments")
        print("6. View Assignment Summary")
        print("7. Return to Main Menu")

        choice = input("\nEnter selection: ")

        if choice == "1":
            search_course(tasks, courses)

        elif choice == "2":
            search_date(tasks, courses)

        elif choice == "3":
            search_status(tasks, courses)

        elif choice == "4":
            search_priority(tasks, courses)

        elif choice == "5":
            overdue_assignments(tasks, courses)

        elif choice == "6":
            assignment_summary(tasks)

        elif choice == "7":
            break

        else:
            print("Invalid selection. Please try again.")