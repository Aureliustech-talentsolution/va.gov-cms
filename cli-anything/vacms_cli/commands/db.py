"""Database commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def db(ctx):
    """Database operations for the VA.gov CMS.

    \b
    Available commands:
      sync       Download and import sanitized production database
      sync-eks   Download and import database for EKS environments
      migrate    Copy migration configs and run config import
    """
    pass


@db.command("sync")
@click.pass_context
def db_sync(ctx):
    """Download and import sanitized production database from S3."""
    result = run_command("./scripts/sync-db.sh", timeout=1800)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@db.command("sync-eks")
@click.pass_context
def db_sync_eks(ctx):
    """Download and import sanitized production database (EKS)."""
    result = run_command("./scripts/sync-db-eks.sh", timeout=1800)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@db.command("migrate")
@click.pass_context
def db_migrate(ctx):
    """Copy migration configs to config/sync and run config import."""
    result = run_command("composer va:migrate:sync")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
