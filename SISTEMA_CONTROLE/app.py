from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco
def get_db_connection():
    conn = sqlite3.connect('gestao.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    itens = conn.execute('SELECT * FROM itens').fetchall()
    conn.close()
    return render_template('index.html', itens=itens)

@app.route('/add', methods=('POST',))
def add():
    nome = request.form['nome']
    conn = get_db_connection()
    conn.execute('INSERT INTO itens (nome) VALUES (?)', (nome,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM itens WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
