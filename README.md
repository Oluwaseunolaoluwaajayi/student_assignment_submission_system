# 🎓 Student Assignment Submission System API

A backend API built with **FastAPI**, **SQLAlchemy ORM**, and **PostgreSQL** that allows students to submit assignments and teachers to review them.

---

## 🚀 Features

- ✅ Student Registration
- ✅ Teacher Registration
- ✅ Assignment Submission (with file upload)
- ✅ Unique file storage system
- ✅ PostgreSQL database integration
- ✅ SQLAlchemy ORM relationships
- ✅ Environment variable configuration
- ✅ API documentation with Swagger UI

---

## 🛠️ Tech Stack

- **Backend Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Environment Variables:** python-dotenv
- **Server:** Uvicorn

---

## 📁 Project Structure

```
student_assignment_submission_system/
│
├── App/
│   ├── main.py
│   ├── database/
│   │   ├── db.py
│   │   └── deps.py
│   ├── models/
│   │   ├── student.py
│   │   ├── teacher.py
│   │   ├── assignment.py
│   │   └── comment.py
│   ├── routes/
│   │   ├── students.py
│   │   ├── teachers.py
│   │   └── assignments.py
│
├── uploads/
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd student_assignment_submission_system
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Environment Variables

Create a `.env` file in the root directory:

```
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/assignment_db
```

---

### 5. Run the Server

```bash
uvicorn App.main:app --reload --port 9000
```

---

### 6. Access API Docs

- Swagger UI: http://127.0.0.1:9000/docs
- ReDoc: http://127.0.0.1:9000/redoc

---

## 🧩 Database Models

### Student

- id
- name
- email

### Teacher

- id
- name
- email

### Assignment

- id
- subject
- description
- filename
- student_id (FK)

### Comment

- id
- comment
- teacher_id (FK)
- assignment_id (FK)

---

## 📌 API Endpoints

### 👨‍🎓 Students

- `POST /students/` → Register student

### 👩‍🏫 Teachers

- `POST /teachers/` → Register teacher

### 📂 Assignments

- `POST /assignments/` → Submit assignment
- Upload file + form data
- Requires `student_id`

---

## 🔐 Key Implementation Details

- ✔️ Uses **SQLAlchemy ORM relationships**
- ✔️ Validates student before submission
- ✔️ Uses **UUID** for unique file names
- ✔️ Stores files in `/uploads` directory
- ✔️ Uses dependency injection (`Depends`) for DB session

---

## 📦 Example Request (Assignment Upload)

**Form Data:**

```
student_id: 1
subject: Math
description: Algebra assignment
file: (upload file)
```

---

## ⚠️ Notes

- Ensure PostgreSQL is running locally
- Create database manually before running the app
- Example:

```sql
CREATE DATABASE assignment_db;
```

---

## 👤 Author

**Oluwaseun Olaoluwa Ajayi**
Backend Engineering Student – AltSchool Africa

---

## 📌 Submission

GitHub Repository: https://github.com/Oluwaseunolaoluwaajayi/student_assignment_submission_system.git
