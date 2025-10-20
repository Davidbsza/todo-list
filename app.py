import sqlite3
from flask import Flask, render_template, request, redirect

# --- Criação do banco (Passo 3) ---
conn = sqlite3.connect('todo.db')
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    description TEXT,
    done BOOLEAN NOT NULL CHECK (done IN (0,1)) DEFAULT 0
)
''')
conn.commit()
conn.close()

# --- Backend Flask (Passo 4) ---
app = Flask(__name__)

# Função para abrir conexão com o banco
def get_db_connection():
    conn = sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    return conn

# Página principal
@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

# Adicionar nova tarefa
@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    description = request.form.get('description', '')  # campo opcional
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO tasks (task, description) VALUES (?, ?)',
        (task, description)
    )
    conn.commit()
    conn.close()
    return redirect('/')

# Marcar tarefa como concluída
@app.route('/done/<int:id>')
def done(id):
    conn = get_db_connection()
    conn.execute('UPDATE tasks SET done = 1 WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Deletar tarefa
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
