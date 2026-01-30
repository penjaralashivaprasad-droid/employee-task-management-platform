Employee Task Management Platform

A role-based Django web application to manage employees, projects, and tasks with dashboards, notifications, analytics, and reporting features.

This project is built step-by-step (Day 1 to Day 10) following real-world industry practices.

Features Overview:
Custom User model with roles (Admin, Manager, Employee)
Role-based authentication & authorization
Project & Task management
Task status updates with permissions
Notification system
Admin dashboard with charts (Chart.js)
Analytics & reports
CSV export of tasks
Clean UI with reusable static files

Tech Stack:
Backend: Python, Django
Frontend: HTML, Bootstrap, JavaScript
Charts: Chart.js
Database: SQLite (can be replaced with PostgreSQL)
Auth: Django Authentication
Version Control: Git & GitHub

Day-Wise Implementation:
Day 1 – Project Setup & Database Design

Created Django project and app
Set up virtual environment
Designed database schema

Models Created:
Custom User (roles: ADMIN, MANAGER, EMPLOYEE)
Project
Task
TaskHistory
Notification
Report

Day 2 – Authentication & Role Management

Signup, Login, Logout
Role-based dashboard redirection

Day 3 – Project Management

Create, update, delete projects
Admin & Manager only access

Concepts Used:
@login_required
Custom @role_required

Day 4 – Task Management

Create tasks
Assign tasks to employees
Link tasks to projects
Set priority, deadline, status

Day 5 – Task Status Control

Employees can update only their tasks
Admin/Manager can update any task
Permission checks implemented

Day 6 – Notification System

Automatic notifications using Django signals
Notification list for users
Mark notifications as read

Day 7 – Admin Dashboard

Admin-only dashboard
Task aggregation by status
Database aggregation using Count()

Day 8 – Charts & UI Analytics

Integrated Chart.js
Pie chart for task status
Safe JSON injection using json_script
External JS & CSS via static files

Day 9 – Advanced Analytics

Admin analytics include:
Total projects
Total tasks
Completed tasks
Overdue tasks
Tasks per employee

Day 10 – Reports & Export

Export tasks as CSV
Download report

How to Run the Project Locally:
# Clone repository
git clone https://github.com/penjaralashivaprasad-droid/employee-task-management-platform.git

# Move into project folder
cd employee-task-management-platform

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

Conclusion:

This project demonstrates:
Real-world Django architecture
Role-based security
Dashboard & analytics
Clean code & scalability
