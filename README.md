# Student Grade Calculator

A web application built with Flask that allows users to input student information, calculate average grades, and determine letter grades. The application features a responsive design and provides an intuitive user interface for managing student data.

## Features

- **Student Management**: Add students with their subjects and corresponding grades
- **Grade Calculation**: Automatically calculate average grades and assign letter grades (A, B, C, D, F)
- **Data Persistence**: Save and retrieve student data using JSON storage
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **User-Friendly Interface**: Clean, modern design with intuitive navigation
- **Form Validation**: Client-side and server-side validation for data integrity
- **Visual Feedback**: Success and error messages for user actions

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **CSS Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Data Storage**: JSON file

## Installation

1. **Clone the repository** (if applicable) or ensure you have the project files.

2. **Set up a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install flask
   ```

## Usage

1. **Run the application**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to `http://localhost:5000`

3. **Add a student**:
   - Click on "Add Student" in the navigation
   - Enter the student's name
   - Add subjects and their corresponding grades
   - Click "Save Student"

4. **View student details**:
   - From the home page, click "View Details" on any student card
   - See the average grade and letter grade calculation

## Project Structure

```
student-grade-calculator/
│
├── app.py                 # Main Flask application
├── test_app.py           # Unit tests
├── students.json         # Data storage (created automatically)
├── README.md             # This file
├── TODO.md               # Development tasks
│
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page showing all students
│   ├── add_student.html  # Form to add new students
│   └── student_detail.html # Individual student details
│
└── static/               # Static files (CSS, JS, images)
    └── (empty for now, can be used for custom styles/scripts)
```

## API Endpoints

- `GET /`: Home page displaying all students
- `GET /add_student`: Form to add a new student
- `POST /add_student`: Process form submission to add a student
- `GET /student/<name>`: View details for a specific student
- `POST /api/calculate`: API endpoint for grade calculations (accepts JSON)

## Testing

Run the unit tests to ensure everything is working correctly:

```bash
python test_app.py
```

## Grade Scale

- A: 90-100
- B: 80-89
- C: 70-79
- D: 60-69
- F: Below 60

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if necessary
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions, please open an issue in the repository.
