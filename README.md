# Assignment Tracker

*A Centralized Academic Management Application*
## About the Project

The Assignment Tracker is a Python-based, menu-driven application designed to help students organize courses, manage assignments, monitor deadlines, and track academic progress within a single centralized system.

The application automatically saves information using local JSON files, allowing users to maintain their academic records between sessions.

## Installation and Setup

### Requirements

- Python 3 installed on your computer.

- A terminal, command prompt, or development environment such as Visual Studio Code.

- No additional packages are required to run the application.

### Getting Started

1. Download or clone this repository from GitHub.

2. Extract the downloaded ZIP file, if applicable.

3. Open the project folder in your preferred development environment or terminal.

4. Navigate to the folder containing main.py.

5. Run the following command:

```bash
python main.py
```

> [!NOTE]
> The application will automatically generate the required
> JSON storage files if they do not already exist.

## How to Use the Application

### Registering Your First Course

Before creating an assignment, you must register at least one course.

1. Select Course Management from the main menu.

2. Select the option to add a new course.

3. Enter the course code.

4. Enter the course name.

5. Enter the instructor's name.

6. Return to the main menu.

### Creating an Assignment

1. Select Add an Assignment from the main menu.

2. Enter the assignment title.

3. Enter the due date using the YYYY-MM-DD format.

4. Select the associated course.

5. Select the assignment type.

6. Select the priority level.

The assignment will automatically be saved with a status of Not Started.

### Managing Your Assignments

As you progress through your coursework, you can:


- Update assignment completion statuses.

- Modify existing assignment information.

- Change due dates and priority levels.

- Search assignments by course, date range, status, or priority.

- Review upcoming and overdue assignments.

- View overall academic progress and completion statistics.

- Remove assignments that are no longer needed.
  

Assignments marked as Turned In will automatically receive a submission date.

## Saving Your Information

Course and assignment information is automatically saved when records are added, modified, or removed.

The application maintains two local storage files:

- assignments.json — Stores assignment information.

- courses.json — Stores registered course information.

> [!IMPORTANT]
> Always launch the application from the same project directory
> to ensure your saved information is accessible. Regular backups
> of the JSON files are recommended to prevent accidental data loss.


## Project Files

The application is organized into seven Python modules, each responsible for a specific area of functionality.

| File | Purpose |
| --- | --- |
| `main.py` | Application entry point and main navigation menu. |
| `constants.py` | Stores predefined statuses, priorities, assignment types, and formatting values. |
| `assignment.py` | Defines assignment objects and handles assignment behavior, modification, and validation. |
| `assignment_manager.py` | Handles assignment management, selection menus, and user interactions. |
| `course_manager.py` | Handles course registration, modification, deletion, and selection. |
| `reports.py` | Handles searching, filtering, deadline monitoring, and progress reporting. |
| `storage.py` | Handles reading and writing JSON data. |
| `README.md` | Application documentation and user guide. |
