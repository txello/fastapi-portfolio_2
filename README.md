# Калькулятор материалов - FastAPI

## Цель проекта

* Создать запросы для подсчёта метариалов и их запись в `PostgreSQL`.
* Показать пример работы с `FastAPI`(портфолио)

## Затрачено времени

Начало: `14:15 15.11.2025`, Конец: `16:40 15.11.2025`

## Запуск проекта

```console
docker-compose up --build
```

## Ручная установка

```console
cd calc_proj
pip install -r requirements/linux.txt
```

## Переменные окружения для приложения

```conf
FASTAPI_HOST: "0.0.0.0" # Адрес хоста для FastAPI
FASTAPI_PORT: "8000" # Порт для FastAPI
FASTAPI_DEBUG: "True" # Включить режим отладки FastAPI
FASTAPI_DOCS: "True" # Включить документацию FastAPI
FASTAPI_DOCS_URL: "/docs" # URL для документации FastAPI
# Настройки базы данных
DB_ENGINE: "postgresql+asyncpg" # Движок базы данных
DB_HOST: "host.docker.internal" # Адрес хоста базы данных
DB_PORT: "5432" # Порт базы данных
DB_NAME: "calc_db" # Имя базы данных
DB_USER: "user" # Пользователь базы данных
DB_PASSWORD: "password" # Пароль базы данных
```

## База данных

```sql
tokens:
id SERIAL,
total_cost_rub NUMERIC,
created_at TIMESTAMP
```

## Запросы

```json
curl -X POST "http://localhost:8000/v1/materials" \
-H "Content-Type: application/json" \
-d '{
    "materials": [
        {"name": "steel", "qty": 120, "price_rub": 54.5},
        {"name": "copper", "qty": 12.3,  "price_rub": 640.0}
    ]
}'

response: {
    { "total_cost_rub": 14412.00 }
}


curl -X GET "http://localhost:8000/v1/materials/last"

response: {
    "results": [
        {
            "id": 1,
            "total_cost_rub": 14412,
            "created_at": "2025-11-15T11:36:57.788653"
        }
    ]
}
```
