from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                github_link TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        github_link = request.form['github_link']
        conn =  sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('INSERT INTO projects (title, description, github_link) VALUES (?, ?, ?)',
            (title, description, github_link))
        conn.commit()
        conn.close()
        return redirect('/projects')
    return render_template('add.html')

@app.route('/projects')
def projects():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM projects')
    projects = c.fetchall()
    conn.close()
    return render_template('projects.html',projects=projects)

if __name__=='__main__':
    init_db()
    app.run(debug=True)