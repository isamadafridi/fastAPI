
# Student Course Registration API

A RESTful API built using **Python, FastAPI, and Pydantic** to manage university student records.

This project demonstrates CRUD operations, request validation, HTTP status codes, and REST API development.

## Features

- Create and register students
- Retrieve all students
- Retrieve a student by ID
- Update student information (PUT)
- Delete student records
- Search students by department
- Filter students by semester
- Count total registered students
- Validate email addresses and semester numbers
- Handle errors using HTTP status codes

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Email-validator

## Project Structure

```text
fastAPI/
│
├── app/
│   ├── main.py
│   ├── route/
│   │   └── student_route.py
│   ├── schema/
│   │   └── stundent_schema.py
│   └── data/
│       └── student_data.py
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/isamadafridi/fastAPI
cd fastAPI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate
```

Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, access:

- API Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home route |
| POST | `/student_create` | Register a student |
| GET | `/student_list` | Retrieve all students |
| GET | `/student_id/{std_id}` | Retrieve student by ID |
| PUT | `/student/{std_id}` | Update student |
| DELETE | `/student/{std_id}` | Delete student |
| GET | `/student/department/{department}` | Search by department |
| GET | `/student/semester/{semester}` | Filter by semester |
| GET | `/student/count` | Count registered students |

## Example Request

### Create Student

**POST** `/student_create`

Request Body:

```json
{
    "name": "Abdul Samad",
    "email": "samad@example.com",
    "department": "Software Engineering",
    "semester": 7
}
```

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Error |

## Data Storage

Currently, student records are stored in a Python dictionary.

**Note:** This is a learning project. Data is stored in memory and will be lost when the application restarts. Database integration can be added in future versions.

## Learning Outcomes

- Understanding REST API architecture
- Working with FastAPI routes
- Using Pydantic models for validation
- Implementing CRUD operations
- Handling HTTP exceptions and status codes
- Working with path and query parameters
- Organizing a Python backend project

## Future Improvements

- Integrate PostgreSQL or MySQL
- Implement SQLAlchemy ORM
- Add authentication and authorization
- Implement pagination
- Add automated API testing using Pytest

## Author

**Abdul Samad Afridi**

[Portfolio](https://isamadafridi.vercel.app) |
[LinkedIn](https://www.linkedin.com/in/isamadafridi) |
[GitHub](https://github.com/isamadafridi) |





