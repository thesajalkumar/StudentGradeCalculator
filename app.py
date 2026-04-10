from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
import json
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # in production

@app.context_processor
def inject_session():
    return dict(session=session)

DATA_FILE = 'students.json'

def load_students():
    """Load student data from JSON file."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_students(students):
    """Save student data to JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(students, f, indent=4)

def calculate_average(grades):
    """Calculate the average grade from a list of grades."""
    if not grades:
        return 0
    return sum(grades) / len(grades)

def get_letter_grade(average):
    """Determine the letter grade based on average score."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

@app.route('/')
def index():
    """Home page displaying all students."""
    students = load_students()
    return render_template('index.html', students=students)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login page."""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'admin123':
            session['admin'] = True
            flash('Logged in successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials.', 'error')
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout admin."""
    session.pop('admin', None)
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    """Add a new student with grades."""
    if not session.get('admin'):
        flash('Admin access required.', 'error')
        return redirect(url_for('login'))
    if request.method == 'POST':
        name = request.form.get('name')
        subjects = request.form.getlist('subjects[]')
        grades = [float(g) for g in request.form.getlist('grades[]') if g]

        if not name or not subjects or not grades:
            flash('All fields are required.', 'error')
            return redirect(url_for('add_student'))

        students = load_students()
        students[name] = {'subjects': subjects, 'grades': grades}
        save_students(students)
        flash('Student added successfully!', 'success')
        return redirect(url_for('index'))

    return render_template('add_student.html')

@app.route('/student/<name>')
def student_detail(name):
    """Display details for a specific student."""
    students = load_students()
    if name not in students:
        flash('Student not found.', 'error')
        return redirect(url_for('index'))

    student = students[name]
    average = calculate_average(student['grades'])
    letter_grade = get_letter_grade(average)
    return render_template('student_detail.html', name=name, student=student, average=average, letter_grade=letter_grade)

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API endpoint to calculate average and letter grade."""
    data = request.get_json()
    grades = data.get('grades', [])
    average = calculate_average(grades)
    letter_grade = get_letter_grade(average)
    return jsonify({'average': average, 'letter_grade': letter_grade})

if __name__ == '__main__':
    app.run(debug=True)
