# deploy-kit

> Zero to deployed in 5 minutes. CI/CD, Docker, Railway — all preconfigured.

Stop writing boilerplate deployment configs from scratch. `deploy-kit` gives you production-ready templates for Docker, GitHub Actions, and Railway — then validates your project is ready to ship.

## Installation

```bash
pip install -e .
```

Or install directly from requirements:

```bash
pip install click
```

## Quick Start

```bash
# Scaffold all deployment files into your project
cd your-project/
deploy-kit init

# Or copy everything without prompts
deploy-kit init --all

# Check if your project is deploy-ready
deploy-kit check
```

## What's Included

| Template | File | Description |
|---|---|---|
| GitHub Actions | `.github/workflows/ci-cd.yml` | Full CI/CD pipeline — lint (ruff), test (pytest), Docker build, Railway deploy |
| Dockerfile | `Dockerfile` | Multi-stage build, non-root user, health check, gunicorn |
| Docker Compose | `docker-compose.yml` | Local dev stack with PostgreSQL and Redis |
| Railway Config | `railway.toml` | Build and deploy settings for Railway |
| Procfile | `Procfile` | Process file compatible with Railway and Heroku |

## Commands

### `deploy-kit init`

Interactively copies deployment templates into your project. Use `--all` to skip prompts and copy everything.

```
Options:
  --all          Copy all templates without prompting
  --dest PATH    Destination directory (default: current directory)
```

### `deploy-kit check`

Validates that your project has the required files for deployment:

- `Dockerfile`
- `.github/workflows/` (CI/CD)
- `Procfile`
- `requirements.txt`

Also checks for optional but recommended files like `docker-compose.yml`, `railway.toml`, `.env.example`, and `README.md`.

```
Options:
  --path PATH    Project directory to check (default: current directory)
```

## Project Structure

```
deploy-kit/
├── deploy_kit/
│   ├── __init__.py
│   └── main.py
├── templates/
│   ├── github-actions.yml
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── railway.toml
│   └── Procfile
├── setup.py
├── requirements.txt
├── LICENSE
└── README.md
```

## License

MIT License — see [LICENSE](LICENSE) for details.

---

Built by **Altitudz**
