from storage import save_courses

#---------------------
#Display courses
#---------------------
def view_courses(courses):
    print("\n----------Registered Courses---------")

    if not courses:
        print("No courses are currently registered.")
        return

    for course_code, course_info, in courses.items():
        print("-" * 40)
        print("Course Code: ", course_code)
        print("Course Name: ", course_info["name"])
        print("Instructor: ", course_info["instructor"])

    print("-" * 40)

#---------------------
#Add courses
#---------------------
def add_course (courses):
    print("\n---------- Add new Course --------")

    course_code = input ("Enter course code: ").strip().upper()

    if not course_code:
        print("Course code cannot be empty.")
        return

    if course_code in courses:
        print("This course already exists.")
        return

    name = input("Enter course name: ").strip()
    instructor = input("Enter instructor name: ").strip()

    if not name or not instructor:
        print("Course information cannot be empty")
        return

    courses[course_code] = {
    "name": name,
    "instructor": instructor
    }

    save_courses(courses)

    print("Course successfully added.")



#---------------------
#Course selection menu
#---------------------
def select_course (courses):
    if not courses:
        print("No courses availible")
        return None

    course_codes = list(courses.keys())

    while True:

        print("\n----- Select a Course -----")

        for index, code in enumerate(course_codes, start=1):

            print(f"{index}. {code} - {courses[code]['name']}")

        print("0. Cancel")

        try:

            choice = int(input("Enter selection: "))

            if choice == 0:
                return None

            elif 1 <= choice <= len(course_codes):
                return course_codes[choice - 1]

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a valid number.")

#---------------------
#Editing course
#---------------------
def edit_course(courses):

    course_code = select_course(courses)

    if course_code is None:
        return

    while True:

        print("\n----- Edit Course -----")
        print("Course Code:", course_code)
        print("Course Name:", courses[course_code]["name"])
        print("Instructor:", courses[course_code]["instructor"])

        print("\n1. Change Course Name")
        print("2. Change Instructor")
        print("3. Return to Course Menu")

        choice = input("Enter selection: ")

        if choice == "1":

            new_name = input("Enter new course name: ").strip()

            if new_name:

                courses[course_code]["name"] = new_name

                save_courses(courses)

                print("Course name updated.")

            else:

                print("Course name cannot be empty.")


        elif choice == "2":

            new_instructor = input("Enter instructor name: ").strip()

            if new_instructor:

                courses[course_code]["instructor"] = new_instructor

                save_courses(courses)

                print("Instructor updated.")

            else:

                print("Instructor name cannot be empty.")

        elif choice == "3":
            break

        else:
            print("Invalid selection")

#---------------------
#Deleting a course
#---------------------
def remove_course(courses, tasks):

    course_code = select_course(courses)

    if course_code is None:
        return

    for task in tasks.values():

        if task.course == course_code:

            print("This course cannot be removed.")
            print("Assignments are still associated with it.")

            return

    confirm = input("Remove this course? (Y/N): ").upper()

    if confirm == "Y":

        del courses[course_code]

        save_courses(courses)

        print("Course successfully removed.")

    else:

        print("Course removal cancelled.")

#---------------------
#Course Management Menu
#---------------------
def manage_courses(courses, tasks):

    while True:

        print("\n==============================")
        print("      COURSE MANAGEMENT")
        print("==============================")

        print("1. View All Courses")
        print("2. Add New Course")
        print("3. Edit Existing Course")
        print("4. Remove Course")
        print("5. Return to Main Menu")

        choice = input("\nEnter selection: ")

        if choice == "1":
            view_courses(courses)

        elif choice == "2":
            add_course(courses)

        elif choice == "3":
            edit_course(courses)

        elif choice == "4":
            remove_course(courses, tasks)

        elif choice == "5":
            break

        else:
            print("Invalid selection. Please try again.")

