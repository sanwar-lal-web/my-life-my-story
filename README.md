# My Life My Story

A personal story publishing website built with Python and Django.

## About the Project

My Life My Story is a web application where users can write, publish, edit, and read personal stories. The website supports Hindi and English stories.

## Features

- User registration and login
- Create and publish stories
- Edit and delete your own stories
- Browse published stories
- Search stories by title
- Filter stories by language
- Upload story images
- Django admin integration

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript
- Bootstrap
- Git and GitHub

## Project Structure

- `my_life_my_story/` — Django project configuration
- `stories/` — Stories application
- `manage.py` — Django management commands
- `requirements.txt` — Python dependencies

## Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/sanwar-lal-web/my-life-my-story.git
   cd my-life-my-story
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure your environment variables in a local `.env` file. Set `DJANGO_SECRET_KEY` and `DB_PASSWORD`. Configure the database settings as required.

5. Apply migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/` in your browser.

## Security

- Keep secret keys and database passwords out of source control.
- Never commit your `.env` file.
- Configure your database credentials before running the application.

## Author

Sanwar Lal

GitHub: https://github.com/sanwar-lal-web