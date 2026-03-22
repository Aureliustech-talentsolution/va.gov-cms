"""Drush command wrapper for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.command("drush")
@click.argument("args", nargs=-1)
@click.pass_context
def drush_cmd(ctx, args):
    """Run Drush commands against the VA.gov CMS Drupal installation.

    \b
    Examples:
      vacms drush cr              Clear all caches
      vacms drush status          Show Drupal status
      vacms drush cex             Export configuration
      vacms drush cim             Import configuration
      vacms drush updb            Run database updates
      vacms drush uli             Generate one-time login link
      vacms drush sql-dump        Dump the database

    All arguments are passed directly to Drush.
    """
    cmd = "composer va:drush -- " + " ".join(args) if args else "composer va:drush -- status"
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
