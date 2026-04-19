FROM python:3.12-slim

# Встановлюємо uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Копіюємо залежності
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Копіюємо проект
COPY . .

# Додаємо venv до PATH
ENV PATH="/app/.venv/bin:$PATH"