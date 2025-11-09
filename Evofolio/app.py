from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import os
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'
# Define hash_password function here
# -----------------------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

DB_NAME = 'users.db'

def init_db():
    if not os.path.exists(DB_NAME):
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute('''CREATE TABLE users (
                                user_id TEXT PRIMARY KEY,
                                name TEXT,
                                email TEXT,
                                mobile TEXT,
                                linkedin TEXT,
                                github TEXT,
                                location TEXT,
                                state TEXT,
                                country TEXT,
                                password TEXT
                            )''')
            conn.commit()

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        user_id = request.form['user_id']
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        linkedin = request.form['linkedin']
        github = request.form['github']
        location = request.form['location']
        state = request.form['state']
        country = request.form['country']
        password = request.form['password']
        hashed = hash_password(password)

        if len(password) < 8:
            flash("Password must be at least 8 characters long.", "error")
            return redirect(url_for('signup'))

        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
            existing_user = cursor.fetchone()

            if existing_user:
                flash("This User ID already exists. Please choose another one.", "error")
                return redirect(url_for('signup'))
            else:
                cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                               (user_id, name, email, mobile, linkedin, github, location, state, country, password))
                conn.commit()
                flash("Account created successfully! Please log in.", "success")
                return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')        # match HTML name
        password = request.form.get('password')  # match HTML name
        password = hash_password(password)

        conn = sqlite3.connect('evofolio.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[7]  # user_id
            return redirect(url_for('intro'))    # redirect to about page
        else:
            return render_template('login.html', error="Invalid credentials")

    return render_template('login.html')


@app.route('/intro')
def intro():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('intro.html')

@app.route('/experience-level')
def experience_level():
    return render_template('experience_level.html')


@app.route('/fresher_wizard')
def fresher_wizard():
    level = request.args.get('level', 'Fresher')
    return render_template('fresher_wizard.html', level=level)



@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
