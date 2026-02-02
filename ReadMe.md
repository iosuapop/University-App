# UniManagementSystem

## General Description
**UniManagementSystem** is a modular Python application for managing a simplified university system.  
It includes students, teachers, courses, enrollments, and grades with full CRUD, strict validation, and persistence using JSON files.

---

## Project Objectives
- Model relationships between academic entities  
- Implement a multi-entity CRUD system  
- Manage relational data without a database  
- Enforce strict input validation  
- Persist and synchronize data  
- Scalable and maintainable code  

---

## Architecture

**Layered Architecture**:

**Domain Layer** – defines entities and rules, no persistence logic  
**Repository Layer** – in-memory storage, CRUD, JSON persistence  
**Service Layer** – business logic, coordinates repositories  
**UI Layer** – console menus, input/output handling  

---

## Managed Entities

**Student**  
`ID`, `Full name`, `Email`, `Year of study`, `Specialization`  

**Teacher**  
`ID`, `Full name`, `Institutional email`, `Department`  

**Course**  
`ID`, `Name`, `Credits`, `Assigned teachers list`  

**Enrollment**  
`ID`, `Student ID`, `Course ID`, `Status`  

**Grade**  
`ID`, `Enrollment ID`, `Grade value (1–10)`, `Evaluation date`  

---

## Core Functionalities

**Student Management**  
- Add / View / Search / Update / Delete  
- Check relational integrity  

**Teacher Management**  
- Add / Assign / Unassign / View / Update  

**Course Management**  
- Create / Assign teacher / View / Delete if no active enrollments  

**Enrollment**  
- Enroll / Withdraw / Prevent duplicates / List students per course  

**Grade Management**  
- Assign / Update / View / Calculate GPA  

**Statistics**  
- Average GPA per student / Average grade per course / Number of students per course / Teachers’ workload / Grade distribution  

---

## Main Menu
- Hierarchical menu (Students / Teachers / Courses / Grades / Enrollments / Statistics)  
- Main loop with submenus  
- Handles invalid input gracefully  

---

## Data Persistence
JSON files:  
`students.json`, `teachers.json`, `courses.json`, `enrollments.json`, `grades.json`  
> Automatically synchronized after each modification

---

## Technologies
- Python 3.10  
- JSON  
- Object-Oriented Programming (OOP)  
- Layered architecture  
- Type hints (`typing`)  
- Exception handling  

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/your-username/UniManagementSystem.git

# Navigate to project directory
cd UniManagementSystem

# Run the application
python main.py
