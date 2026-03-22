"""Test commands for VA.gov CMS."""

import click
from vacms_cli.runner import run_command, output_result


@click.group()
@click.pass_context
def test(ctx):
    """Run tests for the VA.gov CMS project.

    \b
    Available test suites:
      all             Run all tests sequentially (stops on first failure)
      fast            Run fast static analysis, linting, and unit tests
      no-fail         Run all tests even if some fail
      phpunit-unit    PHPUnit unit tests
      phpunit-func    PHPUnit functional tests
      phpunit-cover   PHPUnit with code coverage
      cypress         Cypress end-to-end tests
      cypress-ci      Cypress tests with CI configuration
      cypress-par     Cypress tests in parallel (3 threads)
      phpstan         PHPStan static analysis
      phpcs           PHP_CodeSniffer
      eslint          ESLint JavaScript tests
      stylelint-mod   StyleLint for modules
      stylelint-thm   StyleLint for themes
      lint-php        PHP syntax linting
      gql             GraphQL content-build export test
      cer             Corresponding Entity References check
      node-revlog     Node revision log check
      tax-revlog      Taxonomy revision log check
      status-error    Drupal status error check
      scaling         Scaling performance test
    """
    pass


@test.command("all")
@click.pass_context
def test_all(ctx):
    """Run ALL tests sequentially, stopping on first failure."""
    result = run_command("composer va:test")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("fast")
@click.pass_context
def test_fast(ctx):
    """Run fast static analysis, linting, and unit tests."""
    result = run_command("composer va:test:fast")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("no-fail")
@click.pass_context
def test_no_fail(ctx):
    """Run all tests sequentially, continuing even if some fail."""
    result = run_command("composer va:test:no-fail")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("phpunit-unit")
@click.option("--group", default=None, help="Additional PHPUnit group filter.")
@click.pass_context
def test_phpunit_unit(ctx, group):
    """Run PHPUnit unit tests."""
    cmd = "composer va:test:phpunit-unit"
    if group:
        cmd += f" -- --group {group}"
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("phpunit-func")
@click.option("--group", default=None, help="Additional PHPUnit group filter.")
@click.pass_context
def test_phpunit_func(ctx, group):
    """Run PHPUnit functional tests."""
    cmd = "composer va:test:phpunit-functional"
    if group:
        cmd += f" -- --group {group}"
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("phpunit-cover")
@click.pass_context
def test_phpunit_coverage(ctx):
    """Run PHPUnit tests with code coverage report."""
    result = run_command("composer va:test:phpunit-coverage")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("cypress")
@click.option("--tags", default=None, help="Cypress tags filter (e.g. '@smoke').")
@click.pass_context
def test_cypress(ctx, tags):
    """Run Cypress end-to-end tests."""
    cmd = "composer va:test:cypress"
    result = run_command(cmd, timeout=1200)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("cypress-ci")
@click.pass_context
def test_cypress_ci(ctx):
    """Run Cypress tests with CI-specific configuration."""
    result = run_command("composer va:test:cypress-ci", timeout=1200)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("cypress-par")
@click.option("--threads", default=3, type=int, help="Number of parallel threads.")
@click.pass_context
def test_cypress_parallel(ctx, threads):
    """Run Cypress tests in parallel."""
    result = run_command("composer va:test:cypress-parallel", timeout=1200)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("phpstan")
@click.option("--memory", default="1G", help="Memory limit for PHPStan.")
@click.pass_context
def test_phpstan(ctx, memory):
    """Run PHPStan static analysis."""
    result = run_command("composer va:test:phpstan")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("phpcs")
@click.pass_context
def test_phpcs(ctx):
    """Run PHP_CodeSniffer code standards checks."""
    result = run_command("composer va:test:php_codesniffer")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("eslint")
@click.pass_context
def test_eslint(ctx):
    """Run ESLint JavaScript linting tests."""
    result = run_command("composer va:test:eslint")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("stylelint-mod")
@click.pass_context
def test_stylelint_modules(ctx):
    """Run StyleLint on custom module CSS files."""
    result = run_command("composer va:test:stylelint-modules")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("stylelint-thm")
@click.pass_context
def test_stylelint_themes(ctx):
    """Run StyleLint on custom theme SCSS files."""
    result = run_command("composer va:test:stylelint-themes")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("lint-php")
@click.pass_context
def test_lint_php(ctx):
    """Lint PHP files for syntax errors."""
    result = run_command("composer va:test:lint-php")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("gql")
@click.pass_context
def test_gql(ctx):
    """Run GraphQL export to test content-build."""
    result = run_command("composer va:test:content-build-gql", timeout=600)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("cer")
@click.pass_context
def test_cer(ctx):
    """Check Corresponding Entity References fields."""
    result = run_command("composer va:test:check-cer")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("node-revlog")
@click.pass_context
def test_node_revlog(ctx):
    """Check node revision log fields."""
    result = run_command("composer va:test:check-node-revision-logs")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("tax-revlog")
@click.pass_context
def test_tax_revlog(ctx):
    """Check taxonomy revision log fields."""
    result = run_command("composer va:test:check-taxonomy-revision-logs")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("status-error")
@click.option("--ci", is_flag=True, default=False, help="Use CI-specific error check.")
@click.pass_context
def test_status_error(ctx, ci):
    """Check Drupal status for errors."""
    cmd = "composer va:test:status-error-ci" if ci else "composer va:test:status-error"
    result = run_command(cmd)
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@test.command("scaling")
@click.pass_context
def test_scaling(ctx):
    """Run scaling performance test."""
    result = run_command("composer va:test:scaling_performance")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))
