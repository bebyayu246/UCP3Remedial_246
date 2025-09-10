import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "perpus.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn 

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_produk VARCHAR(100) NOT NULL,
        harga VARCHAR(100) NOT NULL,
        stok TEXT NOT NULL,
        deskripsi TEXT NOT NULL
        );
    ''')
    conn.commit()
    conn.close()
    
@app.route('/')
def index():
    conn = connectdb()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn = connectdb()
        conn.execute("INSERT INTO books (nama_produk, harga, stok, deskripsi) VALUES (?, ?, ?, ?)", (nama_produk, harga, stok, deskripsi))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    book = conn.execute("SELECT * FROM books WHERE id = ?", (id,)).fetchone()
    if not book:
        return "Buku tidak ditemukan", 404
    
    if request.method == 'POST':
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn.execute('''
            UPDATE books
            SET nama_produk = ?, harga = ?, stok = ?, deskripsi = ?
            WHERE id = ?
        ''', (nama_produk, harga, stok, deskripsi, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', book=book)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM books WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)