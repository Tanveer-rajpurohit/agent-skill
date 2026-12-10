# Go Auth (JWT) & Rate Limiting

## 1. JWT access + refresh (`internal/auth/jwt.go`)

```go
package auth

import (
    "errors"
    "fmt"
    "os"
    "time"

    "github.com/golang-jwt/jwt/v5"
)

type Claims struct {
    UserID string `json:"user_id"`
    Role   string `json:"role"`
    jwt.RegisteredClaims
}

const (
    accessTTL  = 15 * time.Minute
    refreshTTL = 7 * 24 * time.Hour
)

func GenerateAccessToken(userID, role string) (string, error) {
    return sign(userID, role, accessTTL, "JWT_SECRET")
}

func GenerateRefreshToken(userID, role string) (string, error) {
    return sign(userID, role, refreshTTL, "JWT_REFRESH_SECRET")
}

func sign(userID, role string, ttl time.Duration, envKey string) (string, error) {
    secret := os.Getenv(envKey)
    if secret == "" {
        return "", fmt.Errorf("env %s not set", envKey)
    }
    claims := Claims{
        UserID: userID,
        Role:   role,
        RegisteredClaims: jwt.RegisteredClaims{
            ExpiresAt: jwt.NewNumericDate(time.Now().Add(ttl)),
            IssuedAt:  jwt.NewNumericDate(time.Now()),
        },
    }
    return jwt.NewWithClaims(jwt.SigningMethodHS256, claims).SignedString([]byte(secret))
}

func ValidateToken(tokenStr string, isRefresh bool) (*Claims, error) {
    envKey := "JWT_SECRET"
    if isRefresh {
        envKey = "JWT_REFRESH_SECRET"
    }
    secret := os.Getenv(envKey)
    token, err := jwt.ParseWithClaims(tokenStr, &Claims{}, func(t *jwt.Token) (any, error) {
        if _, ok := t.Method.(*jwt.SigningMethodHMAC); !ok {
            return nil, fmt.Errorf("unexpected signing method: %v", t.Header["alg"])
        }
        return []byte(secret), nil
    })
    if err != nil || !token.Valid {
        return nil, errors.New("invalid token")
    }
    return token.Claims.(*Claims), nil
}
```

## 2. Auth middleware (`internal/auth/middleware.go`)

```go
package auth

import (
    "context"
    "net/http"
    "strings"

    "github.com/Tanveer-rajpurohit/<project>/internal/utils"
)

type contextKey string

const ClaimsKey contextKey = "claims"

func RequireAuth(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        header := r.Header.Get("Authorization")
        if !strings.HasPrefix(header, "Bearer ") {
            utils.ResponseWithError(w, http.StatusUnauthorized, "unauthorized")
            return
        }
        claims, err := ValidateToken(strings.TrimPrefix(header, "Bearer "), false)
        if err != nil {
            utils.ResponseWithError(w, http.StatusUnauthorized, "invalid token")
            return
        }
        next.ServeHTTP(w, r.WithContext(context.WithValue(r.Context(), ClaimsKey, claims)))
    })
}

func RequireAdmin(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        claims, ok := r.Context().Value(ClaimsKey).(*Claims)
        if !ok || claims.Role != "admin" {
            utils.ResponseWithError(w, http.StatusForbidden, "forbidden")
            return
        }
        next.ServeHTTP(w, r)
    })
}

func GetClaims(r *http.Request) (*Claims, bool) {
    claims, ok := r.Context().Value(ClaimsKey).(*Claims)
    return claims, ok
}
```

## 3. Rate limiting (`internal/middleware/ratelimit.go`)

Single-instance token bucket with bounded cleanup goroutine (`Stop()` called on shutdown). For multi-instance deployments, move to Redis sliding-window rate limiting (`../system-design/PATTERNS.md`).

```go
package middleware

import (
    "net"
    "net/http"
    "sync"
    "time"

    "github.com/Tanveer-rajpurohit/<project>/internal/auth"
    "github.com/Tanveer-rajpurohit/<project>/internal/utils"
    "golang.org/x/time/rate"
)

type Store struct {
    mu       sync.Mutex
    limiters map[string]*entry
    interval time.Duration
    burst    int
    stop     chan struct{}
}

type entry struct {
    limiter  *rate.Limiter
    lastSeen time.Time
}

func NewStore(refill time.Duration, burst int) *Store {
    s := &Store{
        limiters: make(map[string]*entry),
        interval: refill,
        burst:    burst,
        stop:     make(chan struct{}),
    }
    go s.cleanupLoop()
    return s
}

func (s *Store) Stop() { close(s.stop) }

func (s *Store) cleanupLoop() {
    ticker := time.NewTicker(2 * time.Minute)
    defer ticker.Stop()
    for {
        select {
        case <-ticker.C:
            s.mu.Lock()
            for id, e := range s.limiters {
                if time.Since(e.lastSeen) > 5*time.Minute {
                    delete(s.limiters, id)
                }
            }
            s.mu.Unlock()
        case <-s.stop:
            return
        }
    }
}

func (s *Store) get(key string) *rate.Limiter {
    s.mu.Lock()
    defer s.mu.Unlock()
    e, ok := s.limiters[key]
    if !ok {
        e = &entry{limiter: rate.NewLimiter(rate.Every(s.interval), s.burst)}
        s.limiters[key] = e
    }
    e.lastSeen = time.Now()
    return e.limiter
}

func (s *Store) Limit(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        key := ""
        if claims, ok := auth.GetClaims(r); ok {
            key = claims.UserID
        }
        if key == "" {
            ip, _, err := net.SplitHostPort(r.RemoteAddr)
            if err != nil {
                ip = r.RemoteAddr
            }
            key = ip
        }
        if !s.get(key).Allow() {
            w.Header().Set("Retry-After", "60")
            utils.ResponseWithError(w, http.StatusTooManyRequests, "too many requests")
            return
        }
        next.ServeHTTP(w, r)
    })
}
```
