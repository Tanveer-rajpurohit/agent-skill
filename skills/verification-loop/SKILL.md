---
name: verification-loop
description: Use when finishing a feature, before a commit or PR, after a refactor, or when asked to "verify", "check everything", or "is it ready". Runs build, type check, lint, tests, a secret and debug-statement sweep, and a diff review for Go, TypeScript/Next.js, and Python projects, then prints a pass/fail report.
---

# Verification loop

Ideas adapted from everything-claude-code (affaan-m, re-host WorldFlowAI/everything-claude-code). That repo has no licence file, so no text was copied; this is an original write-up.

Detect the stack from the repo root (go.mod, package.json + pnpm-lock.yaml, pyproject.toml). Prefer the project's own scripts (package.json, Makefile, turbo.json, justfile) over the generic commands below. Run phases in order; stop and fix on a build failure.

## 1. Build
- Go: `go build ./...`
- TS: `pnpm build` (Turborepo: `pnpm turbo build --filter=<pkg>` for the touched package)
- Python: `uv sync` or import smoke test `python -c "import <pkg>"`

## 2. Types
- Go: `go vet ./...`
- TS: `pnpm tsc --noEmit` (or `pnpm typecheck` if defined)
- Python: `pyright` or `mypy` if configured

## 3. Lint
- Go: `golangci-lint run` if installed, else `gofmt -l .` must print nothing
- TS: `pnpm lint`
- Python: `ruff check . && ruff format --check .`

## 4. Tests
- Go: `go test -race ./...`
- TS: `pnpm test` (Vitest: `pnpm vitest run`)
- Python: `pytest -q`
Report passed/failed counts; coverage only if the project tracks it.

## 5. Security and debris sweep (changed files + supply chain)
Scan changed files (using `rg` or PowerShell `Select-String`) for debug leftovers, leaked secrets, and dangerous sinks:
```bash
git diff --name-only HEAD | xargs -r rg -n "console\.log|debugger|fmt\.Println|print\(|TODO|FIXME"
git diff HEAD | rg -n "(sk-|AKIA|ghp_|xox[bp]-|-----BEGIN|password\s*=|api[_-]?key\s*=|NEXT_PUBLIC_.*(SECRET|KEY|TOKEN))"
git diff --name-only HEAD | xargs -r rg -n "(dangerouslySetInnerHTML|\$queryRawUnsafe|exec\.Command\(\"sh\"|shell\s*=\s*True|child_process\.exec\()"
```
Run dependency/SAST audits when configured in the project: `govulncheck ./...` (and `gosec ./...`), `pnpm audit --prod`, `pip-audit`. For full auth/OWASP/RSC reviews, run `security-checklist`.

## 6. Diff review
`git diff --stat` then read each hunk: unintended changes, missing error handling, unhandled edge cases, dead code.

## Report
```
VERIFICATION: READY | NOT READY
Build  PASS/FAIL     Types  PASS/FAIL (n)
Lint   PASS/FAIL (n) Tests  x/y passed
Sweep  n findings    Diff   n files
Fix first: 1. ... 2. ...
```
Say plainly which phases could not run and why. Modes: "quick" = phases 1-2; "full" (default) = all.
