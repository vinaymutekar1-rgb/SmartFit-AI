from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import hashlib
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

# Database setup
DATABASE = 'database/smartfit.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with required tables"""
    if not os.path.exists('database'):
        os.makedirs('database')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # BMI records table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Workouts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            workout_type TEXT NOT NULL,
            duration INTEGER NOT NULL,
            calories_burned INTEGER NOT NULL,
            notes TEXT,
            workout_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create default admin user (username: admin, password: admin123)
    admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
    try:
        cursor.execute('''
            INSERT INTO users (username, email, password, is_admin)
            VALUES (?, ?, ?, ?)
        ''', ('admin', 'admin@smartfit.com', admin_password, 1))
    except sqlite3.IntegrityError:
        pass  # Admin already exists
    
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def calculate_bmi(weight, height):
    """Calculate BMI and return category"""
    bmi = weight / (height ** 2)
    
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    
    return round(bmi, 2), category

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('register'))
        
        hashed_password = hash_password(password)
        
        try:
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO users (username, email, password)
                VALUES (?, ?, ?)
            ''', (username, email, hashed_password))
            conn.commit()
            conn.close()
            
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists!', 'error')
            return redirect(url_for('register'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = hash_password(password)
        
        conn = get_db_connection()
        user = conn.execute('''
            SELECT * FROM users WHERE username = ? AND password = ?
        ''', (username, hashed_password)).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['is_admin'] = user['is_admin']
            flash('Login successful!', 'success')
            
            if user['is_admin']:
                return redirect(url_for('admin'))
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get latest BMI record
    latest_bmi = conn.execute('''
        SELECT * FROM bmi_records 
        WHERE user_id = ? 
        ORDER BY recorded_at DESC 
        LIMIT 1
    ''', (session['user_id'],)).fetchone()
    
    # Get recent workouts
    recent_workouts = conn.execute('''
        SELECT * FROM workouts 
        WHERE user_id = ? 
        ORDER BY workout_date DESC 
        LIMIT 5
    ''', (session['user_id'],)).fetchall()
    
    # Get workout statistics
    total_workouts = conn.execute('''
        SELECT COUNT(*) as count FROM workouts WHERE user_id = ?
    ''', (session['user_id'],)).fetchone()['count']
    
    total_calories = conn.execute('''
        SELECT SUM(calories_burned) as total FROM workouts WHERE user_id = ?
    ''', (session['user_id'],)).fetchone()['total'] or 0
    
    conn.close()
    
    return render_template('dashboard.html', 
                         latest_bmi=latest_bmi,
                         recent_workouts=recent_workouts,
                         total_workouts=total_workouts,
                         total_calories=total_calories)

@app.route('/bmi', methods=['GET', 'POST'])
def bmi():
    """BMI calculator and tracker"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        weight = float(request.form['weight'])
        height = float(request.form['height'])
        
        bmi_value, category = calculate_bmi(weight, height)
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO bmi_records (user_id, weight, height, bmi, category)
            VALUES (?, ?, ?, ?, ?)
        ''', (session['user_id'], weight, height, bmi_value, category))
        conn.commit()
        conn.close()
        
        flash(f'BMI calculated: {bmi_value} ({category})', 'success')
        return redirect(url_for('bmi'))
    
    # Get BMI history
    conn = get_db_connection()
    bmi_history = conn.execute('''
        SELECT * FROM bmi_records 
        WHERE user_id = ? 
        ORDER BY recorded_at DESC
    ''', (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('bmi.html', bmi_history=bmi_history)

@app.route('/workouts', methods=['GET', 'POST'])
def workouts():
    """Workout tracker"""
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        workout_type = request.form['workout_type']
        duration = int(request.form['duration'])
        calories_burned = int(request.form['calories_burned'])
        notes = request.form.get('notes', '')
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO workouts (user_id, workout_type, duration, calories_burned, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (session['user_id'], workout_type, duration, calories_burned, notes))
        conn.commit()
        conn.close()
        
        flash('Workout logged successfully!', 'success')
        return redirect(url_for('workouts'))
    
    # Get workout history
    conn = get_db_connection()
    workout_history = conn.execute('''
        SELECT * FROM workouts 
        WHERE user_id = ? 
        ORDER BY workout_date DESC
    ''', (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('workouts.html', workout_history=workout_history)

@app.route('/admin')
def admin():
    """Admin dashboard"""
    if 'user_id' not in session or not session.get('is_admin'):
        flash('Access denied! Admin privileges required.', 'error')
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Get all users
    users = conn.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
    
    # Get statistics
    total_users = len(users)
    total_workouts = conn.execute('SELECT COUNT(*) as count FROM workouts').fetchone()['count']
    total_bmi_records = conn.execute('SELECT COUNT(*) as count FROM bmi_records').fetchone()['count']
    
    conn.close()
    
    return render_template('admin.html', 
                         users=users,
                         total_users=total_users,
                         total_workouts=total_workouts,
                         total_bmi_records=total_bmi_records)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
