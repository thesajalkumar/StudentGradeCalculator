# TODO: Add Admin Login Page to Student Grade Calculator

## Steps to Complete
- [x] Update app.py: Add session import, context processor to make session available in templates, implement /login route (GET/POST), implement /logout route, protect /add_student route with admin session check.
- [x] Create templates/login.html: Design a Bootstrap-based login form extending base.html.
- [x] Update templates/base.html: Modify navbar to conditionally show "Login" if not admin, or "Add Student" and "Logout" if admin.
- [x] Test the implementation: Run the app, verify login/logout, access control to add_student, and navigation updates.
