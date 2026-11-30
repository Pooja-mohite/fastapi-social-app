
FROM python:3.14-slim

WORKDIR /app

RUN apt-get update && apt-get install -y nginx gettext-base \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project

COPY . .

COPY nginx.conf.template /etc/nginx/templates/nginx.conf.template

COPY start.sh /start.sh
RUN chmod +x /start.sh

ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1

CMD ["/start.sh"]
