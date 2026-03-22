"""Build commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def build(ctx):
    """Build operations for the VA.gov CMS project.

    \b
    Available commands:
      js        Transpile ES6 JavaScript with Babel
      js-dev    Transpile JavaScript in development mode
      watch     Watch and rebuild JavaScript on changes
      frontend  Build the frontend (content-build)
      next      Build the Next.js frontend
    """
    pass


@build.command("js")
@click.pass_context
def build_js(ctx):
    """Transpile ES6 JavaScript with Babel (production)."""
    result = run_command("npm run build:js")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@build.command("js-dev")
@click.pass_context
def build_js_dev(ctx):
    """Transpile JavaScript in development mode."""
    result = run_command("npm run build:js-dev")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@build.command("watch")
@click.pass_context
def build_watch(ctx):
    """Watch and rebuild JavaScript on file changes."""
    result = run_command("npm run watch:js", capture=False, timeout=0)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@build.command("frontend")
@click.pass_context
def build_frontend(ctx):
    """Build the content-build frontend."""
    result = run_command("composer va:web:build", timeout=1800)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@build.command("next")
@click.pass_context
def build_next(ctx):
    """Build the Next.js frontend."""
    result = run_command("composer va:next:build", timeout=1200)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
