# VA.gov CMS — Agent Skill Definition

> This file tells AI agents (Claude, Copilot, etc.) what they can and cannot do
> with the `vacms` CLI. It defines capabilities, guardrails, and context.

---

## Identity

- **Project**: VA.gov Content Management System
- **Stack**: Drupal 10, PHP 8.1, MariaDB, GraphQL, DDEV
- **CLI**: `vacms` (located at `cli/vacms`)
- **Purpose**: Manage content, builds, tests, and deployments for va.gov

---

## What You Can Do

### Safe Operations (no confirmation needed)

These are read-only or local-only — run freely:

```
vacms status              # Check system status
vacms deploy mode         # Check deploy mode (read-only)
vacms content release state  # Check release state (read-only)
vacms drush st            # Drupal status
vacms test fast           # Run fast tests (lint + unit)
vacms test unit           # Run unit tests
vacms lint php            # PHP syntax check
vacms lint phpcs          # Coding standards
vacms lint phpstan        # Static analysis
vacms lint js             # JavaScript linting
vacms lint css            # CSS/SCSS linting
vacms cc                  # Clear cache
vacms build theme         # Compile theme
vacms build js            # Build JavaScript
vacms precommit           # Pre-commit checks
vacms help                # Show help
```

### Operations Requiring Confirmation

Ask the user before running these — they modify state or take significant time:

```
vacms setup               # Full environment bootstrap (slow)
vacms setup db            # Downloads production database
vacms db sync             # Downloads production database
vacms test                # Full test suite (slow, ~10-30 min)
vacms test e2e            # Cypress tests (slow, needs browser)
vacms test functional     # Functional tests (slow, needs DB)
vacms content release     # Triggers a content release to va.gov
vacms deploy mode:on      # Enables deploy mode
vacms deploy mode:off     # Disables deploy mode
vacms nuke                # Deletes all Composer packages
vacms lint fix            # Auto-modifies PHP files
vacms gh dispatch         # Triggers GitHub events
vacms gh workflow         # Triggers GitHub workflows
vacms bench siege         # Load testing (resource intensive)
```

---

## What You Must NOT Do

1. **Never deploy to production** — there is no `vacms deploy prod` on purpose
2. **Never run `vacms nuke` without explicit user request** — it deletes everything
3. **Never trigger `vacms content release`** without confirmation — it publishes to va.gov
4. **Never run `vacms gh dispatch` or `vacms gh workflow`** without confirmation — triggers CI
5. **Never modify database directly** — use Drush commands or migrations
6. **Never commit Drupal config changes** without running `vacms drush cex` first
7. **Never run load tests (`vacms bench siege`)** against production

---

## Common Workflows

### Developer starts working on a ticket

```bash
vacms cc                    # Clear cache
vacms drush cim             # Import latest config
vacms drush updb            # Run any pending DB updates
vacms cc                    # Clear cache again after updates
```

### Before creating a PR

```bash
vacms test fast             # Quick lint + unit check
vacms precommit             # Run pre-commit hooks
vacms drush cex             # Export config if changed
```

### Full quality check

```bash
vacms test                  # All tests (stop on first failure)
# or
vacms test all              # All tests (continue on failure)
```

### Debug a broken environment

```bash
vacms status                # Check Drupal status
vacms drush st              # Drupal status details
vacms cc                    # Clear cache
vacms drush updb            # Run pending updates
vacms test status           # Check for Drupal errors
```

### Content release investigation

```bash
vacms content release state  # What state is the pipeline in?
vacms deploy mode            # Is deploy mode on?
vacms gh runs                # Check recent workflow runs
```

---

## Output Modes

When working programmatically, use `--json` for structured output:

```bash
vacms test unit --json      # Returns {"command": "...", "exit_code": 0, ...}
vacms status --json         # Machine-readable status
```

Use `--dry-run` to preview what a command will do:

```bash
vacms setup --dry-run       # Shows commands without executing
vacms db sync --dry-run     # Shows what would happen
```

---

## Architecture Context

```
vacms CLI (this tool)
  └── wraps
      ├── composer scripts     (va:test:*, va:theme:*, va:web:*)
      ├── npm scripts          (build, watch, eslint, stylelint, cypress)
      ├── shell scripts        (scripts/*.sh)
      ├── DDEV commands        (ddev drush, ddev composer)
      └── custom Drush cmds    (va-gov:*, va-gov-content-release:*)
```

The CLI is a **thin wrapper** — it doesn't add logic, it organizes access.
Every `vacms` command maps 1:1 to an underlying raw command documented
in `cli/CLI-COMMAND-MAP.md`.

---

## File Locations

| What | Where |
|------|-------|
| CLI script | `cli/vacms` |
| Command map | `cli/CLI-COMMAND-MAP.md` |
| This file | `cli/SKILL.md` |
| Composer scripts | `composer.json` (scripts section) |
| Shell scripts | `scripts/` |
| Test scripts | `tests/scripts/` |
| Custom modules | `docroot/modules/custom/` |
| Drush commands | `docroot/modules/custom/*/src/Commands/` |
| DDEV config | `.ddev/config.yaml` |
| CI workflows | `.github/workflows/` |
