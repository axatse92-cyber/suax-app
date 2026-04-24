# Flask Authentication Application

This project is a Flask web application that implements a user authentication system. It includes features such as user registration, login, password reset, and user profile management.

## Features

- User Signup: Allows new users to create an account.
- User Login: Authenticates users and starts a session.
- Forgot Password: Enables users to request a password reset.
- User Profile: Displays the logged-in user's profile information.
- Logout: Ends the user session and redirects to the homepage.

## Project Structure

```
flask-auth-app
├── app.py                # Entry point of the application
├── models.py             # Database models
├── auth.py               # Authentication logic
├── config.py             # Configuration settings
├── requirements.txt      # Project dependencies
├── templates             # HTML templates
│   ├── base.html         # Base template
│   ├── login.html        # Login form
│   ├── signup.html       # Signup form
│   ├── forgot_password.html # Password reset form
│   ├── profile.html      # User profile
│   └── index.html        # Homepage
├── static                # Static files
│   ├── css
│   │   └── styles.css    # CSS styles
│   └── js
│       └── script.js     # JavaScript functionality
└── README.md             # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd flask-auth-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

5. Set up the database (if applicable).

## Usage

1. Run the application:
   ```
   python app.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000`.

3. Use the signup page to create a new account or log in with an existing account.

## Render Deployment

This project supports both local SQLite and Render PostgreSQL.

Set these environment variables on Render:

- `SECRET_KEY` = a long random secret
- `DATABASE_URL` = your Render PostgreSQL internal database URL

The app automatically converts `postgres://` URLs to `postgresql://` for SQLAlchemy compatibility.

Use this start command on Render:

```
gunicorn app:app
```

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.
