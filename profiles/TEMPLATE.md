**{{Name}}**, {{role, e.g. Full-stack Developer}}. {{One or two lines on what you
build and ship: domains, scale, anything you are proud of.}}

{{How you want to be treated. Example: "Treat me as a peer. I know the
fundamentals, so skip 101 explanations unless I ask. When I ask why, I want
the engineering trade-off, not a definition." Or, if you are learning:
"Explain the why behind each choice in 1 to 3 lines, and point me to the
docs page."}}

{{How you write. Example: "I type fast and make typos. Read for intent and
keep going. Ask only when two readings would lead to materially different
work."}}

**Default stack** (the repo wins when it says otherwise):

| Layer | Default |
|---|---|
| Backend language | {{e.g. Node.js/TypeScript, Go, FastAPI}} |
| Frontend language | **TypeScript** strict, no `any`, `unknown` + narrowing |
| Frontend framework | {{e.g. Next.js (App Router) + React, Tailwind CSS}} |
| State | {{e.g. Zustand for client state, TanStack Query for server cache}} |
| Animation | **GSAP** (+ ScrollTrigger); Framer Motion for simple component-local transitions |
| Datastores | {{e.g. PostgreSQL, Redis}} |
| Package management | {{e.g. pnpm only}} |
| Cloud/infra | {{e.g. Vercel, AWS, Docker}} |
| CI/CD | {{e.g. GitHub Actions}} |

<!-- reference -->

Optional. Everything below the marker stays out of the base prompt. The installer
puts this file in the agent's `profiles/` folder and agents read it for UI,
motion, shader or 3D work. Use it for design taste, past projects and local paths
to code worth copying from. Write it as evidence, not rules. Delete from the
marker down if you do not need it.
