import sqlite3
from flask import Flask, render_template, request
app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('tovar.db')
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS products
                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    price INTEGER,
                    col INTEGER,
                    nal BOOLEAN,
                    tel TEXT)""")

    conn.commit()
    return conn


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/reg/', methods = ['POST', 'GET'])
def register():
    return render_template('register.html')

@app.route('/register/', methods = ['POST', 'GET'])
def save_register():
    conn = get_db()
    cursor = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        col = request.form['col']
        nal = request.form['nal']
        print(nal)
        if nal == 'True':
            nal = True
        else:
            nal = False
        tel = request.form['tel']
        n_p = (name,price,col,nal,tel)
        cursor.execute('''insert  into product (name, price, co,nal,tel) values (?,?,?,?,?);''', n_p)

        conn.commit()

        cursor.execute('select * from products')
        q = cursor.fetchall()
        print(q)
        return f'Товар с названием {name} зарегистрирован!'




if __name__ == '__main__':
    app.run(debug=True, port=5000)














