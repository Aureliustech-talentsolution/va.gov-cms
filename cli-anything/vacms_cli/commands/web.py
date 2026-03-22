"""Web/content-build commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def web(ctx):
    """Content-build and Next.js operations.

    \b
    Available commands:
      install       Install content-build dependencies
      build         Perform a content build
      prepare-env   Prepare the .env file for web builds
      next-install  Install Next.js build dependencies
      next-build    Build the Next.js preview site
      next-start    Start the Next.js development server
    """
    pass


@web.command("install")
@click.pass_context
def web_install(ctx):
    """Install content-build project dependencies."""
    result = run_command("composer va:web:install", timeout=600)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@web.command("build")
@click.pass_context
def web_build(ctx):
    """Perform a content build."""
    result = run_command("composer va:web:build", timeout=1800)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@web.command("prepare-env")
@click.pass_context
def web_prepare_env(ctx):
    """Prepare the .env file for web builds."""
    result = run_command("composer va:web:prepare-dotenv")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@web.command("next-install")
@click.pass_context
def web_next_install(ctx):
    """Install Next.js build dependencies."""
    result = run_command("composer va:next:install", timeout=600)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@web.command("next-build")
@click.pass_context
def web_next_build(ctx):
    """Build the Next.js preview site."""
    result = run_command("composer va:next:build", timeout=1200)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@web.command("next-start")
@click.pass_context
def web_next_start(ctx):
    """Start the Next.js development server."""
    result = run_command("composer va:next:start", capture=False, timeout=0)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
