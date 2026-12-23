# Smart CSV Data Quality Checker

A Django-based web application that checks CSV files for data quality issues and generates detailed validation reports.

## Features

- Upload CSV files.
- Validate required fields: name, email, and phone.
- Detect missing values.
- Check email and phone formats.
- Identify duplicate records.
- Calculate data quality scores.
- View dashboard statistics and charts.
- Search and filter validation results.
- Download invalid records and complete reports.
- Generate dashboard PDF reports.
- User registration and login.
- User-specific upload history.
- Delete uploaded files.
- Admin panel and admin statistics dashboard.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- Chart.js
- SQLite / configured database

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/kirangandham41/smart-csv-data-quality-checker.git
   ```

2. Open the project folder:

   ```bash
   cd smart-csv-data-quality-checker
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install django reportlab
   ```

5. Apply migrations:

   ```bash
   python manage.py migrate
   ```

6. Create an admin account:

   ```bash
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open the application:

   http://127.0.0.1:8000/

## Admin Panel

http://127.0.0.1:8000/admin/

## Admin Statistics Dashboard

http://127.0.0.1:8000/admin-dashboard/

## Project Purpose

This project demonstrates Python programming, Django web development, CSV processing, data validation, database operations, authentication, reporting, and dashboard development.

## Author

Kiran Gandham
