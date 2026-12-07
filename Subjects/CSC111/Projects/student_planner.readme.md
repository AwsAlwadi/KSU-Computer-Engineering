# 📚 Student Planner (CLI Task Manager)

A clean, interactive, and user-friendly **Command-Line Interface (CLI)** task management application built with Python. **Student Planner** is designed to help students organize their academic workload, track assignments by course and priority, and monitor their overall completion progress.

---

## ✨ Key Features

* **Full Task Management (CRUD):** Easily **Add**, **Edit**, **Delete**, and **Search** for tasks using auto-incremented unique Task IDs.
* **Smart Filtering:** Filter and view tasks specifically by **Course Name** (case-insensitive) or **Priority Level** (`High`, `Medium`, `Low`).
* **Status Tracking & Summary:** Mark tasks as `Completed` and view a real-time statistical summary showing total tasks, pending vs. completed counts, and overall completion percentage.
* **Robust Input Validation:** Built-in checks ensure that text fields are never empty, Task IDs are valid positive integers, and due dates strictly follow the `DD/MM/YYYY` format.
* **Zero External Dependencies:** Built purely using Python's standard logic and data structures (`lists` and `dictionaries`), making it lightweight and ready to run anywhere.

---

## 📋 Menu Options

When running the application, users are presented with 10 intuitive options:

| Option | Action | Description |
| :--- | :--- | :--- |
| **1** | Add a task | Create a new task with title, course, due date, and priority. |
| **2** | Edit a task | Update the title, course, due date, or priority of an existing task. |
| **3** | Delete a task | Permanently remove a task using its ID. |
| **4** | Find a task by ID | Quickly look up and display details of a specific task. |
| **5** | List all tasks | Display all recorded tasks in the planner. |
| **6** | List tasks by course | Filter tasks belonging to a specific subject/course. |
| **7** | List tasks by priority | View tasks grouped by `High`, `Medium`, or `Low` priority. |
| **8** | Mark as completed | Change a task's status from `Pending` to `Completed`. |
| **9** | View task summary | View task statistics and completion rate percentage. |
| **10** | Exit | Close the application safely. |

---

## 🚀 How to Run

### Prerequisites
* **Python 3.x** installed on your system.

### Execution Steps
1. Open your terminal or command prompt.
2. Navigate to the directory containing `student_planner.py`.
3. Run the following command:
   ```bash
   python student_planner.py
   ```

---

## 💡 Usage Example

```text
STUDENT PLANNER
----------------------------------------
1. Add a task
...
Enter your choice: 1
Task title: Physics Chapter 5 Summary
Course name: PHYS 103
Due date (DD/MM/YYYY): 20/11/2026
Priority (1=High, 2=Medium, 3=Low): 1
Task added successfully. Task ID: 1
```

---

## 👨‍💻 Project Team (Section: 53184)

* **Member 1:** AWS BAHA ALDEEN AHMAD ALWADI — *Student ID: 447106101*
* **Member 2:** RAKAN MOHAMMAD N ALBISHRI — *Student ID: 447103123*