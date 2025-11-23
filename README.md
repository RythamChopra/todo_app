## Quickstart

```bash
git clone <your-repo-url>
cd todo_app
pip install -r requirements.txt
python app.py
# then open http://127.0.0.1:5000 in your browser



# To-Do List Web Application (Flask + REST API + Templates)

This project is a complete **To-Do List Web Application** built using **Python, Flask, SQLite, and HTML templates**.  
It includes a fully functional **REST API**, a **template-based UI**, **logging**, **exception handling**, **raw SQL database operations (no ORM)**, and **fully automated tests** using `pytest`.

This project satisfies all requirements of the given assignment.

---

##  Features

###  Backend (Flask)
- REST API with full CRUD operations  
- Clean routing  
- JSON input & output  
- Proper HTTP status codes  
- Logging for all operations  
- Global error handling for 404 & 500  

### Frontend (HTML + JS)
- Templates using Jinja2  
- Task list rendered dynamically  
- Form for adding tasks  
- Delete button for removing tasks  
- Communicates with API using fetch()  

###  Database (SQLite + Raw SQL)
- No ORM used  
- Manual SQL queries (`INSERT`, `SELECT`, `UPDATE`, `DELETE`)  
- Automatically creates the `tasks` table  

###  Testing
- Automated tests via `pytest`  
- Tests cover:
  - Create  
  - Read  
  - Update  
  - Delete  
  - Not found case  

---

##  Project Structure

todo_app/
├── app.py
├── db.py
├── requirements.txt
├── templates/
│ ├── base.html
│ └── tasks.html
├── static/
│ └── main.js
└── tests/
└── test_api.py


---

## 💾 Database Schema

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    status TEXT,
    created_at TEXT
);