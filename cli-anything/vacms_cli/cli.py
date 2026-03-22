"""VA.gov CMS CLI - Main entry point.

Agent-controllable CLI for the VA.gov Content Management System.
Generated following CLI-Anything methodology for agent-native software.
"""

import click

from vacms_cli import __version__
from vacms_cli.commands.test import test
from vacms_cli.commands.build import build
from vacms_cli.commands.lint import lint
from vacms_cli.commands.db import db
from vacms_cli.commands.drush import drush_cmd
from vacms_cli.commands.theme import theme
from vacms_cli.commands.web import web
from vacms_cli.commands.env import env
from vacms_cli.commands.status import status


@click.group()
@click.option("--json", "json_mode", is_flag=True, default=False, help="Output results as JSON for agent consumption.")
@click.version_option(version=__version__, prog_name="vacms")
@click.pass_context
def cli(ctx, json_mode):
    """VA.gov CMS CLI - Agent-controllable command-line interface.

    Wraps all VA.gov CMS development commands (composer, drush, npm, scripts)
    into a unified CLI with structured JSON output for AI agent consumption.

    \b
    Command Groups:
      test    Run tests (phpunit, cypress, phpstan, eslint, etc.)
      build   Build operations (frontend, next.js, javascript)
      lint    Code linting and formatting
      db      Database operations (sync, backup)
      drush   Drupal Drush commands
      theme   Theme compilation and watching
      web     Content-build operations
      env     Development environment management
      status  Project status and health checks
    """
    ctx.ensure_object(dict)
    ctx.obj["json_mode"] = json_mode


cli.add_command(test)
cli.add_command(build)
cli.add_command(lint)
cli.add_command(db)
cli.add_command(drush_cmd, name="drush")
cli.add_command(theme)
cli.add_command(web)
cli.add_command(env)
cli.add_command(status)


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
