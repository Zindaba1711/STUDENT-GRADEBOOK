# 📚 Student Grades System

A lightweight full-stack web application for managing student academic records. Built with a Python/Flask REST API backend, a SQLite database, and a plain HTML/CSS/JavaScript frontend — no frameworks, no build tools, just open and run.

---

## ✨ Features

- **Add students** — enter a name, course, and score
- **View all students** — clean table with auto-calculated letter grades
- **Edit records** — update any student's details via a modal dialog
- **Delete records** — remove students with a confirmation prompt
- **API Explorer** — built-in panel to test all API endpoints directly from the UI
- **Backend status indicator** — live connection check to the Flask server
- **Custom base URL** — point the frontend at any backend address

---

## 🗂️ Project Structure

```
student-grades-system/
├── app.py          # Flask REST API — all routes and business logic
├── init_db.py      # One-time script to create and seed the database
├── database.db     # SQLite database file
└── index.html      # Frontend — single-page UI
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/student-grades-system.git
cd student-grades-system
```

**2. Install Python dependencies**
```bash
pip install flask flask-cors flasgger
```

**3. Initialise the database**
```bash
python init_db.py
```

**4. Start the backend**
```bash
python app.py
```
The API will be running at `http://127.0.0.1:5000`

**5. Open the frontend**

Open `index.html` in your browser. The page will automatically connect to the backend and load all student records.

> **Optional:** Visit `http://127.0.0.1:5000/apidocs` to explore the auto-generated Swagger API docs.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/students` | Get all students |
| `GET` | `/students/:id` | Get a student by ID |
| `POST` | `/students` | Add a new student |
| `PUT` | `/students/:id` | Update a student's details |
| `DELETE` | `/students/:id` | Delete a student |

### Example — Add a student

```bash
curl -X POST http://127.0.0.1:5000/students \
  -H "Content-Type: application/json" \
  -d '{"name": "Sarah Thompson", "course": "Computer Science", "score": 95}'
```

**Response**
```json
{
  "id": 1,
  "name": "Sarah Thompson",
  "course": "Computer Science",
  "score": 95,
  "grade": "A+"
}
```

---

## 🎓 Grading Scale

| Score | Grade |
|-------|-------|
| 85 – 100 | A+ |
| 75 – 84 | B+ |
| 70 – 74 | A |
| 65 – 69 | B |
| 50 – 64 | C+ |
| 40 – 49 | C |
| 30 – 39 | D |
| 0 – 29 | FAIL |

---

## 🗃️ Database Schema

**Table: `students`**

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Primary key, auto-incremented |
| `name` | TEXT | Full name of the student |
| `course` | TEXT | Enrolled course |
| `score` | INTEGER | Numeric score (1–100) |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, Flask |
| Database | SQLite |
| API Docs | Flasgger (Swagger) |
| Frontend | HTML, CSS, JavaScript (vanilla) |

---

## 📁 Sample Data

The `init_db.py` script seeds the database with 10 sample students across various courses.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
