DATA_VERSION = 1

#===============================
# Assignment Tracker Constants
#===============================

# Assignemnt Statuses
statuses = {
    "TODO": {
        "label": "Not Started",
        "is_complete": False
    },
    "PROG": {
        "label": "In Progress",
        "is_complete": False
    },
    "DONE": {
        "label": "Turned In",
        "is_complete": True
    }
}


# Assignment Priority Levels
priorities = [
    "None",
    "Low",
    "Medium",
    "High"
]


# Assignment Types
assignment_types = [
    "Assignment",
    "Lab",
    "Discussion",
    "Quiz",
    "Project",
    "Presentation",
    "Final",
    "Midterm"
]


# Standard Date Format
DATE_FORMAT = "%Y-%m-%d"


# Default Assignment Values
DEFAULT_STATUS = "TODO"
DEFAULT_PRIORITY = "None"