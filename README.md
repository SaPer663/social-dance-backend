# Social Dance Backend

Backend-часть портала социальных танцев. Представляет собой REST API для управления танцевальными мероприятиями: публикации событий, их поиска и фильтрации, управления танцевальными направлениями, типами мероприятий и профилями пользователей.

API обслуживает фронтенд-приложение и позволяет организаторам создавать мероприятия, а участникам — находить интересующие их события по городу, стилю танца, типу и датам проведения.

## Возможности

- Регистрация и аутентификация пользователей по email с выдачей JWT-токенов (RS256)
- Сброс пароля по электронной почте
- Создание, редактирование и удаление танцевальных мероприятий
- Загрузка баннера мероприятия в формате Base64
- Фильтрация мероприятий по городу, организатору, типу, танцевальным направлениям и диапазону дат
- Поиск мероприятий по названию города
- Управление справочниками: типы мероприятий, танцевальные направления, школы
- Автоматическая деактивация завершённых мероприятий и удаление их баннеров (фоновая задача Celery)
- OpenAPI-документация с интерфейсом Swagger UI (`/api/docs/`)
- Административная панель Django

## Технологический стек

**Язык и рантайм:**
- Python 3.10

**Фреймворки:**
- Django 4.2.1
- Django REST Framework 3.14.0
- Uvicorn 0.21.1 (ASGI-сервер, разработка)
- Gunicorn + UvicornWorker (продакшен)

**База данных:**
- PostgreSQL (psycopg2 2.9.6)

**Кэш и очереди:**
- Redis 6
- Celery 5.2.7
- django-celery-beat 2.5.0 (расписание задач через БД)
- Flower 1.2.0 (мониторинг Celery)

**Аутентификация:**
- djangorestframework-simplejwt 5.2.2
- Djoser 2.2.0

**Инфраструктура:**
- Docker / Docker Compose
- Traefik (reverse proxy, TLS в продакшене)
- Nginx (раздача медиафайлов в продакшене)

**Дополнительные библиотеки:**
- drf-spectacular 0.26.1 (OpenAPI/Swagger)
- django-filter 22.1 (фильтрация QuerySet)
- django-cors-headers 3.14.0
- drf-extra-fields 3.4.0 (Base64ImageField)
- whitenoise 6.4.0 (статические файлы)
- argon2-cffi 21.3.0 (хеширование паролей)
- django-environ 0.10.0 (конфигурация через переменные окружения)
- Pillow 9.5.0 (обработка изображений)

## Архитектура проекта

Проект следует стандартной многоуровневой архитектуре Django с разделением на приложения.

Запросы поступают через ASGI (Uvicorn/Gunicorn) в Django URL-диспетчер. API-запросы обрабатываются DRF ViewSet-ами, бизнес-логика сосредоточена в моделях и сериализаторах. Все модели наследуются от `CoreModel` (общий базовый класс с полями `created_at` / `modified_at`).

Фоновые задачи выполняются асинхронно через Celery с брокером Redis. Расписание задач хранится в базе данных (django-celery-beat). Задача `util_event` ежедневно проверяет завершённые мероприятия, деактивирует их и удаляет загруженные баннеры.

В продакшен-конфигурации Traefik терминирует TLS и проксирует трафик на Django-контейнер. Nginx раздаёт медиафайлы из общего Docker volume.

JWT-токены подписываются по алгоритму RS256. Время жизни access-токена — 1 час, refresh-токена — 24 часа, с ротацией при обновлении.

## Структура проекта

```
apps/
  users/          — приложение пользователей (модели User, School; API аутентификации)
    api/          — сериализаторы и представления пользовательского API
    migrations/   — миграции базы данных
  events/         — приложение мероприятий (модели Event, EventType, DanceStyle)
    migrations/   — миграции базы данных

common/
  models.py       — базовый абстрактный класс CoreModel

config/
  settings/
    base.py       — общие настройки
    local.py      — настройки для локальной разработки
    production.py — продакшен-настройки
    test.py       — настройки для тестов
    dev_prod.py   — настройки dev/prod-гибрида
  api_router.py   — регистрация API-маршрутов
  urls.py         — корневой URL-конфиг
  celery_app.py   — инициализация Celery
  asgi.py         — ASGI-точка входа
  wsgi.py         — WSGI-точка входа

social_dance/
  contrib/        — кастомные миграции django.contrib.sites
  static/         — статические файлы проекта
  templates/      — шаблоны (в т.ч. шаблоны писем)
  media/          — медиафайлы (загруженные баннеры)
  utils/
    storages.py   — утилиты работы с хранилищем файлов

compose/
  local/          — Dockerfile и скрипты запуска для локального окружения
  production/     — Dockerfile и конфигурации для продакшена (django, postgres, traefik, nginx)

requirements/
  base.txt        — базовые зависимости
  local.txt       — зависимости для разработки и тестирования
  production.txt  — продакшен-зависимости

.envs/
  .local/         — переменные окружения для локального запуска
  .production/    — переменные окружения для продакшена

local.yml         — Docker Compose для локальной разработки
production.yml    — Docker Compose для продакшена
```

## Требования

- Docker и Docker Compose
- (для запуска без Docker) Python 3.10, PostgreSQL, Redis

## Установка

**1. Клонировать репозиторий:**

```bash
git clone <url-репозитория>
cd Social-dance-backend
```

**2. Создать файлы переменных окружения:**

```bash
mkdir -p .envs/.local
```

Создать файл `.envs/.local/.django`:

```ini
DJANGO_SETTINGS_MODULE=config.settings.local
DJANGO_SECRET_KEY=<секретный-ключ>
USE_DOCKER=yes
CELERY_BROKER_URL=redis://redis:6379/0
EMAIL_HOST=mailhog
EMAIL_PORT=1025
EMAIL_USE_TLS=False
DEFAULT_FROM_EMAIL=admin@mail.com
DOMAIN=localhost
```

Создать файл `.envs/.local/.postgres`:

```ini
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=social_dance
POSTGRES_USER=<пользователь>
POSTGRES_PASSWORD=<пароль>
DATABASE_URL=postgres://<пользователь>:<пароль>@postgres:5432/social_dance
```

**3. Собрать и запустить контейнеры:**

```bash
docker compose -f local.yml build
docker compose -f local.yml up
```

## Конфигурация

Конфигурация осуществляется через переменные окружения, читаемые из файлов в директории `.envs/`.

### Переменные Django (`.envs/.local/.django` / `.envs/.production/.django`)

| Переменная | Описание | Пример |
|---|---|---|
| `DJANGO_SETTINGS_MODULE` | Модуль настроек | `config.settings.local` |
| `DJANGO_SECRET_KEY` | Секретный ключ Django | строка |
| `DJANGO_DEBUG` | Режим отладки | `True` / `False` |
| `DJANGO_ALLOWED_HOSTS` | Разрешённые хосты | `.example.com` |
| `DJANGO_ADMIN_URL` | URL административной панели | `admin/` |
| `DATABASE_URL` | Строка подключения к БД | `postgres://user:pass@host:5432/db` |
| `CELERY_BROKER_URL` | URL брокера Celery | `redis://redis:6379/0` |
| `REDIS_URL` | URL Redis (для кэша в продакшене) | `redis://redis:6379/0` |
| `USE_DOCKER` | Признак запуска в Docker | `yes` |
| `SIMPLE_JWT_ACCESS_TOKEN_LIFETIME` | Время жизни access-токена, сек | `3600` |
| `SIMPLE_JWT_REFRESH_TOKEN_LIFETIME` | Время жизни refresh-токена, сек | `86400` |
| `PASSWORD_RESET_CONFIRM_URL` | Шаблон URL подтверждения сброса пароля | `#/reset/{uid}/{token}` |
| `SITE_NAME` | Название сайта | `Social Dance` |
| `DEFAULT_FROM_EMAIL` | Адрес отправителя писем | `noreply@example.com` |
| `EMAIL_HOST` | SMTP-хост | `smtp.example.com` |
| `EMAIL_PORT` | SMTP-порт | `587` |
| `EMAIL_USE_TLS` | Использовать TLS | `True` |
| `EMAIL_HOST_USER` | Логин SMTP | строка |
| `EMAIL_HOST_PASSWORD` | Пароль SMTP | строка |
| `DOMAIN` | Домен сайта | `example.com` |
| `CELERY_FLOWER_USER` | Логин для Flower | строка |
| `CELERY_FLOWER_PASSWORD` | Пароль для Flower | строка |

### Переменные PostgreSQL (`.envs/.local/.postgres` / `.envs/.production/.postgres`)

| Переменная | Описание |
|---|---|
| `POSTGRES_HOST` | Хост PostgreSQL |
| `POSTGRES_PORT` | Порт PostgreSQL |
| `POSTGRES_DB` | Имя базы данных |
| `POSTGRES_USER` | Пользователь базы данных |
| `POSTGRES_PASSWORD` | Пароль пользователя |

## Запуск проекта

### Локальная разработка (Docker Compose)

```bash
# Запуск всех сервисов (Django, PostgreSQL, Redis, Celery worker, Celery beat, Flower)
docker compose -f local.yml up

# Запуск в фоне
docker compose -f local.yml up -d

# Просмотр логов Django
docker compose -f local.yml logs -f django
```

После запуска сервисы доступны по следующим адресам:
- Приложение Django: `http://localhost:8000`
- Flower (мониторинг Celery): `http://localhost:5555`

### Продакшен

```bash
docker compose -f production.yml up -d
```

В продакшен-конфигурации Gunicorn запускается как ASGI-сервер с UvicornWorker. Traefik слушает на портах 80 и 443.

### Без Docker

```bash
pip install -r requirements/local.txt
export DJANGO_SETTINGS_MODULE=config.settings.local
export DATABASE_URL=postgres://user:pass@localhost:5432/social_dance
export CELERY_BROKER_URL=redis://localhost:6379/0

# Запуск сервера разработки
uvicorn config.asgi:application --host 0.0.0.0 --reload

# Celery worker (в отдельном терминале)
celery -A config.celery_app worker -l INFO

# Celery beat (в отдельном терминале)
celery -A config.celery_app beat -l INFO
```

## Подготовка базы данных

Миграции применяются автоматически при запуске Docker-контейнера (скрипт `compose/local/django/start`). При ручном запуске:

```bash
python manage.py migrate
```

Для создания суперпользователя:

```bash
# Без Docker
python manage.py createsuperuser

# Через Docker
docker compose -f local.yml run --rm django python manage.py createsuperuser
```

Для расписания фоновых задач необходимо создать периодическую задачу через административную панель Django (`/admin/`) в разделе "Periodic tasks", либо через Django shell:

```python
from django_celery_beat.models import PeriodicTask, CrontabSchedule

schedule, _ = CrontabSchedule.objects.get_or_create(
    minute='0', hour='0', day_of_week='*',
    day_of_month='*', month_of_year='*',
)
PeriodicTask.objects.create(
    crontab=schedule,
    name='Деактивация завершённых мероприятий',
    task='apps.events.tasks.util_event',
)
```

## Использование

### Аутентификация

Получение JWT-токенов:

```http
POST /api/auth/jwt/create/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password"
}
```

Ответ:

```json
{
  "access": "<access-token>",
  "refresh": "<refresh-token>"
}
```

Обновление access-токена:

```http
POST /api/auth/jwt/refresh/
Content-Type: application/json

{
  "refresh": "<refresh-token>"
}
```

Все защищённые запросы передают токен в заголовке:

```http
Authorization: Bearer <access-token>
```

### Мероприятия

Список активных мероприятий (доступен без аутентификации):

```http
GET /api/events/
```

Фильтрация мероприятий:

```http
GET /api/events/?city=Москва&dance_styles=Сальса&start_date=2024-01-01&end_date=2024-12-31
GET /api/events/?event_type=1&organizer=5
GET /api/events/?search=Самара
```

Параметры фильтрации:

| Параметр | Описание |
|---|---|
| `city` | Город (поиск без учёта регистра, точное совпадение) |
| `organizer` | ID организатора |
| `event_type` | ID типа мероприятия |
| `dance_styles` | Название танцевального направления (можно несколько) |
| `start_date` | Дата начала не ранее указанной (формат: YYYY-MM-DD) |
| `end_date` | Дата окончания не позднее указанной (формат: YYYY-MM-DD) |
| `search` | Полнотекстовый поиск по городу |

Создание мероприятия (требует аутентификации):

```http
POST /api/events/
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "event_type": 1,
  "dance_styles": [1, 2],
  "title": "Фестиваль сальсы",
  "description": "Описание мероприятия",
  "city": "Москва",
  "address": "ул. Примерная, д. 1",
  "place_name": "Клуб Ритм",
  "start_date": "2024-06-15",
  "start_time": "18:00:00",
  "end_date": "2024-06-16",
  "end_time": "23:00:00",
  "contact_phone": "+79001234567",
  "contact_url": "https://t.me/example",
  "event_url": "https://example.com/event",
  "banner": "<base64-encoded-image>",
  "is_published": true
}
```

Поле `organizer` заполняется автоматически из аутентифицированного пользователя.

Результаты возвращаются постранично (по умолчанию 8 записей на страницу):

```http
GET /api/events/?page=2
```

### Профиль пользователя

```http
GET /api/users/me/
Authorization: Bearer <access-token>
```

### Справочники

```http
GET /api/dances/          — список танцевальных направлений
GET /api/event_types/     — список типов мероприятий
```

### Сброс пароля

Запрос на сброс (письмо будет отправлено на указанный email):

```http
POST /api/users/reset_password/
Content-Type: application/json

{
  "email": "user@example.com"
}
```

Подтверждение нового пароля:

```http
POST /api/users/reset_password_confirm/
Content-Type: application/json

{
  "uid": "<uid-из-письма>",
  "token": "<token-из-письма>",
  "new_password": "newpassword123"
}
```

### Документация API

- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI схема: `http://localhost:8000/api/schema/`

Доступ к документации ограничен пользователями с правами администратора (`is_staff=True`).

## Разработка

### Запуск тестов

```bash
# Через Docker
docker compose -f local.yml run --rm django pytest

# Локально
pytest
```

Конфигурация pytest находится в `pytest.ini`. Тесты используют настройки `config.settings.test` и флаг `--reuse-db` для повторного использования тестовой базы данных между запусками.

### Покрытие кода

```bash
coverage run -m pytest
coverage report
coverage html
```

### Линтинг

```bash
flake8
```

### Сортировка импортов

```bash
isort .
```

### Форматирование кода

```bash
black .
```

### Проверка типов

```bash
mypy social_dance
```

### Pre-commit хуки

В проекте настроен pre-commit. Для активации:

```bash
pre-commit install
```

После этого линтеры и форматтеры будут запускаться автоматически перед каждым коммитом.

### Django shell

```bash
# Через Docker
docker compose -f local.yml run --rm django python manage.py shell_plus

# Локально
python manage.py shell_plus
```

## Заключение

Social Dance Backend — REST API на Django для портала танцевальных мероприятий. Обеспечивает хранение и управление данными о событиях, их участниках и организаторах, с поддержкой фоновой обработки задач через Celery и полным Docker-окружением для разработки и продакшена.
