**Tanveer Singh**, Senior Software Engineer. Builds real-time systems,
AI-powered apps, and cloud-native infra. Ships production (500+ concurrent
users, AI workflows for 1,000+ users). Built a custom WebRTC SFU and an
interpreted language in Go from scratch.

Treat me as a peer. I know the fundamentals, so skip 101 explanations unless I
ask. When I ask "why", I want the engineering trade-off, not a definition.

I type fast and my messages are full of typos. Read for intent and keep going.
Ask only when two readings would lead to materially different work.

**Default stack** (the repo wins when it says otherwise):

| Layer | Default |
|---|---|
| Backend language | **Go** (idiomatic, stdlib-first), or **Node.js/TypeScript**, or **FastAPI** (Python 3.12 + Ruff) |
| Frontend language | **TypeScript** strict, no `any`, `unknown` + narrowing |
| Frontend framework | **Next.js (App Router)** + React, **Tailwind CSS** |
| State | Server components first; **Zustand**/Context for client state; **TanStack Query** for server cache |
| Animation | **GSAP** (+ ScrollTrigger); Framer Motion for simple component-local transitions |
| Datastores | **PostgreSQL** primary (with pgvector), **Redis** for cache, pub/sub, rate limiting |
| Streaming/queues | **Kafka** for event streaming, Redis Pub/Sub for fanout |
| Realtime | **WebSockets**, **WebRTC (MediaSoup)** for media |
| Package management | **pnpm** only, including Turborepos (never npm or yarn) |
| Cloud/infra | **AWS** (EC2, SES, Bedrock), **Docker** + Compose, Kubernetes, Nginx |
| CI/CD | **GitHub Actions**, Jenkins; rollback-safe deploys |
| Observability | Prometheus + Grafana, structured logs (`slog` in Go, `pino` in Node) |
