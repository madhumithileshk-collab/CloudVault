# CloudVault – Cloud Storage Application

A responsive cloud-storage-style web app built with Django, SQLite, HTML, CSS and JavaScript. Users can register, sign in, upload files, search their own files, download them and delete them.

## Features
- User registration and login
- Personal file dashboard
- Upload files (25 MB limit per file)
- Download and delete files
- Search files by name
- File count and storage usage summary
- Responsive dark UI

## Requirements
- Python 3.10 or newer
- pip

## Run locally (Windows)
1. Extract the ZIP.
2. Open the `CloudVault_CloudStorage` folder in VS Code.
3. Open Terminal and run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

4. Open http://127.0.0.1:8000/
5. Select **Create an account** and register a username/password.

## Run locally (macOS/Linux)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Storage note
This starter project stores uploaded files in the local `media/` folder so it works immediately on your laptop. This is suitable for local development and demonstration. For real cloud hosting, connect a cloud object-storage provider such as Cloudinary or Amazon S3, configure credentials through environment variables, and never commit secrets to GitHub. The included `.env.example` is a reference only; no cloud account or credentials are included.

## GitHub
Create a repository named `CloudVault`, then from this folder run:

```bash
git init
git add .
git commit -m "Initial CloudVault cloud storage application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CloudVault.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Important before deployment
- Set a strong `SECRET_KEY` using environment variables.
- Set `DEBUG = False`.
- Configure `ALLOWED_HOSTS`.
- Use persistent/cloud file storage and a production database.
- Serve static files with a production-ready static-file setup.
