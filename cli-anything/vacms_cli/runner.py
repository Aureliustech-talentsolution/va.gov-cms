"""Subprocess runner with structured JSON output for agent consumption."""

import json
import subprocess
import sys
import time
from pathlib import Path


def get_project_root():
    """Detect the VA.gov CMS project root directory."""
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "composer.json").exists() and (parent / "docroot").exists():
            return str(parent)
    return str(Path.cwd())


PROJECT_ROOT = get_project_root()


def run_command(cmd, cwd=None, timeout=600, capture=True, env=None):
    """Run a shell command and return structured output.

    Args:
        cmd: Command string or list to execute.
        cwd: Working directory (defaults to project root).
        timeout: Timeout in seconds.
        capture: If True, capture output; if False, stream to terminal.
        env: Optional environment variables dict.

    Returns:
        dict with keys: success, exit_code, stdout, stderr, duration_ms, command
    """
    cwd = cwd or PROJECT_ROOT
    start = time.time()

    try:
        if capture:
            result = subprocess.run(
                cmd,
                shell=isinstance(cmd, str),
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout,
                env=env,
            )
            duration_ms = int((time.time() - start) * 1000)
            return {
                "success": result.returncode == 0,
                "exit_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "duration_ms": duration_ms,
                "command": cmd if isinstance(cmd, str) else " ".join(cmd),
            }
        else:
            result = subprocess.run(
                cmd,
                shell=isinstance(cmd, str),
                cwd=cwd,
                timeout=timeout,
                env=env,
            )
            duration_ms = int((time.time() - start) * 1000)
            return {
                "success": result.returncode == 0,
                "exit_code": result.returncode,
                "stdout": "",
                "stderr": "",
                "duration_ms": duration_ms,
                "command": cmd if isinstance(cmd, str) else " ".join(cmd),
            }
    except subprocess.TimeoutExpired:
        duration_ms = int((time.time() - start) * 1000)
        return {
            "success": False,
            "exit_code": -1,
            "stdout": "",
            "stderr": f"Command timed out after {timeout}s",
            "duration_ms": duration_ms,
            "command": cmd if isinstance(cmd, str) else " ".join(cmd),
        }
    except Exception as e:
        duration_ms = int((time.time() - start) * 1000)
        return {
            "success": False,
            "exit_code": -1,
            "stdout": "",
            "stderr": str(e),
            "duration_ms": duration_ms,
            "command": cmd if isinstance(cmd, str) else " ".join(cmd),
        }


def output_result(result, json_mode=False):
    """Output command result in JSON or human-readable format."""
    if json_mode:
        print(json.dumps(result, indent=2))
    else:
        if result["stdout"]:
            sys.stdout.write(result["stdout"])
        if result["stderr"]:
            sys.stderr.write(result["stderr"])
        if not result["success"]:
            print(f"\n[FAILED] Exit code: {result['exit_code']} ({result['duration_ms']}ms)")
        else:
            print(f"\n[OK] ({result['duration_ms']}ms)")

    return 0 if result["success"] else 1
