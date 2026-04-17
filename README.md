# Django Task Tracker API

Учебный проект на Django + Django REST Framework.

## Что реализовано
- CRUD API для задач
- модель Task
- Django admin
- кастомный middleware для логирования запросов
- заголовок X-Process-Time в response

## Стек
- Python
- Django
- Django REST Framework
- SQLite

## Запуск
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Эндпоинты
- GET /api/tasks/
- POST /api/tasks/
- GET /api/tasks/<id>/
- PUT /api/tasks/<id>/
- DELETE /api/tasks/<id>/