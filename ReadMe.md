# UniManagementSystem

## General Description
UniManagementSystem is a modular Python application designed to manage a simplified university system. The application handles essential academic entities such as students, teachers, courses, enrollments, and grades, providing full CRUD operations, data validation, entity relationships, and persistence using JSON files.

The project simulates real university workflows: assigning teachers to courses, enrolling students, grading academic performance, and generating relevant statistics.

## Project Objectives
- Modeling relationships between academic entities
- Implementing a multi-entity CRUD system
- Managing relational data without using a database
- Strict validation of user input
- Data persistence and synchronization
- Code structuring for scalability

## Managed Entities

### Student
- Unique ID  
- Full name  
- Email  
- Year of study  
- Specialization  

### Teacher
- Unique ID  
- Full name  
- Institutional email  
- Department  

### Course
- Unique ID  
- Name  
- Number of credits  
- Assigned teachers list  

### Enrollment
- Unique ID  
- Student ID  
- Course ID  
- Status (passed / failed)  

### Grade
- Unique ID  
- Enrollment ID  
- Grade value (1–10)  
- Evaluation date  

## Core Functionalities

### Student Management
- Add student with full validation  
- View all students  
- Search by ID or name  
- Update student data  
- Delete student with relational checks  

### Teacher Management
- Add teacher  
- Assign / unassign teacher to courses  
- View teachers and taught courses  
- Update teacher information  

### Course Management
- Create course with credits  
- Assign responsible teacher  
- View available courses  
- Delete course only if no active enrollments exist  

### Student Enrollment
- Enroll student in a course  
- Prevent duplicate enrollments  
- List students enrolled in a course  
- Withdraw student from a course  

### Grade Management
- Assign grades to enrolled students  
- Update existing grades  
- View grades per student or course  
- Calculate GPA per student  

## Statistics and Reports
- Average GPA per student  
- Average grade per course  
- Number of students enrolled per course  
- Teachers and teaching workload  
- Grade distribution  

## Main Menu
- Hierarchical menu (Students / Teachers / Courses / Grades / Enrollments / Statistics)  
- Main loop with submenus  
- Handling of invalid input  

## Data Persistence
Separate JSON files are used:
- students.json  
- teachers.json  
- courses.json  
- enrollments.json  
- grades.json  

Data is automatically synchronized after each modification.
