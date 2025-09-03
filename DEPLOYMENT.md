# Production Deployment

This project ships a production-ready Docker setup using Gunicorn (app), Caddy (reverse proxy/TLS), and PostgreSQL.

## Quick Start (Docker Compose)
- Copy env template: `cp standalone/docker.env.template standalone/docker.env` and set values (`DJANGO_HELPDESK_SECRET_KEY`, `DJANGO_HELPDESK_ALLOWED_HOSTS`, DB, SMTP).
- Start services: `cd standalone && docker compose -f docker-compose.yml up -d`.
- App serves on ports 80/443 via Caddy. Default app port is `8000` inside the network.

## Health Checks
- App exposes `GET /healthz` for container health. Dockerfile includes a `HEALTHCHECK` probing this endpoint.

## Data & Files
- Media uploads persist in the `helpdesk_data` volume (`/data/media`).
- Static files are collected at build time and served by WhiteNoise.

## Operations
- Migrations run on startup; logs stream to stdout.
- Email polling runs via cron inside the app container. Set SMTP env vars for outbound mail.

## Hardening Tips
- Set strong `DJANGO_HELPDESK_SECRET_KEY`, specific `DJANGO_HELPDESK_ALLOWED_HOSTS`.
- Use managed Postgres and route traffic through a TLS-terminating proxy (Caddy auto-TLS or your own).
- Consider adding Redis and Celery worker if you scale background tasks.
