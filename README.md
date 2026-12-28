# TXON Task 04 – Simple Web Task Manager

A simple task management web application built with Python, Flask, HTML, CSS, JavaScript, and JSON storage.

## Features

- Add new tasks.
- Mark tasks as completed or pending.
- Delete tasks with a confirmation prompt.
- Display total, pending, and completed task counts.
- Store tasks in a local JSON file so they remain available after restarting the app.
- Responsive layout for desktop and mobile screens.

## Tech stack

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- JSON

## Project structure

```text
TXON_task_04/
├── app.py
├── tasks.json
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Setup and run

### 1. Open the project folder

Open `TXON_task_04` in VS Code.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate it

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run Flask using the environment's Python directly:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
python app.py
```

Open this address in your browser:

http://127.0.0.1:5000

Stop the development server with `Ctrl + C` in the terminal.

## Data storage

Tasks are saved in `tasks.json` in the project folder. The file is initialized as an empty JSON list. Keep this file when moving or backing up your project if you want to preserve your tasks.

## GitHub submission

```bash
git init
git add .
git commit -m "TXON Task 04 - Flask Task Manager"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of your GitHub repository. The virtual environment is excluded through `.gitignore`.

## Note

This project uses Flask's built-in development server for local testing. For a public production deployment, configure a production WSGI server and persistent storage.
