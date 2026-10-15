My Life My Story

A personal story publishing website built with Python and Django.

About the Project

My Life My Story is a web application where users can write, publish, edit, and read personal stories. It supports both Hindi and English stories.

Features

- User registration and login
- Create and publish stories
- Edit and delete your own stories
- Browse published stories
- Search stories by title
- Filter stories by language
- Upload story images
- Django admin integration

Technologies Used

- Python
- Django
- MySQL
- HTML, CSS and JavaScript
- Bootstrap
- Git and GitHub

Project Structure

- "my_life_my_story/" — Django project configuration
- "stories/" — Stories application
- "manage.py" — Django management commands
- "requirements.txt" — Python dependencies

Run Locally

1. Clone the repository:
   
   "git clone https://github.com/sanwar-lal-web/my-life-my-story.git"

2. Open the project folder:
   
   "cd my-life-my-story"

3. Create a virtual environment:
   
   "python -m venv venv"

4. Activate it on Windows:
   
   ".\venv\Scripts\Activate.ps1"

5. Install dependencies:
   
   "pip install -r requirements.txt"

6. Configure your local ".env" file with the required secret key and database settings. Never upload ".env" or passwords to GitHub.

7. Apply migrations:
   
   "python manage.py migrate"

8. Start the development server:
   
   "python manage.py runserver"

9. Open "http://127.0.0.1:8000/" in your browser.

Author

Sanwar Lal

GitHub: https://github.com/sanwar-lal-web
