#!/bin/sh
set -e

# Default port for local Docker testing
export PORT="${PORT:-10000}"

# Frontend connects directly to FastAPI inside the container
export API_URL="http://127.0.0.1:8000"

# Start FastAPI backend
uvicorn app.app:app --host 127.0.0.1 --port 8000 --root-path /api &

# Start Streamlit frontend
streamlit run frontend.py \
    --server.address 127.0.0.1 \
    --server.port 8501 \
    --server.headless true &

# Generate Nginx configuration using Render's PORT
envsubst '${PORT}' < /etc/nginx/templates/nginx.conf.template \
    > /etc/nginx/conf.d/default.conf

# Start Nginx in foreground
exec nginx -g "daemon off;"
