"""Lint and code quality commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def lint(ctx):
    """Code linting and formatting tools.

    \b
    Available commands:
      php       Lint PHP syntax
      phpcs     PHP_CodeSniffer standards check
      phpcbf    PHP Code Beautifier and Fixer (auto-fix)
      phpstan   PHPStan static analysis
      eslint    ESLint JavaScript linting
      eslint-all  ESLint on all custom JS files
      stylelint-mod  StyleLint for custom modules
      stylelint-thm  StyleLint for custom themes
    """
    pass


@lint.command("php")
@click.pass_context
def lint_php(ctx):
    """Lint PHP files for syntax errors."""
    result = run_command("composer va:test:lint-php")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("phpcs")
@click.pass_context
def lint_phpcs(ctx):
    """Run PHP_CodeSniffer standards checks."""
    result = run_command("composer va:test:php_codesniffer")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("phpcbf")
@click.argument("args", nargs=-1)
@click.pass_context
def lint_phpcbf(ctx, args):
    """Run PHP Code Beautifier and Fixer (auto-fix issues).

    Pass additional arguments after --, e.g.: vacms lint phpcbf -- --standard=Drupal
    """
    cmd = "composer va:phpcbf"
    if args:
        cmd += " -- " + " ".join(args)
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("phpstan")
@click.pass_context
def lint_phpstan(ctx):
    """Run PHPStan static analysis."""
    result = run_command("composer va:test:phpstan")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("eslint")
@click.argument("files", nargs=-1)
@click.pass_context
def lint_eslint(ctx, files):
    """Run ESLint on JavaScript files.

    Without arguments, runs on default targets. Pass specific files to lint only those.
    """
    if files:
        cmd = "npm run eslint -- " + " ".join(files)
    else:
        cmd = "composer va:test:eslint"
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("eslint-all")
@click.pass_context
def lint_eslint_all(ctx):
    """Run ESLint on ALL custom module and theme JS files."""
    result = run_command("npm run eslint-all")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("stylelint-mod")
@click.pass_context
def lint_stylelint_modules(ctx):
    """Run StyleLint on custom module CSS files."""
    result = run_command("composer va:test:stylelint-modules")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@lint.command("stylelint-thm")
@click.pass_context
def lint_stylelint_themes(ctx):
    """Run StyleLint on custom theme SCSS files."""
    result = run_command("composer va:test:stylelint-themes")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
