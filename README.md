# Flask Student Result Management System

A Flask-based web application for managing students, subjects, marks, and generating report cards.  
This project demonstrates authentication, role-based access, database modeling, and real-world logic for handling student result management.

---

## 🚀 Features

- User Authentication (Register, Login, Logout)
- Role-based Access (Teacher, Student)
- Teachers can:
  - Add students
  - Add subjects
  - Upload/enter marks
  - Generate result reports
- Students can:
  - Login to view their results
  - See report card with grades & percentage
- Secure password hashing with **Werkzeug**
- Database powered by **SQLAlchemy**
- Forms handled with **WTForms**
- Templates styled with **Bootstrap**
- PDF Report Card Generation (future extension)

---

## 🏗️ Project Structure

```
flask-student-result/
│
├── app/
│   ├── __init__.py          # App factory & extensions
│   ├── extenshions.py       # DB, Login manager setup
│   ├── models.py            # User, Student, Subject, Mark models
│   ├── forms.py             # Flask-WTF forms
│   ├── auth/                # Authentication blueprint
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── main/                # Main blueprint (dashboard, student mgmt)
│   │   ├── __init__.py
│   │   └── routes.py
│   └── templates/           # HTML templates (Bootstrap)
│       ├── base.html
│       ├── register.html
│       ├── login.html
│       ├── dashboard.html
│       ├── student_list.html
│       ├── subject_list.html
│       └── marks_list.html
│
├── migrations/              # Alembic migrations
├── venv/                    # Virtual environment (ignored in git)
├── requirements.txt         # Project dependencies
├── run.py                   # Entry point
└── README.md                # Project documentation
```

---

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/flask-student-result.git
cd flask-student-result
```

### 2. Create Virtual Environment & Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows

pip install -r requirements.txt
```

### 3. Setup Database
```bash
flask db init
flask db migrate -m "Initial migration."
flask db upgrade
```

### 4. Run the Server
```bash
flask run
```
The app will be available at: `http://127.0.0.1:5000`

---

## 👥 User Roles

### Teacher
- Default role for managing students and subjects.
- Can add subjects, students, and marks.

### Student
- Registered with a linked **Student record**.
- Can only view their results & report card.

---

## 📊 Database Models

- **User**
  - `username`, `email`, `password`, `role`
- **Student**
  - `name`, `roll_no`, `class_name`, `user_id`
- **Subject**
  - `name`
- **Mark**
  - `student_id`, `subject_id`, `score`, `max_score`

---

## 🔑 Example Admin (Teacher) User

Run inside Flask shell to create teacher user:

```python
from app.extenshions import db
from app.models import User
from werkzeug.security import generate_password_hash

teacher = User(username="admin", email="admin@example.com", password=generate_password_hash("admin123"), role="teacher")
db.session.add(teacher)
db.session.commit()
```

Login with:  
- **Email**: `admin@example.com`  
- **Password**: `admin123`

---

## 🧩 Future Enhancements

- PDF Report Card Generation
- CSV Upload of Student Marks
- Email notifications for students
- REST API endpoints for integration

---

## 🛠️ Tech Stack

- **Flask** (backend framework)
- **Flask-Login** (user authentication)
- **Flask-WTF** (forms & validation)
- **Flask-Migrate** (database migrations)
- **SQLAlchemy** (ORM)
- **Bootstrap** (frontend styling)

---

## 🤝 Contributing

Contributions are welcome!  
Feel free to fork this repo, make improvements, and submit PRs.

---

## 📜 License

MIT License © 2025