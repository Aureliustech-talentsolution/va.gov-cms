# VA.gov CMS CLI Command Map

> Maps every `vacms` CLI command to the underlying raw command it wraps.
> This is the single source of truth for what the CLI does.

---

## Quick Reference

| CLI Command | What It Does |
|-------------|-------------|
| `vacms setup` | Full local environment setup |
| `vacms test` | Run all tests |
| `vacms test fast` | Run fast static analysis + unit tests |
| `vacms lint` | Run all linters |
| `vacms build` | Build theme + frontend assets |
| `vacms db sync` | Pull and import production database |
| `vacms deploy status` | Check deploy mode status |
| `vacms content release` | Trigger a content release |
| `vacms drush [cmd]` | Pass-through to Drush |

---

## 1. Setup & Environment

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms setup` | `ddev start && ddev composer install && composer va:theme:compile` | Full local environment bootstrap |
| `vacms setup db` | `./scripts/sync-db.sh` | Download + import sanitized prod DB |
| `vacms setup files` | `./scripts/sync-files.sh` | Sync files from production |
| `vacms setup nvm` | `./scripts/install-nvm.sh` | Install Node Version Manager |
| `vacms setup proxy` | `composer va:proxy:socks` | Set up SOCKS proxy |
| `vacms setup proxy:test` | `composer va:proxy:socks:test` | Test SOCKS proxy connectivity |
| `vacms nuke` | `composer nuke` | Remove all Composer packages/caches |
| `vacms update` | `ddev post-update` | composer install + updatedb + cache rebuild |

---

## 2. Testing

### Run Everything

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms test` | `composer va:test` | All tests, stop on first failure |
| `vacms test all` | `composer va:test:no-fail` | All tests, continue on failure |
| `vacms test fast` | `composer va:test:fast` | Static analysis + linting + unit only |

### Unit & Functional

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms test unit` | `composer va:test:phpunit-unit` | PHPUnit unit tests |
| `vacms test functional` | `composer va:test:phpunit-functional` | PHPUnit functional tests |
| `vacms test coverage` | `composer va:test:phpunit-coverage` | PHPUnit with coverage report |

### End-to-End

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms test e2e` | `composer va:test:cypress` | Run Cypress behavioral tests |
| `vacms test e2e:ci` | `composer va:test:cypress-ci` | Cypress with CI wrapper |
| `vacms test e2e:open` | `composer va:test:cypress-interactive` | Cypress interactive browser mode |
| `vacms test e2e:parallel` | `composer va:test:cypress-parallel` | Cypress parallel (3 threads) |

### Validation

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms test status` | `composer va:test:status-error` | Check Drupal status for errors |
| `vacms test gql` | `composer va:test:content-build-gql` | Test GraphQL export |
| `vacms test cer` | `composer va:test:check-cer` | Check entity reference fields |
| `vacms test revlogs` | `composer va:test:check-node-revision-logs && composer va:test:check-taxonomy-revision-logs` | Check revision log fields |
| `vacms test perf` | `composer va:test:scaling_performance` | Scaling/performance tests |

---

## 3. Linting & Code Quality

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms lint` | Runs all linters below | All linting checks |
| `vacms lint php` | `composer va:test:lint-php` | PHP syntax check (`php -l`) |
| `vacms lint phpcs` | `composer va:test:php_codesniffer` | Drupal coding standards |
| `vacms lint phpstan` | `composer va:test:phpstan` | PHPStan static analysis |
| `vacms lint js` | `composer va:test:eslint` | ESLint on JavaScript |
| `vacms lint css` | `composer va:test:stylelint-modules` | StyleLint on module CSS |
| `vacms lint css:themes` | `composer va:test:stylelint-themes` | StyleLint on theme SCSS |
| `vacms lint fix` | `composer va:phpcbf` | Auto-fix PHP code style |

---

## 4. Build & Compile

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms build` | `composer va:theme:compile && npm run build` | Compile theme + JS assets |
| `vacms build theme` | `composer va:theme:compile` | Compile VA.gov Claro theme |
| `vacms build js` | `npm run build:js` | Transpile ES6 → ES5 |
| `vacms build js:dev` | `npm run build:js-dev` | JS build in dev mode |
| `vacms build web` | `composer va:web:build` | Content-build static site |
| `vacms build next` | `composer va:next:build` | Build Next.js server |
| `vacms watch` | `composer va:theme:watch` | Watch + compile theme on change |
| `vacms watch js` | `npm run watch:js` | Watch + rebuild JS on change |

---

## 5. Database & Content

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms db sync` | `./scripts/sync-db.sh` | Download + import sanitized prod DB |
| `vacms db sync:eks` | `./scripts/sync-db-eks.sh` | Sync DB from EKS |
| `vacms db export` | `ddev drush sql-dump --result-file` | Export database to file |
| `vacms db import [file]` | `ddev drush sql-cli < [file]` | Import database from file |
| `vacms migrate sync` | `composer va:migrate:sync` | Sync migration config YMLs |

---

## 6. Content Release & Deploy

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms content release` | `ddev drush va-gov-content-release:request:submit` | Request a frontend build |
| `vacms content release:state` | `ddev drush va-gov:content-release:get-state` | Get current release state |
| `vacms content release:reset` | `ddev drush va-gov:content-release:reset-state` | Reset release state |
| `vacms content release:advance` | `ddev drush va-gov:content-release:advance-state` | Advance state machine |
| `vacms deploy mode` | `ddev drush va-gov:get-deploy-mode` | Check deploy mode |
| `vacms deploy mode:on` | `ddev drush va-gov:enable-deploy-mode` | Enable deploy mode |
| `vacms deploy mode:off` | `ddev drush va-gov:disable-deploy-mode` | Disable deploy mode |

---

## 7. Drush Pass-through

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms drush [cmd]` | `ddev drush [cmd]` | Any Drush command |
| `vacms drush cr` | `ddev drush cache:rebuild` | Clear/rebuild all caches |
| `vacms drush cex` | `ddev drush config:export` | Export config to YAML |
| `vacms drush cim` | `ddev drush config:import` | Import config from YAML |
| `vacms drush uli` | `ddev drush user:login` | Generate one-time login URL |
| `vacms drush updb` | `ddev drush updatedb` | Run database updates |
| `vacms drush st` | `ddev drush status` | Drupal status overview |

---

## 8. Utilities & Debug

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms status` | `ddev drush status && ddev drush va-gov:get-deploy-mode` | Full system status |
| `vacms cc` | `ddev drush cache:rebuild` | Cache clear (shortcut) |
| `vacms perms fix` | `./scripts/autofix_drupal_perms.sh` | Fix Drupal file permissions |
| `vacms precommit` | `./scripts/precommit.sh` | Run pre-commit checks |
| `vacms metrics` | `ddev drush va-gov:metrics:send` | Send metrics to DataDog |
| `vacms openapi` | `./scripts/generate-open-spec.sh` | Generate OpenAPI spec |

---

## 9. GitHub & CI

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms gh dispatch [event]` | `ddev drush va-gov-github:api-client:repository-dispatch [event]` | Trigger GitHub dispatch |
| `vacms gh workflow [name]` | `ddev drush va-gov-github:api-client:workflow-dispatch [name]` | Trigger GitHub workflow |
| `vacms gh runs` | `ddev drush va-gov-github:api-client:workflow-runs` | List workflow runs |
| `vacms gh prs` | `ddev drush va-gov-github:api-client:search-pull-requests` | Search pull requests |
| `vacms gh issues` | `ddev drush va-gov-github:api-client:search-issues` | Search issues |

---

## 10. Benchmarks & Performance

| CLI Command | Raw Command | Description |
|-------------|-------------|-------------|
| `vacms bench siege` | `./scripts/benchmarks/siege.sh` | Run Siege load test |
| `vacms bench crawl` | `./scripts/benchmarks/wget_spider.sh` | Crawl site with wget |
| `vacms bench access-log` | `./scripts/benchmarks/dump_access_log_request_paths.sh` | Dump access log paths |
| `vacms bench build:parallel` | `./scripts/benchmarks/frontend_build/parallel_frontend_build.sh` | Parallel build benchmark |
| `vacms bench build:seq` | `./scripts/benchmarks/frontend_build/sequential_frontend_build.sh` | Sequential build benchmark |

---

## Aliases (Shortcuts)

| Alias | Expands To |
|-------|-----------|
| `vacms dr` | `vacms drush` |
| `vacms cc` | `vacms drush cr` |
| `vacms ck` | `vacms lint phpcs` |
| `vacms fe` | `vacms build theme` |
| `vacms tf` | `vacms test fast` |
| `vacms tu` | `vacms test unit` |
| `vacms te` | `vacms test e2e` |

---

## Output Modes

All commands support these flags:

| Flag | Effect |
|------|--------|
| `--json` | Machine-readable JSON output (for agents) |
| `--verbose` | Extended human-readable output |
| `--quiet` | Suppress non-error output |
| `--dry-run` | Show what would run without executing |
