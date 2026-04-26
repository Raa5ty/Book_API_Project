# Book API Project

RESTful API для управления библиотекой книг с поддержкой категорий (жанров). Проект реализован на Django REST Framework с автоматической документацией Swagger.

## 📚 О проекте

Проект предоставляет API для:

- CRUD операций с книгами
- CRUD операций с категориями книг (жанры)
- Вложенного вывода книг в категориях
- Автоматической документации через Swagger UI

### Технологии

- Django 6.0.4
- Django REST Framework 3.17.1
- drf-spectacular (OpenAPI/Swagger документация)
- SQLite3 (база данных)

## 🚀 Установка и запуск

### 1. Клонирование проекта


### 2. Создание виртуального окружения

**Windows:**

```
python -m venv .venv
.venv\Scripts\activate
```

**Mac/Linux:**

```
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```
pip install -r requirements.txt
```

### 4. Применение миграций (при необходимости)

```
cd myproject
python manage.py makemigrations api
python manage.py migrate
```

### 6. Запуск сервера

```
python manage.py runserver
```

Сервер запустится по адресу: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)


## 📖 Документация API

После запуска сервера документация доступна по адресам:

* **Swagger UI** (интерактивная документация): [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
* **ReDoc** (альтернативный вид): [http://127.0.0.1:8000/api/redoc/](http://127.0.0.1:8000/api/redoc/)
* **OpenAPI Schema** (JSON): [http://127.0.0.1:8000/api/schema/](http://127.0.0.1:8000/api/schema/)

## 🔌 Эндпоинты API

### Категории книг

| Метод | URL                              | Описание                                                              |
| ---------- | -------------------------------- | ----------------------------------------------------------------------------- |
| GET        | `/api/categories/`             | Получить список всех категорий                     |
| POST       | `/api/categories/`             | Создать новую категорию                                  |
| GET        | `/api/categories/{id}/`        | Получить категорию по ID                                   |
| PUT        | `/api/categories/{id}/`        | Полностью обновить категорию                        |
| PATCH      | `/api/categories/{id}/`        | Частично обновить категорию                          |
| DELETE     | `/api/categories/{id}/`        | Удалить категорию                                             |
| GET        | `/api/categories/{id}/detail/` | Получить категорию с вложенными книгами ⭐ |

### Книги

| Метод | URL                  | Описание                                |
| ---------- | -------------------- | ----------------------------------------------- |
| GET        | `/api/books/`      | Получить список всех книг |
| POST       | `/api/books/`      | Добавить новую книгу          |
| GET        | `/api/books/{id}/` | Получить книгу по ID             |
| PUT        | `/api/books/{id}/` | Полностью обновить книгу  |
| PATCH      | `/api/books/{id}/` | Частично обновить книгу    |
| DELETE     | `/api/books/{id}/` | Удалить книгу                       |


## 📁 Структура проекта

```
Book_API_project/
└── myproject/
    ├── manage.py
    ├── db.sqlite3
    ├── myproject/
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── api/
        ├── models.py          # Модели Book и Category
        ├── serializers.py     # Сериализаторы (плоский и вложенный)
        ├── views.py           # Представления (CRUD + детальный вывод)
        ├── urls.py            # Маршруты API
        ├── admin.py           # Регистрация моделей в админке
        └── migrations/        # Миграции базы данных
```


## 📄 Лицензия

Учебный проект для курса по Django REST Framework.

## 👨‍💻 Автор


Разработано в рамках курса "Python Course M. Dehgunov", Урок #24 DRF.
