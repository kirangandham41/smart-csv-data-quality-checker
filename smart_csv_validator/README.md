# Smart CSV Data Quality Checker

A web-based application built using Python and Django to upload CSV files, validate data, identify errors, and generate data quality reports.

## Project Overview

The Smart CSV Data Quality Checker helps users identify incorrect, missing, duplicate, and invalid data in CSV files.

Users can upload CSV files and view validation results through an interactive dashboard. Administrators can monitor users, uploaded files, and overall data quality statistics.

## Features

- User registration and login
- Secure CSV file upload
- CSV file format and size validation
- Missing name validation
- Email format validation
- Phone number validation
- Duplicate record detection
- Valid and invalid record classification
- Data quality score calculation
- Interactive dashboard with charts
- Search and filter records
- View detailed validation results
- Download invalid records as CSV
- Download complete validation reports
- Download dashboard reports as PDF
- Delete uploaded CSV files
- Django Admin Panel
- Admin Statistics Dashboard
- User-specific upload history and data access

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Page structure |
| CSS | Website styling |
| JavaScript | Interactive features |
| Chart.js | Dashboard charts |
| SQLite / MySQL | Database |
| ReportLab | PDF report generation |
| Git and GitHub | Version control |

## Project Structure

```text
Smart CSV Data Quality Checker/
│
├── manage.py
│
├── project_name/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── validator/
│   ├── migrations/
│   ├── templates/
│   │   └── validator/
│   │       ├── dashboard.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── results.html
│   │       └── admin_dashboard.html
│   │
│   ├── admin.py
│   ├── admin_stats.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── media/
│
└── README.md
```

*Note: Replace `project_name` with your actual Django project folder name if it is different.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kirangandham41/smart-csv-data-quality-checker.git
```

### 2. Open the project folder

```bash
cd smart-csv-data-quality-checker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install django reportlab
```

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an admin account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

Admin Panel:

http://127.0.0.1:8000/admin/

Admin Statistics Dashboard:

http://127.0.0.1:8000/admin-dashboard/

## CSV File Format

The application expects CSV files containing these columns:

```csv
name,email,phone
John,john@example.com,9876543210
Alice,alice@example.com,9876543211
Robert,robert@example.com,9876543212
```

## Data Validation Process

1. User uploads a CSV file.
2. The application reads and processes the CSV data.
3. Required columns are checked.
4. Missing names are identified.
5. Email formats are validated.
6. Phone numbers are validated.
7. Duplicate records are detected.
8. Records are classified as valid or invalid.
9. Validation results are stored in the database.
10. Dashboard statistics and reports are generated.

## Data Quality Score

The application calculates the data quality score using:

```text
Quality Score = (Valid Records / Total Records) * 100
```

Example:

```text
Valid Records = 10
Total Records = 16

Quality Score = (10 / 16) * 100

Quality Score = 62.5%
```

## Security Features

- Django authentication
- Login-protected dashboard
- User-specific upload access
- Ownership checks for downloads and deletion
- CSRF protection for forms
- CSV file type and size validation

## Future Enhancements

- Excel file validation
- Advanced data cleaning
- Export reports in Excel format
- More validation rules
- Data visualization improvements
- Cloud deployment
- API integration

## Author

Developed as a Python and Django portfolio project.

**Project Name:** Smart CSV Data Quality Checker

**Domain:** Python Full Stack Web Development