import json

from assignment import AssignmentTracker
from constants import DATA_VERSION

TASKS_FILE = "assignments.json"
COURSES_FILE = "courses.json"

#------------------------
#Load JSON Files
#------------------------
def load_json(file_path, default_data):

    try:

        with open(file_path, "r") as file:

            data = json.load(file)

            return data

    except FileNotFoundError:

        save_json(file_path, default_data)

        return default_data

#--------------------------
#Save to JSON
#--------------------------
def save_json(file_path, data):

    with open(file_path, "w") as file:

        json.dump(data, file, indent=4)

#---------------------------
#Load Courses
#---------------------------
def load_courses():

    default_data = {
        "version": DATA_VERSION,
        "courses": {}
    }

    data = load_json(COURSES_FILE, default_data)

    return data["courses"]

#----------------------------
#Save Registered Courses
#----------------------------
def save_courses(courses):

    data = {
        "version": DATA_VERSION,
        "courses": courses
    }

    save_json(COURSES_FILE, data)

#----------------------------------------
#Load and reconstruct Assignment Objects
#----------------------------------------
def load_tasks():

    default_data = {
        "version": DATA_VERSION,
        "assignments": []
    }

    data = load_json(TASKS_FILE, default_data)

    tasks = {}

    for assignment_data in data["assignments"]:

        task = AssignmentTracker(
            assignment_id=assignment_data["id"],
            title=assignment_data["title"],
            due_date=assignment_data["due_date"],
            type=assignment_data["type"],
            course=assignment_data["course"],
            status=assignment_data["status"],
            priority=assignment_data["priority"],
            submitted_on=assignment_data["submitted_on"]
        )

        tasks[task.assignment_id] = task

    return tasks

#-------------------------------
# Save assignment objects
#-------------------------------
def save_tasks(tasks):

    assignment_list = []

    for task in tasks.values():

        assignment_data = task.to_dict()

        assignment_list.append(assignment_data)

    data = {
        "version": DATA_VERSION,
        "assignments": assignment_list
    }

    save_json(TASKS_FILE, data)
