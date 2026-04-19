# 💱 Currency Converter

Django + DRF + Celery + Redis + PostgreSQL


### Redis

```bash
docker run -d -p 6379:6379 --name currency-redis redis:7

docker start currency-redis
```

### Перевірка що контейнери запущені

```bash
docker ps
```

## Запуск проекту

Потрібно 3 окремих термінали:

### Термінал 1 — Django сервер

```bash
python manage.py runserver
```

### Термінал 2 — Celery worker

```bash
celery -A config worker --loglevel=info --pool=solo
```

### Термінал 3 — Celery beat (розклад задач)

```bash
celery -A config beat --loglevel=info
```

## API ендпоінти

| Метод | URL | Опис |
|---|---|---|
| GET | `/api/rates/latest/` | Актуальні курси всіх валют |
| GET | `/api/rates/history/?currency=USD&days=30` | Історія курсу за N днів |
| POST | `/api/rates/convert/` | Конвертація суми |
| POST | `/api/rates/refresh/` | Ручне оновлення курсів (dev) |


```
## Зупинка контейнерів

```bash
docker stop currency-db currency-redis
```

## Видалення контейнерів

```bash
docker rm currency-db currency-redis
```