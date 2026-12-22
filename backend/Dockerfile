FROM ubuntu:24.04

# ffmpeg assembles the films; the GL libraries are needed by Skia, which draws the motion graphics.
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates \
        python3 python3-venv ffmpeg libegl1 libgl1 libgles2 libfontconfig1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never PATH=/app/.venv/bin:$PATH PYTHONUNBUFFERED=1
COPY pyproject.toml uv.lock ./
RUN python3 -m venv /opt/uv && /opt/uv/bin/pip install --no-cache-dir 'uv==0.11.*' && /opt/uv/bin/uv sync --frozen --no-dev --no-install-project
COPY alembic.ini ./
COPY app app
COPY migrations migrations
COPY assets assets

RUN useradd --uid 10001 --create-home reelforge && mkdir -p /data /models && chown reelforge /data /models
USER reelforge
ENV RF_DATA_DIR=/data RF_VOICE_MODEL_DIR=/models
EXPOSE 8000
# Only the reverse proxy can reach this port, so its forwarded headers are trusted.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2", "--proxy-headers", "--forwarded-allow-ips", "*"]
