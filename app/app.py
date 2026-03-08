import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --- Database Setup ---
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            completed BOOLEAN NOT NULL CHECK (completed IN (0, 1))
        )
    ''')
    conn.commit()
    conn.close()

# Initialize the database when the app starts
init_db()

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn

# --- Routes ---

# 1. Homepage shows all tasks.
@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

# 2. Add tasks
@app.route('/add', methods=['POST'])
def add_task():
    task_name = request.form['task_name']
    if task_name.strip():  # Ensure we don't add empty tasks
        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (task_name, completed) VALUES (?, ?)', (task_name, False))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

# 3. Mark tasks as completed
@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    conn = get_db_connection()
    # Toggle the completeness
    task = conn.execute('SELECT completed FROM tasks WHERE id = ?', (task_id,)).fetchone()
    if task:
        new_status = not task['completed']
        conn.execute('UPDATE tasks SET completed = ? WHERE id = ?', (new_status, task_id))
        conn.commit()
    conn.close()
    return redirect(url_for('index'))

# 4. Delete tasks
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run the app on all interfaces (0.0.0.0) so Docker can expose it
    app.run(host='0.0.0.0', port=5000, debug=True)
