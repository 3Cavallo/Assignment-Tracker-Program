#--------------------------------
#Import Program Modules
#--------------------------------
from storage import load_courses, load_tasks

from course_manager import manage_courses

from assignment_manager import (
    add_assignment,
    view_assignments,
    update_assignment,
    manage_assignments
)

from reports import (
    search_course,
    due_assignments,
    assignment_summary,
    reports_menu
)

#--------------------------------
#Display Menu
#--------------------------------
def show_menu():
    print()
    print("=== Assignment Tracker ===")
    print("1. Add an Assignment")
    print("2. Course Management")
    print("3. View ALL Assignments")
    print("4. Search Assignments by Course")
    print("5. Assignments Coming Due")
    print("6. Update Assignment Status")
    print("7. Assignment Management")
    print("8. Current Assignment Overview")
    print("9. Reports and Advanced Search")
    print("10. Exit")
    print()
    print("-" * 40)


#--------------------------------
#Main Program
#--------------------------------
def main():

    #-------------------------------
    #Load saved program information
    #-------------------------------
    courses = load_courses()
    tasks = load_tasks()

    while True:

        show_menu()

        choice = input(
            "\nEnter your choice (1-10): "
        ).strip()

        if choice == "1":

            add_assignment(tasks, courses)

        elif choice == "2":

            manage_courses(courses, tasks)

        elif choice == "3":

            view_assignments(tasks, courses)

        elif choice == "4":

            search_course(tasks, courses)

        elif choice == "5":

            due_assignments(tasks, courses)

        elif choice == "6":

            update_assignment(tasks, courses)

        elif choice == "7":

            manage_assignments(tasks, courses)

        elif choice == "8":

            assignment_summary(tasks)

        elif choice == "9":

            reports_menu(tasks, courses)

        elif choice == "10":

            print("Keep up the Hard Work! Goodbye!")
            break

        else:

            print("Invalid selection. Please choose 1-10.")

#--------------------------------
#Start Program
#--------------------------------
if __name__ == "__main__":

    main()