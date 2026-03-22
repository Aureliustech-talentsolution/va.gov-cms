"""Theme commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def theme(ctx):
    """Theme compilation and development.

    \b
    Available commands:
      compile   Compile the VA.gov Claro theme (SCSS -> CSS)
      watch     Watch theme files and recompile on changes
    """
    pass


@theme.command("compile")
@click.pass_context
def theme_compile(ctx):
    """Compile the VA.gov Claro theme (SCSS to CSS)."""
    result = run_command("composer va:theme:compile")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@theme.command("watch")
@click.pass_context
def theme_watch(ctx):
    """Watch VA.gov Claro theme source and recompile on changes."""
    result = run_command("composer va:theme:watch", capture=False, timeout=0)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
