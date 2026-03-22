# VA.gov CMS CLI (vacms)

> Agent-controllable command-line interface for the VA.gov Content Management System.
> Generated following CLI-Anything methodology for agent-native software.

## Installation

```bash
cd cli-anything
pip install -e .
```

After installation, the `vacms` command is available system-wide.

## Quick Reference

| Command | Description |
|---------|-------------|
| `vacms --json <command>` | Output results as JSON for agent consumption |
| `vacms test all` | Run all tests (stops on first failure) |
| `vacms test fast` | Run fast static analysis + unit tests |
| `vacms lint phpcs` | PHP_CodeSniffer standards check |
| `vacms build js` | Transpile ES6 JavaScript |
| `vacms drush status` | Drupal status report |
| `vacms db sync` | Sync production database |
| `vacms status info` | Show project versions |

## Command Groups

### `vacms test` — Testing

Run the VA.gov CMS test suites.

| Subcommand | Description | Timeout |
|------------|-------------|---------|
| `test all` | Run ALL tests sequentially, stop on first failure | 600s |
| `test fast` | Fast static analysis, linting, and unit tests | 600s |
| `test no-fail` | Run all tests, continue even on failures | 600s |
| `test phpunit-unit [--group GROUP]` | PHPUnit unit tests | 600s |
| `test phpunit-func [--group GROUP]` | PHPUnit functional tests | 600s |
| `test phpunit-cover` | PHPUnit with code coverage | 600s |
| `test cypress` | Cypress E2E tests | 1200s |
| `test cypress-ci` | Cypress tests (CI mode) | 1200s |
| `test cypress-par [--threads N]` | Cypress tests in parallel | 1200s |
| `test phpstan` | PHPStan static analysis | 600s |
| `test phpcs` | PHP_CodeSniffer | 600s |
| `test eslint` | ESLint JavaScript | 600s |
| `test stylelint-mod` | StyleLint on modules | 600s |
| `test stylelint-thm` | StyleLint on themes | 600s |
| `test lint-php` | PHP syntax lint | 600s |
| `test gql` | GraphQL content-build export test | 600s |
| `test cer` | Corresponding Entity References check | 600s |
| `test node-revlog` | Node revision log check | 600s |
| `test tax-revlog` | Taxonomy revision log check | 600s |
| `test status-error [--ci]` | Drupal status error check | 600s |
| `test scaling` | Scaling performance test | 600s |

### `vacms build` — Build Operations

| Subcommand | Description | Timeout |
|------------|-------------|---------|
| `build js` | Transpile ES6 JavaScript (production) | 600s |
| `build js-dev` | Transpile JavaScript (development) | 600s |
| `build watch` | Watch and rebuild JavaScript on changes | unbounded |
| `build frontend` | Content-build frontend | 1800s |
| `build next` | Next.js frontend | 1200s |

### `vacms lint` — Code Quality

| Subcommand | Description |
|------------|-------------|
| `lint php` | Lint PHP syntax |
| `lint phpcs` | PHP_CodeSniffer |
| `lint phpcbf [-- ARGS]` | PHP Code Beautifier (auto-fix) |
| `lint phpstan` | PHPStan static analysis |
| `lint eslint [FILES]` | ESLint JavaScript |
| `lint eslint-all` | ESLint all custom JS files |
| `lint stylelint-mod` | StyleLint modules |
| `lint stylelint-thm` | StyleLint themes |

### `vacms db` — Database Operations

| Subcommand | Description |
|------------|-------------|
| `db sync` | Download and import sanitized production database |
| `db sync-eks` | Database sync for EKS environments |
| `db migrate` | Copy migration configs and run config import |

### `vacms drush` — Drupal CLI

Pass arguments directly to Drush:

```bash
vacms drush cr                 # Clear caches
vacms drush status             # Drupal status
vacms drush cex                # Export config
vacms drush cim                # Import config
vacms drush updb               # Database updates
vacms drush uli                # One-time login link
```

### `vacms theme` — Theme Development

| Subcommand | Description |
|------------|-------------|
| `theme compile` | Compile VA.gov Claro theme (SCSS → CSS) |
| `theme watch` | Watch and recompile on changes |

### `vacms web` — Content Build & Next.js

| Subcommand | Description |
|------------|-------------|
| `web install` | Install content-build dependencies |
| `web build` | Perform content build |
| `web prepare-env` | Prepare .env file |
| `web next-install` | Install Next.js dependencies |
| `web next-build` | Build Next.js preview site |
| `web next-start` | Start Next.js dev server |

### `vacms env` — Environment Management

| Subcommand | Description |
|------------|-------------|
| `env nuke` | Remove ALL Composer packages/caches (destructive!) |
| `env fix-perms` | Fix Drupal file permissions |
| `env socks` | Set up SOCKS proxy |
| `env socks-test` | Test SOCKS proxy connection |
| `env set-path` | Display PATH export command |
| `env install-nvm` | Install NVM and Node 16 |

### `vacms status` — Health Checks

| Subcommand | Description |
|------------|-------------|
| `status info` | Show PHP, Node, Composer, Drupal versions |
| `status drupal` | Drupal status report via Drush |
| `status composer` | Validate composer.json/lock |
| `status git` | Git branch and working tree status |

## JSON Output Mode

Add `--json` flag before any command group for structured agent output:

```bash
vacms --json test phpunit-unit
```

Returns:
```json
{
  "success": true,
  "exit_code": 0,
  "stdout": "...",
  "stderr": "",
  "duration_ms": 12345,
  "command": "composer va:test:phpunit-unit"
}
```

## Agent Workflow Examples

### CI/CD Agent: Run full test suite
```bash
vacms --json test fast
```

### Code Review Agent: Lint changed files
```bash
vacms --json lint phpcs
vacms --json lint eslint
vacms --json lint phpstan
```

### Build Agent: Full build pipeline
```bash
vacms --json build js
vacms --json theme compile
vacms --json build frontend
```

### DevOps Agent: Environment health check
```bash
vacms --json status info
vacms --json status drupal
vacms --json status composer
```

## Architecture

- **Framework**: Python Click
- **Output**: JSON (--json) or human-readable (default)
- **Execution**: Wraps existing composer, npm, and shell scripts
- **Environment**: Auto-detects DDEV, Tugboat, BRD, GitHub Actions
- **Project Root**: Auto-discovered from composer.json + docroot
