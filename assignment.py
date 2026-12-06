from datetime import datetime

from constants import (
    statuses,
    priorities,
    assignment_types,
    DATE_FORMAT,
    DEFAULT_STATUS,
    DEFAULT_PRIORITY
)

class AssignmentTracker:

    def __init__(self, assignment_id, title, due_date,
                 type, course, status=DEFAULT_STATUS,
                 priority=DEFAULT_PRIORITY,
                 submitted_on=None):

        self.assignment_id = assignment_id
        self.title = title
        self.due_date = due_date
        self.type = type
        self.course = course
        self.status = status
        self.priority = priority
        self.submitted_on = submitted_on

#-------------------------------
#Display Assignment Information
#-------------------------------
    def display_info(self, courses):

        course_name = courses[self.course]["name"]

        status_label = statuses[self.status]["label"]

        print("-" * 40)
        print("Assignment ID:", self.assignment_id)
        print("Assignment:", self.title)
        print("Course:", f"{self.course} - {course_name}")
        print("Due Date:", self.due_date)
        print("Type:", self.type)
        print("Status:", status_label)
        print("Priority:", self.priority)
        print("Submitted On:", self.submitted_on)
        print("-" * 40)

#=======================================
# Assignment Editing Methods
#=======================================

    def change_name(self, name):
        if not name.strip():
            raise ValueError("Assignment cannot be empty.")

        self.title = name.strip()

    def change_dueDate(self, date):
        self.due_date = datetime.strptime(
            date, DATE_FORMAT
            ).strftime(DATE_FORMAT)

    def change_class(self, course, courses):
        if course not in courses:
            raise ValueError("Invalid course selection.")

        self.course = course

    def change_status(self, progress):
        if progress not in statuses:
            raise ValueError("Invalid status selection.")

        self.status = progress

        if statuses[progress]["is_complete"]:
            self.submitted_on = datetime.now().strftime(
            DATE_FORMAT
            )

        else:
            self.submitted_on = None

    def change_priority(self, priority_level):
        if priority_level not in priorities:
            raise ValueError("Invalid Priority selection.")

        self.priority = priority_level

    def change_type(self, assignment_type):
        if assignment_type not in assignment_types:
            raise ValueError("Invalid Assignment type.")

        self.type = assignment_type

#-------------------------------
#Convert Assignment to Dictionary
#-------------------------------
    def to_dict(self):

        return {
            "id": self.assignment_id,
            "title": self.title,
            "due_date": self.due_date,
            "type": self.type,
            "course": self.course,
            "status": self.status,
            "priority": self.priority,
            "submitted_on": self.submitted_on
        }

#-------------------------------
#Check Assignment Completion
#-------------------------------
    def is_complete(self):

        return statuses[self.status]["is_complete"]

#-------------------------------
#Check Overdue Assignments
#-------------------------------
    def is_overdue(self, today):

        due_date = datetime.strptime(
            self.due_date, DATE_FORMAT
        ).date()

        if self.is_complete():

            return False

        elif due_date < today:

            return True

        else:

            return False
