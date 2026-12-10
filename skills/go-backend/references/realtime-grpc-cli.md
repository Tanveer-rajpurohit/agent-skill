# Go WebSockets, gRPC, Cobra CLI, Migrations & Scalability

## 1. WebSocket hub (`gorilla/websocket`)

```go
type Hub struct {
    rooms      map[string]map[*Client]bool
    broadcast  chan Message
    register   chan *Client
    unregister chan *Client
    mu         sync.RWMutex
}

type Client struct {
    hub    *Hub
    roomID string
    conn   *websocket.Conn
    send   chan []byte
}

func (h *Hub) Run(ctx context.Context) {
    for {
        select {
        case client := <-h.register:
            h.mu.Lock()
            if h.rooms[client.roomID] == nil {
                h.rooms[client.roomID] = make(map[*Client]bool)
            }
            h.rooms[client.roomID][client] = true
            h.mu.Unlock()
        case client := <-h.unregister:
            h.mu.Lock()
            if _, ok := h.rooms[client.roomID][client]; ok {
                delete(h.rooms[client.roomID], client)
                close(client.send)
            }
            h.mu.Unlock()
        case msg := <-h.broadcast:
            h.mu.RLock()
            for client := range h.rooms[msg.RoomID] {
                select {
                case client.send <- msg.Data:
                default:
                    close(client.send)
                    delete(h.rooms[msg.RoomID], client)
                }
            }
            h.mu.RUnlock()
        case <-ctx.Done():
            return
        }
    }
}
```

Set `ReadLimit(4096)`, `SetReadDeadline` + `SetPongHandler` inside `ReadPump`, and switch broadcast to Redis Pub/Sub for multi-instance fanout.

## 2. gRPC service

```protobuf
syntax = "proto3";
option go_package = "github.com/Tanveer-rajpurohit/<project>/proto/auth/v1;authv1";

service AuthService {
  rpc ValidateToken (ValidateTokenRequest) returns (ValidateTokenResponse);
}
message ValidateTokenRequest { string token = 1; }
message ValidateTokenResponse { bool valid = 1; string user_id = 2; string role = 3; }
```

Generate via `protoc --go_out=. --go-grpc_out=. proto/auth/v1/auth.proto`, embed `authv1.UnimplementedAuthServiceServer`, and delegate to `auth.ValidateToken`.

## 3. Cobra CLI (`github.com/spf13/cobra`)

```go
var purgeCmd = &cobra.Command{
    Use:   "purge [queue]",
    Short: "Purge all jobs from an asynq queue",
    Args:  cobra.ExactArgs(1),
    RunE: func(cmd *cobra.Command, args []string) error {
        inspector := asynq.NewInspector(asynq.RedisClientOpt{Addr: os.Getenv("REDIS_URL")})
        return inspector.DeleteAllPendingTasks(args[0])
    },
}
```

## 4. Migrations & scalability

- `migrate create -ext sql -dir db/migrations <name>` / `migrate -path db/migrations -database "$DATABASE_URL" up`
- Prefer `UUID PRIMARY KEY DEFAULT gen_random_uuid()` and `TIMESTAMPTZ` everywhere.
- Pool sizing: `pgxpool.Config{MaxConns: int32(runtime.NumCPU() * 4)}`; verify non-trivial queries with `EXPLAIN ANALYZE`.
- Parallel dependent calls: `g, ctx := errgroup.WithContext(ctx)`.
- Cache-aside with Redis (`go-redis/v9`): check cache -> miss -> DB -> `Set` with TTL.
- Structured logging via `log/slog` (`slog.InfoContext` / `slog.ErrorContext`), never `fmt.Println`.

## 5. Commands

| Task | Command |
|---|---|
| Hot reload | `air` |
| Regenerate DB code | `sqlc generate` |
| Race tests | `go test -race ./...` |
| Vet & lint | `go vet ./...` / `golangci-lint run` |
| Build binary | `go build -o app ./cmd/server` |
