# ChaiHeadQ - Django Twitter Clone

ChaiHeadQ is a simple Twitter-like social media application built with Django. It allows users to register, log in, create tweets with optional photo uploads, edit their tweets, and delete them. The application features a clean interface with user authentication and basic CRUD operations for tweets.

## Features

- User registration and authentication
- Tweet creation with text and photo uploads
- Tweet editing and deletion (user-specific)
- Tweet listing with chronological order
- Search functionality for tweets and users
- Responsive design with custom CSS
- SQLite database for development

## Technologies Used

- **Django**: 6.0.2 (Web framework)
- **Python**: 3.x
- **Database**: SQLite3
- **Frontend**: HTML, CSS, JavaScript
- **Image Handling**: Pillow
- **Deployment**: Gunicorn (for production)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd django/chaiheadq
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r ../requirments.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/` (if superuser created)

## Usage

- **Registration**: Visit the registration page to create a new account.
- **Login**: Log in with your credentials.
- **Create Tweet**: Use the tweet form to post new tweets with optional photos.
- **Edit/Delete Tweets**: Manage your own tweets from the tweet list.
- **Logout**: Use the logout link to end your session.

## Project Structure

```
chaiheadq/
├── chaiheadq/          # Main Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── tweet/              # Tweet app
│   ├── models.py       # Tweet model
│   ├── views.py        # Views for tweet operations
│   ├── forms.py        # Forms for tweets and registration
│   ├── templates/      # HTML templates
│   └── ...
├── templates/          # Global templates (layout, registration)
├── static/             # Static files (CSS, JS, images)
├── media/              # User-uploaded media (tweet photos)
├── db.sqlite3          # SQLite database
└── manage.py           # Django management script
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Troubleshooting

- **Migration issues**: Ensure you're in the correct directory (`chaiheadq/`) and run `python manage.py migrate`
- **Static files not loading**: Run `python manage.py collectstatic` for production
- **Permission errors**: Check file permissions for media uploads
- **Database locked**: Close any open database connections or restart the server

## License

This project is open-source. Please check the license file for details.