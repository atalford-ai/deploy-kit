"""deploy-kit CLI — scaffold production deployment configs in seconds."""

import os
import shutil
from pathlib import Path

import click

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

TEMPLATES = {
    "github-actions.yml": {
        "dest": ".github/workflows/ci-cd.yml",
        "description": "GitHub Actions CI/CD pipeline (lint, test, build, deploy)",
    },
    "Dockerfile": {
        "dest": "Dockerfile",
        "description": "Multi-stage Docker build for Python apps",
    },
    "docker-compose.yml": {
        "dest": "docker-compose.yml",
        "description": "Local dev stack (app + PostgreSQL + Redis)",
    },
    "railway.toml": {
        "dest": "railway.toml",
        "description": "Railway deployment configuration",
    },
    "Procfile": {
        "dest": "Procfile",
        "description": "Process file for Railway / Heroku",
    },
}

REQUIRED_FILES = [
    "Dockerfile",
    ".github/workflows",
    "Procfile",
    "requirements.txt",
]


@click.group()
@click.version_option(package_name="deploy-kit")
def cli():
    """deploy-kit: Zero to deployed in 5 minutes.

    CI/CD, Docker, Railway — all preconfigured.
    """


@cli.command()
@click.option(
    "--all",
    "install_all",
    is_flag=True,
    default=False,
    help="Copy all templates without prompting.",
)
@click.option(
    "--dest",
    default=".",
    type=click.Path(),
    help="Destination directory (default: current directory).",
)
def init(install_all, dest):
    """Copy deployment templates into your project."""
    dest = Path(dest).resolve()

    if not dest.exists():
        dest.mkdir(parents=True)

    click.echo()
    click.secho("  deploy-kit init", fg="cyan", bold=True)
    click.secho("  Setting up deployment templates...\n", fg="white")

    copied = 0

    for name, info in TEMPLATES.items():
        if not install_all:
            include = click.confirm(
                f"  Include {name}? ({info['description']})", default=True
            )
            if not include:
                continue

        src = TEMPLATES_DIR / name
        target = dest / info["dest"]

        if target.exists():
            overwrite = click.confirm(
                click.style(f"  {info['dest']} already exists. Overwrite?", fg="yellow"),
                default=False,
            )
            if not overwrite:
                click.secho(f"  Skipped {info['dest']}", fg="yellow")
                continue

        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        click.secho(f"  + {info['dest']}", fg="green")
        copied += 1

    click.echo()
    if copied:
        click.secho(f"  Done! {copied} template(s) copied.", fg="green", bold=True)
    else:
        click.secho("  No templates were copied.", fg="yellow")
    click.echo()


@cli.command()
@click.option(
    "--path",
    default=".",
    type=click.Path(exists=True),
    help="Project directory to check (default: current directory).",
)
def check(path):
    """Validate that your project has all required deploy files."""
    project = Path(path).resolve()

    click.echo()
    click.secho("  deploy-kit check", fg="cyan", bold=True)
    click.secho(f"  Scanning {project}\n", fg="white")

    passed = 0
    failed = 0

    for req in REQUIRED_FILES:
        target = project / req
        if target.exists():
            click.secho(f"  [ok]   {req}", fg="green")
            passed += 1
        else:
            click.secho(f"  [MISS] {req}", fg="red")
            failed += 1

    # Extra checks
    extras = {
        "docker-compose.yml": "Local dev stack (docker-compose.yml)",
        "railway.toml": "Railway config (railway.toml)",
        ".env.example": "Environment variable template (.env.example)",
        "README.md": "Project README",
    }

    click.echo()
    click.secho("  Optional files:", fg="white", bold=True)
    for filepath, label in extras.items():
        target = project / filepath
        if target.exists():
            click.secho(f"  [ok]   {label}", fg="green")
        else:
            click.secho(f"  [---]  {label}", fg="yellow")

    click.echo()
    if failed == 0:
        click.secho(
            f"  All {passed} required files present. Ready to deploy!",
            fg="green",
            bold=True,
        )
    else:
        click.secho(
            f"  {failed} required file(s) missing. Run `deploy-kit init` to fix.",
            fg="red",
            bold=True,
        )
    click.echo()

    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    cli()
