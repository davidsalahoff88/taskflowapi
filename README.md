# TaskFlow API

Сервис для учёта задач команды: пользователи, проекты, метки, задачи и комментарии к ним.

**Стек:** Python 3.12 · FastAPI · SQLAlchemy 2 · Alembic · PostgreSQL 16 · Docker Compose

---

## Быстрый старт

Нужен только Docker (Docker Desktop на Windows/macOS).

```bash
git clone https://github.com/davidsalahoff88/taskflowapi.git
cd taskflowapi
cp .env.example .env          # необязательно: без .env используются значения по умолчанию
docker compose up --build
```

Готово:

| Что | Адрес |
|---|---|
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Проверка БД | http://localhost:8000/health |

При старте контейнер `api` ждёт, пока PostgreSQL станет доступен, применяет миграции
(`alembic upgrade head`) и только потом запускает uvicorn.

Данные PostgreSQL лежат в volume `postgres_data` и переживают `docker compose down` / `up`.
Полная очистка: `docker compose down -v`.

## Переменные окружения

| Переменная | По умолчанию | Назначение |
|---|---|---|
| `DB_NAME` | `taskflow` | имя базы |
| `DB_USER` | `taskflow` | пользователь PostgreSQL |
| `DB_PASSWORD` | `taskflow` | пароль PostgreSQL |
| `DATABASE_URL` | собирается в compose | строка подключения для API и Alembic (хост — сервис `db`) |

## Эндпоинты

Ресурсы: `users`, `projects`, `labels`, `tasks`, `comments`.

```
GET    /v1/{resource}          список (limit, offset)
GET    /v1/{resource}/{id}     одна запись
POST   /v1/{resource}          создать            -> 201
PATCH  /v1/{resource}/{id}     изменить часть полей
DELETE /v1/{resource}/{id}     удалить            -> 204
GET    /health                 проверка соединения с БД
```

Фильтры:

- `GET /v1/tasks?project_id=1&status=open`
- `GET /v1/comments?task_id=1`

Ответы об ошибках:

| Код | Когда |
|---|---|
| 404 | записи с таким id нет |
| 422 | неверные данные, неизвестные поля или попытка передать `id` / `created_at` |
| 409 | повтор уникального значения (email, имя метки), ссылка на несуществующую запись, удаление пользователя с комментариями |

## Примеры

**1. Пользователь, проект и метка**

```bash
curl -s -X POST localhost:8000/v1/users -H "Content-Type: application/json" \
     -d '{"email":"david@example.com","display_name":"Давид","role":"admin"}'

curl -s -X POST localhost:8000/v1/projects -H "Content-Type: application/json" \
     -d '{"name":"Мобильное приложение","description":"Релиз в январе"}'

curl -s -X POST localhost:8000/v1/labels -H "Content-Type: application/json" \
     -d '{"name":"backend","color":"#16a34a"}'
```

**2. Задача и комментарий**

```bash
curl -s -X POST localhost:8000/v1/tasks -H "Content-Type: application/json" \
     -d '{"project_id":1,"assignee_id":1,"label_id":1,"title":"Настроить CI","priority":"high"}'

curl -s -X POST localhost:8000/v1/comments -H "Content-Type: application/json" \
     -d '{"task_id":1,"author_id":1,"body":"Беру в работу"}'
```

**3. Фильтр и смена статуса**

```bash
curl -s "localhost:8000/v1/tasks?project_id=1&status=open"
curl -s -X PATCH localhost:8000/v1/tasks/1 -H "Content-Type: application/json" -d '{"status":"done"}'
```

**4. Конфликт (409)**

```bash
curl -i -X DELETE localhost:8000/v1/users/1    # у пользователя есть комментарий
```

## Схема базы

```
users ──< tasks.assignee_id   (ON DELETE SET NULL)
labels ──< tasks.label_id     (ON DELETE SET NULL)
projects ──< tasks.project_id (ON DELETE CASCADE)
tasks ──< comments.task_id    (ON DELETE CASCADE)
users ──< comments.author_id  (ON DELETE RESTRICT)
```

Схема создаётся только миграцией `alembic/versions/20261205_7c2e91a4d0b3_create_taskflow_schema.py`.

Проверка миграций в работающем контейнере:

```bash
docker compose exec api alembic downgrade base
docker compose exec api alembic upgrade head
```

## Структура проекта

```
app/
├── main.py              сборка приложения
├── core/                настройки, обработчик ошибок БД (409)
├── db/                  Base, engine, сессия
├── models/              ORM-модели (по файлу на таблицу)
├── schemas/             Pydantic-схемы In / Patch / Out
└── api/
    ├── deps.py          сессия, поиск записи или 404
    └── routes/          users, projects, labels, tasks, comments, health
alembic/                 миграции
docker/entrypoint.sh     миграции + запуск uvicorn
```

## Ветки

Работа ведётся по Git Flow, см. [students/davidsalahoff88/GIT_FLOW.md](students/davidsalahoff88/GIT_FLOW.md).
