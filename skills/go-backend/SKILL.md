---
name: go-backend
description: >
  Write idiomatic, production Go backend services matching Tanveer's exact stack:
  chi, pgx/v5 + pgxpool, sqlc, golang-migrate, JWT auth (golang-jwt/jwt/v5,
  bcrypt), rate limiting (golang.org/x/time/rate), S3 uploads (aws-sdk-go-v2),
  Redis (go-redis/v9), asynq workers, gorilla/websocket, gRPC, cobra CLIs,
  errgroup concurrency, graceful shutdown, and slog structured logging. Trigger
  on Go handlers, chi routes, sqlc queries, JWT middleware, asynq, or Go reviews.
---

# Go Backend Skill (Tanveer's Stack)

Stack: **chi + pgx/v5 + sqlc + golang-migrate + golang-jwt + bcrypt + x/time/rate + aws-sdk-go-v2 + go-redis/v9 + asynq + gorilla/websocket + grpc-go + cobra + air + slog**.

## 1. Project structure

```text
<project-name>/
├── cmd/server/main.go          # wiring, timeouts, graceful shutdown only
├── db/
│   ├── migrations/             # *.up.sql / *.down.sql (golang-migrate)
│   └── query/                  # *.sql with sqlc annotations
├── internal/
│   ├── auth/                   # jwt.go, middleware.go (RequireAuth, RequireAdmin)
│   ├── config/                 # db.go (ConnectDB *pgxpool.Pool), redis.go
│   ├── db/                     # sqlc generated — NEVER edit manually
│   ├── handlers/               # handler structs per domain
│   ├── middleware/             # shared middleware (ratelimit, etc.)
│   ├── routes/routes.go        # SetupRouter wires handlers
│   ├── storage/s3.go           # S3Client
│   └── utils/json.go           # ResponseWithJSON, ResponseWithError
├── .env / .env.example
├── .air.toml
├── sqlc.yaml
└── go.mod / go.sum
```

Bootstrap:
```bash
go mod init github.com/Tanveer-rajpurohit/<project-name>
go get github.com/go-chi/chi/v5 github.com/go-chi/cors github.com/joho/godotenv github.com/jackc/pgx/v5 github.com/golang-jwt/jwt/v5 golang.org/x/crypto
go install github.com/sqlc-dev/sqlc/cmd/sqlc@latest
go install -tags 'postgres' github.com/golang-migrate/migrate/v4/cmd/migrate@latest
go install github.com/air-verse/air@latest && air init
```

## 2. `cmd/server/main.go` (timeouts + CORS + graceful shutdown)

```go
package main

import (
    "context"
    "log"
    "net/http"
    "os"
    "os/signal"
    "syscall"
    "time"

    "github.com/Tanveer-rajpurohit/<project>/internal/config"
    "github.com/Tanveer-rajpurohit/<project>/internal/db"
    "github.com/Tanveer-rajpurohit/<project>/internal/routes"
    "github.com/go-chi/chi/v5"
    "github.com/go-chi/cors"
    "github.com/joho/godotenv"
)

func main() {
    if err := godotenv.Load(); err != nil {
        log.Println("no .env file, using system env")
    }
    port := os.Getenv("PORT")
    if port == "" {
        port = "8080"
    }

    pool := config.ConnectDB()
    defer pool.Close()

    router := chi.NewRouter()
    router.Use(cors.Handler(cors.Options{
        AllowedOrigins:   []string{os.Getenv("ALLOWED_ORIGIN")}, // never "*" in prod
        AllowedMethods:   []string{"GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"},
        AllowedHeaders:   []string{"Accept", "Authorization", "Content-Type"},
        AllowCredentials: true,
        MaxAge:           300,
    }))

    v1 := chi.NewRouter()
    routes.SetupRouter(v1, db.New(pool))
    router.Mount("/api/v1", v1)

    srv := &http.Server{
        Handler:           router,
        Addr:              ":" + port,
        ReadHeaderTimeout: 2 * time.Second,
        ReadTimeout:       10 * time.Second,
        WriteTimeout:      30 * time.Second,
        IdleTimeout:       120 * time.Second,
    }

    ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
    defer stop()

    go func() {
        log.Printf("server listening on :%s", port)
        if err := srv.ListenAndServe(); err != nil && err != http.ErrServerClosed {
            log.Fatalf("server error: %v", err)
        }
    }()

    <-ctx.Done()
    shutdownCtx, cancel := context.WithTimeout(context.Background(), 15*time.Second)
    defer cancel()
    if err := srv.Shutdown(shutdownCtx); err != nil {
        log.Printf("shutdown error: %v", err)
    }
}
```

## 3. sqlc & Handler conventions

`sqlc.yaml` uses `sql_package: "pgx/v5"`, `emit_json_tags: true`, `json_tags_case_style: "snake"`, `out: "internal/db"`. Regenerate with `sqlc generate` after any migration or query edit.

```go
type UserHandler struct { Q *db.Queries }

func (h *UserHandler) GetByID(w http.ResponseWriter, r *http.Request) {
    var id pgtype.UUID
    if err := id.Scan(chi.URLParam(r, "id")); err != nil {
        utils.ResponseWithError(w, http.StatusBadRequest, "invalid id")
        return
    }
    user, err := h.Q.GetUserByID(r.Context(), id) // always r.Context()
    switch {
    case errors.Is(err, pgx.ErrNoRows):
        utils.ResponseWithError(w, http.StatusNotFound, "user not found")
    case err != nil:
        utils.ResponseWithError(w, http.StatusInternalServerError, "internal server error")
    default:
        utils.ResponseWithJSON(w, http.StatusOK, user)
    }
}
```

## 4. Non-negotiable rules & bugs to kill

- Wrap rising errors with `%w`: `fmt.Errorf("get user %s: %w", id, err)`; branch on `errors.Is` / sentinel errors, never error strings.
- Never use `context.Background()` inside request handlers (`r.Context()` propagates cancellation/deadlines).
- Never ignore parse (`strconv.Atoi`, `id.Scan`) or mutation/delete errors (`if err := h.Q.DeleteUser(...); err != nil`).
- Use `UUID` primary keys (`gen_random_uuid()`) and `TIMESTAMPTZ` (never `SERIAL` in public URLs or bare `TIMESTAMP`).
- Stream S3 bodies (`io.Reader`), bound cleanup goroutines via `stop` channel, log once at boundary with `log/slog`, and run `go test -race ./...` + `go vet ./...`.

## 5. Sub-guides (load only when needed)

| Topic | Read |
|---|---|
| JWT access/refresh tokens, auth middleware, rate limiter store | `references/auth-ratelimit.md` |
| S3 streaming uploads/downloads, Asynq background workers | `references/storage-jobs.md` |
| WebSocket hub, gRPC service, Cobra CLI, migrations, pgxpool/errgroup/slog | `references/realtime-grpc-cli.md` |
