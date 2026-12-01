# 📋 Трекер задач (Task Tracker)

![Python](https://shields.io)
![FastAPI](https://shields.io)
![PostgreSQL](https://shields.io)
![SQLAlchemy](https://shields.io)

---

## 📖 Описание проекта

Клиент-серверное приложение для управления списком задач (To-Do). В проекте реализована гибридная архитектура взаимодействия с использованием двух протоколов:

1. **HTTP / REST API** — для выполнения стандартных CRUD-операций над задачами (создание, просмотр, редактирование, удаление).
2. **WebSocket** — для двустороннего обмена сообщениями в реальном времени и мгновенной рассылки уведомлений всем подключенным клиентам.

---

## 🛠 Стек технологий

* **Язык:** Python 3.14
* **Веб-фреймворк:** FastAPI + Uvicorn
* **База данных:** PostgreSQL
* **ORM и валидация:** SQLAlchemy, Pydantic
* **Тестирование:** Pytest

---

## 📂 Структура проекта

```text
├── main.py          # Точка входа, маршруты REST API и обработчик WebSocket
├── models.py        # ORM-модели таблиц базы данных (SQLAlchemy)
├── schemas.py       # Pydantic-схемы для валидации входящих и исходящих данных
├── database.py      # Настройка подключения к PostgreSQL
├── test_main.py     # Модульные и интеграционные тесты (Pytest)
├── client.html      # Веб-клиент для проверки работы WebSocket
├── requirements.txt # Список зависимостей проекта
└── .env             # Переменные окружения (не отслеживается в Git)
```

---

## 🚀 Установка и запуск

### 1. Клонирование репозитория
```bash
git clone https://github.com/kyoshisu/client_server_app.git
cd client_server_app
```

### 2. Настройка виртуального окружения и установка зависимостей
```bash
python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Подготовка базы данных
Создайте пустую базу данных в PostgreSQL с именем `client_server_db`.

Затем создайте файл `.env` в корневой папке проекта и добавьте строку подключения (указав ваш пароль от PostgreSQL):
```env
DATABASE_URL=postgresql+psycopg2://postgres:ПАРОЛЬ@localhost:5432/client_server_db
```

### 4. Запуск сервера
```bash
uvicorn main:app --reload
```
После запуска сервер будет доступен по адресу: `http://127.0.0.1:8000`

---

## 🧪 Проверка работы и тестирование

* **Тестирование REST API:** Перейдите в интерактивную документацию Swagger UI по ссылке:  
  👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **Тестирование WebSocket:** Откройте файл `client.html` в браузере (рекомендуется открыть сразу в двух разных вкладках/окнах, чтобы увидеть мгновенную синхронизацию сообщений).
* **Запуск автотестов:**
  ```bash
  python -m pytest test_main.py -v
  ```