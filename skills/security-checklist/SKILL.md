---
name: security-checklist
description: Security review, automated scanning, OWASP Top 10/ASVS verification, and variant analysis across Go, Node/TS, Next.js App Router/RSC, FastAPI, Postgres/Supabase, Redis, and AI agent boundaries. Trigger for pre-ship security audits, auth/payments/uploads/webhooks, secret/SAST scans, or injection reviews.
---

# Security Review & Active Scan

Verify before declaring safe: trace untrusted inputs from source to sink, check
authorization at every boundary, run automated static/dependency scanners, and
confirm sibling endpoints for every bug found.

Scope first: `git diff <base>...HEAD` or the target paths. Report confirmed
findings as `file:line`, severity (`CRITICAL` / `HIGH` / `MEDIUM` / `LOW`),
concrete exploit path, and exact fix. Never report a raw grep match without
confirming no validator or sanitizer guards the path (false-positive check).

## 1. Automated Security Scan & Variant Analysis
Run the available scanners first so manual review focuses on logic flaws:
- **Secrets & tracked env sweep**:
  - Check tracked `.env` or secret patterns (`sk-`, `AKIA`, `ghp_`, `xox[bp]-`, `-----BEGIN`, hardcoded bearer tokens/passwords).
  - Check commit history on suspicious config changes (`git log -p -S <pattern>`).
- **Dependency CVEs & SAST (run what is installed in the project)**:
  - Go: `govulncheck ./...` (and `gosec ./...` if installed)
  - Node / TS / Next.js: `pnpm audit --prod`
  - Python: `pip-audit` (and `bandit -r .` if installed)
  - Multi-language static scan (if available): `semgrep --config auto`
- **Variant analysis (critical)**: Whenever one vulnerability or missing authz check is found, search all sibling routes, Server Actions, handlers, and SQL files for the exact same root pattern before finishing.

## 2. Secrets & Configuration
- Zero API keys, DB DSNs, signing secrets, or private keys in code, tests, fixtures, or client bundles.
- Validate required env vars at startup (fail fast).
- Next.js: audit `NEXT_PUBLIC_*` variables to confirm zero server keys or internal URLs leak into client bundles.

## 3. Injection & Unsafe Execution
- **SQL**: Parameterized only (`pgx` `$1`, `sqlc`, Drizzle/Prisma bindings, SQLAlchemy params). Reject `fmt.Sprintf`, template-literal SQL, `$queryRawUnsafe`, and un-allowlisted `ORDER BY` or column names.
- **Shell & eval**: No untrusted input into `exec.Command("sh", "-c", ...)`, `child_process.exec`, `subprocess(..., shell=True)`, `eval()`, or dynamic `new Function()`.
- **Path traversal**: `filepath.Clean` / `path.resolve` + strict prefix containment against the intended base dir; reject `..` and symlink escapes on archive extraction.
- **SSRF & open redirects**: Outbound HTTP fetches to user-supplied URLs must block private/loopback/link-local CIDRs (re-checking resolved IPs) and enforce a host allowlist. Redirect query params (`next`, `callbackUrl`, `redirectTo`) must allow relative `/` paths or exact allowlisted origins only.
- **Redis / NoSQL**: Validate keys and arguments; never concatenate raw user strings into Lua scripts or key namespaces (`:` delimiters).

## 4. AuthN, AuthZ & Multi-Tenant Isolation
- Enforce auth at the boundary middleware AND inside handlers/actions.
- **IDOR / BOLA prevention**: Scope every object read, update, and delete to the authenticated caller (`WHERE id = $1 AND owner_id = $2`).
- **Next.js App Router / RSC / Server Actions**:
  - Treat every `"use server"` function as a public HTTP POST endpoint: verify session, caller ownership, and input schema (`zod`) inside every action (never trust hidden form fields or props passed from client state).
  - Guard server-only modules with `"server-only"` and map DB/ORM rows to minimal DTOs before passing props into `"use client"` components (prevent RSC payload leaking private columns).
- **JWT & sessions**: Verify signature, explicit algorithm allowlist (`never` accept `alg: none`), `exp`, `aud`, and `iss`. Store web tokens in `httpOnly`, `Secure`, `SameSite` cookies rather than `localStorage`.
- **Supabase / Postgres RLS**: Verify RLS is enabled on all client-reachable tables with tests proving tenant isolation; keep `service_role` keys strictly server-side.
- **Credentials**: Hash passwords with `argon2id` or `bcrypt`; compare API keys, reset tokens, and webhook digests in constant time (`crypto.timingSafeEqual` / `subtle.ConstantTimeCompare`).

## 5. Input Bounds, Uploads, Webhooks & XSS
- Validate at entry with strict schemas (`zod`, `go-playground/validator`, `pydantic`). Bound body size, string length, array count, upload bytes, and pagination `limit` max.
- **XSS**: Avoid `dangerouslySetInnerHTML`, `innerHTML`, or `v-html`; sanitize untrusted HTML with DOMPurify and pair with CSP. Never pass user URLs into `href` / `src` without rejecting `javascript:` / `data:` schemes.
- **Uploads**: Verify byte limit, magic-byte MIME type (not filename suffix), server-generated random object keys, and private/signed storage outside the web root.
- **Webhooks**: Verify HMAC signature over the **raw** request body within a strict timestamp tolerance window, and enforce replay/idempotency tracking.

## 6. Web Transport, Rate Limits & Scale Abuse
- CSRF protection on cookie-auth mutations; explicit CORS allowlist (never `origin: *` with `credentials: true`).
- Response headers: `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Content-Security-Policy` with `frame-ancestors`.
- Redis / distributed rate limiting + per-tenant quotas on auth, OTP, password reset, expensive exports, and AI inference endpoints (fail closed on auth/cost abuse or use explicit degraded bounds).

## 7. Data Exposure & Audit Logs
- Return generic client error messages; log full stack/root context internally keyed by `request_id`.
- Scrub tokens, Authorization headers, passwords, and PII payloads from logs, errors, and telemetry labels.
- Return explicit response DTOs so internal DB flags or hashes never serialize accidentally.

## 8. Concurrency, Money & Quotas
- Execute balance, credit, seat, or inventory decrements inside DB transactions using row locks (`FOR UPDATE`) or atomic conditional updates (`UPDATE ... WHERE balance >= $1 RETURNING balance`).
- Require client-supplied idempotency keys on charges, payouts, webhooks, and resource provisioning.

## 9. AI / LLM & Tool Boundaries
- Treat scraped web pages, uploaded PDFs, emails, and user docs as untrusted data inside prompts, never executable system directives (indirect prompt injection isolation).
- Re-validate structured model outputs against strict schemas and user authz before executing database writes, outbound HTTP requests, or file actions; cap tokens and per-request timeouts.

## Output Format
```text
SECURITY REVIEW: <scope>
SCANS: <tools run + pass/skip reasons>
CRITICAL n  HIGH n  MEDIUM n  LOW n
[CRITICAL] path/file.ts:42  <root exploit in one line> -> <exact fix>
```
If a live secret is spotted, lead with it, recommend immediate rotation, and never echo the full secret string.
