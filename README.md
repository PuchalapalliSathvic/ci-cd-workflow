# ci-cd-workflow

A simple yet handy To-Do List CLI built in Python, designed to help you 
keep track of your tasks.

## What it does
- Add tasks with ease
- View all your tasks at a glance
- Mark tasks as completed when you are done
- Delete tasks you no longer need
- Persists your tasks in a JSON file so nothing is ever lost

## How to run

```bash
python src/app.py add "Buy groceries"
python src/app.py list
python src/app.py done 1
python src/app.py delete 1
```

## CI/CD
Every pull request to `main` automatically triggers a GitHub Actions workflow 
that runs flake8 to ensure code quality is maintained before any changes 
are merged in.

Thank you for checking out this project, I hope you find it useful!
