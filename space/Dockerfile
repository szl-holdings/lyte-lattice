# Hugging Face Space — Python hologram. No npm ci.
# Flatten-compatible: Hub payload is Dockerfile + server.py + index.html + README + LICENSE.
# Base: python:3.15-slim through mirror.gcr.io, pinned to a multi-arch OCI image-index
# digest (3.15.2-slim-trixie; includes linux/amd64; index re-read from mirror.gcr.io on
# 2026-11-06). Dependabot (docker, /space) moves the tag and the digest together.
FROM mirror.gcr.io/library/python:3.15-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=7860
COPY server.py ./server.py
COPY index.html ./index.html
EXPOSE 7860
CMD ["python", "-u", "server.py"]
