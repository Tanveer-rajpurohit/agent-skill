# React & Next.js engineering patterns

Distilled from Vercel's `react-best-practices` and `composition-patterns`. Apply when authoring, reviewing, or refactoring React 18/19 and Next.js App Router code.

## 1. Eliminating waterfalls (CRITICAL)

- **Parallelize independent awaits**: Use `Promise.all([a(), b()])` (or `better-all` for partial dependencies) instead of sequential `await` chains.
- **Defer `await` to the branch**: Don't `await` before checking cheap sync conditions or early returns; start promises early in API routes/Server Actions and `await` as late as possible.
- **Stream with `<Suspense>`**: Wrap independent slow server subtrees in `<Suspense>` boundaries with layout-matched skeletons so fast shell/above-the-fold HTML renders immediately.

## 2. Bundle size & Server/Client boundaries (CRITICAL / HIGH)

- **No barrel re-export drag**: Import directly (`lucide-react/dist/esm/icons/...` or configured `optimizePackageImports`) instead of pulling giant icon/UI barrels into client chunks.
- **Dynamic imports for heavy client UI**: Code-split editors, charts, maps, 3D canvases, and modals via `next/dynamic` (`ssr: false` only when browser-only). Defer analytics/telemetry until after hydration.
- **Authenticate inside every Server Action**: Treat `'use server'` functions like public POST endpoints — always check auth, authorization (IDOR), and Zod schema validation inside the action itself.
- **Minimal RSC -> Client serialization**: Pass only the primitive/display fields a Client Component actually renders, never entire DB rows or nested objects.
- **Deduplicate & isolate server state**: Use `React.cache()` for per-request DB/auth dedup; never store request-scoped or user-scoped mutable state in module-level globals.
- **Static I/O hoisted**: Load fonts, local files, or static configs at module level outside request handlers.

## 3. Re-render & DOM rendering hygiene (MEDIUM)

- **Derive during render, never `useEffect`**: Compute derived values inline during render instead of syncing state with `useEffect` + `setState`. Use functional `setState(prev => ...)` and lazy initializers `useState(() => ...)` for expensive initial values.
- **Don't subscribe to unused state**: Read transient values via `useRef` or event handlers instead of triggering renders; subscribe to derived booleans (`const isOpen = ...`) when raw values churn.
- **Keep interactions in handlers**: Put side effects triggered by user clicks/submits directly in event handlers, not `useEffect`.
- **Non-urgent updates**: Use `startTransition` / `useTransition` for tab switches, filters, and loading state without blocking typing; `useDeferredValue` for expensive filtered lists.
- **Never define components inside components**: Nested component functions remount on every parent render and destroy DOM/focus state.
- **JSX pitfalls**: Use `condition ? <A /> : null` instead of `condition && <A />` (prevents rendering `0`), hoist static JSX outside components, apply `content-visibility: auto` on long lists, and animate a wrapper `<div>` rather than raw `<svg>` nodes when GPU-compositing complex paths.

## 4. Composition & React 19 architecture (HIGH / MEDIUM)

- **Kill boolean prop proliferation**: Do not pile `isCompact`, `hasHeader`, `showFooter`, `variantA`, `isEditing` onto one component. Split into **compound components** sharing context (`<Card><Card.Header /><Card.Body /></Card>`) or **explicit variant components** (`<CompactComposer />`, `<FullComposer />`).
- **Decouple state via Context interface**: Expose `{ state, actions, meta }` through context so the provider owns persistence/mutations and UI subcomponents stay swappable.
- **Prefer `children` over `renderX` props**: Composable JSX slots beat callback props for layout readability and RSC compatibility.
- **React 19 APIs**: Pass `ref` directly as a normal prop (drop `forwardRef`), and use `use(Context)` / `use(Promise)` where React 19 is active.
