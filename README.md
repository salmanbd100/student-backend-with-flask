# Student Backend with Flask

This is a simple backend application for managing student data, built with Flask and Flask-SQLAlchemy.

## Project Structure

```
/
├── app.py              # Main Flask application
├── config.py           # Application configuration
├── models.py           # Database models
├── requirements.txt    # Project dependencies
└── data/
    └── data.db         # SQLite database
```

## Setup and Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/student-backend-with-flask.git
    cd student-backend-with-flask
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**

    ```bash
    python app.py
    ```

The application will be running at `http://127.0.0.1:5000`.

## API Endpoints

The following API endpoints are available:

- `GET /student`: Get a list of all students.
- `GET /student/<student_id>`: Get a specific student by ID.
- `POST /student/create`: Create a new student.
  - **Request body:**
    ```json
    {
      "name": "John Doe",
      "email": "john.doe@example.com",
      "class_name": "Computer Science"
    }
    ```
- `PUT /student/<student_id>`: Update a student's information (Not yet implemented).
- `DELETE /student/<student_id>`: Delete a student (Not yet implemented).
