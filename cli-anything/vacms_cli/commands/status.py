"""Status and health check commands for VA.gov CMS."""

import json
import click
from vacms_cli.runner import run_command, output_result, PROJECT_ROOT
from pathlib import Path


@click.group()
@click.pass_context
def status(ctx):
    """Project status and health checks.

    \b
    Available commands:
      info          Show project info (Drupal version, PHP, Node)
      drupal        Check Drupal status report
      composer      Validate composer.json and lock file
      git           Show git branch and status
    """
    pass


@status.command("info")
@click.pass_context
def status_info(ctx):
    """Show project information (versions, environment)."""
    json_mode = ctx.obj.get("json_mode")
    info = {}

    # PHP version
    php = run_command("php --version")
    if php["success"]:
        info["php_version"] = php["stdout"].split("\n")[0] if php["stdout"] else "unknown"

    # Node version
    node = run_command("node --version")
    if node["success"]:
        info["node_version"] = node["stdout"].strip()

    # Composer version
    comp = run_command("composer --version")
    if comp["success"]:
        info["composer_version"] = comp["stdout"].strip()

    # Project root
    info["project_root"] = PROJECT_ROOT

    # Drupal version from composer.lock
    lock_path = Path(PROJECT_ROOT) / "composer.lock"
    if lock_path.exists():
        try:
            with open(lock_path) as f:
                lock = json.load(f)
            for pkg in lock.get("packages", []):
                if pkg["name"] == "drupal/core":
                    info["drupal_version"] = pkg["version"]
                    break
        except (json.JSONDecodeError, KeyError):
            pass

    if json_mode:
        print(json.dumps(info, indent=2))
    else:
        for key, val in info.items():
            print(f"  {key}: {val}")


@status.command("drupal")
@click.pass_context
def status_drupal(ctx):
    """Check Drupal status report via Drush."""
    result = run_command("composer va:drush -- status")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@status.command("composer")
@click.pass_context
def status_composer(ctx):
    """Validate composer.json and lock file consistency."""
    result = run_command("composer validate")
    raise SystemExit(output_result(result, ctx.obj.get("json_mode")))


@status.command("git")
@click.pass_context
def status_git(ctx):
    """Show git branch and working tree status."""
    json_mode = ctx.obj.get("json_mode")
    if json_mode:
        branch = run_command("git rev-parse --abbrev-ref HEAD")
        status_res = run_command("git status --porcelain")
        log = run_command("git log --oneline -5")
        info = {
            "branch": branch["stdout"].strip() if branch["success"] else "unknown",
            "modified_files": len([l for l in status_res["stdout"].splitlines() if l.strip()]),
            "recent_commits": log["stdout"].strip().splitlines() if log["success"] else [],
        }
        print(json.dumps(info, indent=2))
    else:
        result = run_command("git status && echo '---' && git log --oneline -5")
        output_result(result, False)
