<<<<<<< HEAD
# Дипломный проект: Веб-сайт для аренды одежды

**Имя Фамилия** — Максим Хоминок

**Логин на GitHub** — kylerhm

**e-mail** — maxim@hominok.ru

---

## Описание проекта

Веб-сайт для аренды одежды, разработанный на Django. Позволяет пользователям размещать объявления о прокате одежды, искать подходящие варианты, оставлять отзывы и взаимодействовать друг с другом.

## Функциональные возможности

- **Размещение объявлений** — пользователи могут создавать объявления с описанием, ценой, местоположением и контактной информацией
- **Поиск и фильтрация** — поиск по ключевым словам, местоположению и цене
- **Редактирование объявлений** — владельцы могут редактировать и удалять свои объявления
- **Аутентификация** — регистрация, вход, выход (CustomUser model)
- **OAuth через Яндекс ID** — быстрый вход через Яндекс аккаунт
- **Модерация** — объявления публикуются только после одобрения модератором
- **Отзывы** — авторизованные пользователи могут оставлять отзывы с рейтингом

## Технологии

- Python 3.13
- Django 5.1
- PostgreSQL 16
- Bootstrap 5
- Docker & docker-compose

## Установка и запуск

### Локальная разработка

```bash
# Создание виртуальной среды
python -m venv myenv
source myenv/bin/activate  # Windows: myenv\Scripts\activate

# Установка зависимостей
pip install -r requirements/local.txt

# Настройка базы данных
# Создайте базу данных PostgreSQL:
# createdb clothing_rentals

# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Запуск сервера
python manage.py runserver
```

### Docker

```bash
# Запуск через Docker Compose
docker-compose up --build

# Доступно по адресу: http://localhost:8000
```

## Структура проекта

```
├── apps/
│   ├── accounts/     # Аутентификация пользователей
│   ├── ads/          # Объявления (CRUD, поиск, модерация)
│   └── reviews/      # Отзывы
├── config/           # Настройки проекта
├── tests/            # Unit-тесты
├── templates/        # Общие шаблоны
├── static/           # Статические файлы
├── media/            # Загруженные файлы
├── Dockerfile        # Docker конфигурация
├── docker-compose.yml
└── requirements/     # Зависимости
```

## Тесты

```bash
python -m pytest tests/ -v
```

## Настройка Яндекс OAuth

### 1. Получение ключей
1. Перейдите на [oauth.yandex.ru](https://oauth.yandex.ru/)
2. Нажмите "Создать приложение"
3. Выберите платформу "Веб-сервис"
4. В настройках приложения добавьте Redirect URI: `http://127.0.0.1:8000/accounts/callback/`
5. Скопируйте Client ID и Client Secret

### 2. Настройка
```bash
# Создайте .env файл из примера
cp .env.example .env

# Вставьте ключи в .env
YANDEX_CLIENT_ID=ваш_client_id
YANDEX_CLIENT_SECRET=ваш_client_secret
```

### 3. Перезапуск
```bash
python manage.py runserver
```

## Доступы

- **Админ-панель:** /admin/ (логин: admin / пароль: admin123)
=======
# Python_Site_FinalProject_Hominok
Дипломный проект "интернет магазин аренды одежды"
>>>>>>> 741c738e8cb6ef15c925c8464212f9f81f4877ab
