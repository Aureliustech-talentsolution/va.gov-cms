"""Development environment commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def env(ctx):
    """Development environment management.

    \b
    Available commands:
      nuke          Remove all Composer packages and caches
      fix-perms     Fix Drupal file permissions
      socks         Set up a SOCKS proxy
      socks-test    Test the SOCKS proxy connection
      set-path      Display PATH export command for bin/ access
      install-nvm   Install Node Version Manager
    """
    pass


@env.command("nuke")
@click.confirmation_option(prompt="This will remove ALL Composer packages and caches. Continue?")
@click.pass_context
def env_nuke(ctx):
    """Remove all Composer package and cache directories (destructive)."""
    result = run_command("composer va:nuke")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@env.command("fix-perms")
@click.pass_context
def env_fix_perms(ctx):
    """Fix Drupal file permissions."""
    result = run_command("./scripts/autofix_drupal_perms.sh")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@env.command("socks")
@click.pass_context
def env_socks(ctx):
    """Set up a SOCKS proxy connection."""
    result = run_command("composer va:proxy:socks", capture=False, timeout=0)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@env.command("socks-test")
@click.pass_context
def env_socks_test(ctx):
    """Test the SOCKS proxy connection."""
    result = run_command("composer va:proxy:socks:test")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@env.command("set-path")
@click.pass_context
def env_set_path(ctx):
    """Display the PATH export command for direct bin/ access."""
    result = run_command("composer va:set-path")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@env.command("install-nvm")
@click.pass_context
def env_install_nvm(ctx):
    """Install Node Version Manager (NVM) and Node 16."""
    result = run_command("./scripts/install-nvm.sh")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
