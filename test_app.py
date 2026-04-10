import unittest
import tempfile
import os

class TestGradeCalculator(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures."""
        from app import app, calculate_average, get_letter_grade
        self.app = app.test_client()
        self.app.testing = True
        self.calculate_average = calculate_average
        self.get_letter_grade = get_letter_grade
        # Create a temporary file for testing
        self.test_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
        self.test_file.close()
        # Temporarily change DATA_FILE
        import app
        self.original_data_file = app.DATA_FILE
        app.DATA_FILE = self.test_file.name

    def tearDown(self):
        """Tear down test fixtures."""
        import app
        app.DATA_FILE = self.original_data_file
        if os.path.exists(self.test_file.name):
            os.unlink(self.test_file.name)

    def test_calculate_average(self):
        """Test average calculation."""
        self.assertEqual(self.calculate_average([90, 80, 70]), 80.0)
        self.assertEqual(self.calculate_average([100]), 100.0)
        self.assertEqual(self.calculate_average([]), 0)

    def test_get_letter_grade(self):
        """Test letter grade assignment."""
        self.assertEqual(self.get_letter_grade(95), 'A')
        self.assertEqual(self.get_letter_grade(85), 'B')
        self.assertEqual(self.get_letter_grade(75), 'C')
        self.assertEqual(self.get_letter_grade(65), 'D')
        self.assertEqual(self.get_letter_grade(55), 'F')

    def test_home_page(self):
        """Test home page loads."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student Grade Calculator', response.data)

    def test_add_student_page(self):
        """Test add student page loads."""
        response = self.app.get('/add_student')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Add New Student', response.data)

if __name__ == '__main__':
    unittest.main()
