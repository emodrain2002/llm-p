# llm-p

FastAPI-приложение с JWT-аутентификацией, SQLite и интеграцией с LLM через OpenRouter.

## Запуск

1. Установить `uv`:

```bash
pip install uv
```

2. Создать виртуальное окружение:

```bash
uv venv
source .venv/bin/activate
```

3. Установить зависимости:

```bash
uv pip install -r <(uv pip compile pyproject.toml)
```

4. Создать `.env` из примера и заполнить `OPENROUTER_API_KEY`:

```bash
cp .env.example .env
```

Пример переменных:

```env
APP_NAME=llm-p
ENV=local
JWT_SECRET=change_me_super_secret
JWT_ALG=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
SQLITE_PATH=./app.db
OPENROUTER_API_KEY=
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=stepfun/step-3.5-flash:free
OPENROUTER_SITE_URL=https://example.com
OPENROUTER_APP_NAME=llm-fastapi-openrouter
```

5. Запустить приложение:

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger: `http://127.0.0.1:8000/docs`

## Что реализовано

- JWT-аутентификация и авторизация пользователей
- регистрация и логин через Swagger
- защищённые эндпоинты с `Bearer` токеном
- отправка запросов в LLM через OpenRouter
- сохранение истории диалога в SQLite
- очистка истории текущего пользователя

## Эндпоинты

- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`
- `POST /chat`
- `GET /chat/history`
- `DELETE /chat/history`

## Скриншоты

Регистрация `student_surname@email.com`

![registration](assets/image.png)

Логин и получение JWT

![login](assets/image-1.png)

Авторизация в Swagger

![authorization](assets/image-2.png)

Проверка текущего пользователя

![get me](assets/image-3.png)

Отправка запроса в LLM

![chat](assets/image-4.png)

История сообщений

![history](assets/image-5.png)

Очистка истории

![delete history](assets/image-6.png)

Пустая история после очистки

![cleared history](assets/image-7.png)
