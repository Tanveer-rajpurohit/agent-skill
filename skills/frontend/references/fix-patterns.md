# Fix patterns: common UI bugs, before and after

Used by FIX mode in `../SKILL.md`. Tailwind shown; translate to the project's
styling method (CSS modules, StyleX for Astryx, vanilla CSS) when it differs.

## A. Mobile horizontal overflow

```tsx
// Broken: fixed width forces a horizontal scrollbar under 640px
<div className="w-[640px] flex gap-4">

// Fixed: fluid container; min-w-0 lets flex children truncate
<div className="w-full max-w-2xl flex flex-col sm:flex-row gap-4 min-w-0">
```

Also check: long unbroken strings (`break-words` / `overflow-wrap:anywhere`),
images without `max-w-full`, `100vw` elements (include the scrollbar width),
and tables (wrap in `overflow-x-auto`).

## B. Opacity-fade button to a tactile button

```tsx
// Slop: sluggish opacity fade, no focus ring
<button className="bg-blue-600 text-white px-4 py-2 rounded transition hover:opacity-75">
  Submit
</button>

// Crafted: real hover colour, press feedback, visible focus, disabled state
<button className="inline-flex h-10 items-center justify-center rounded-md bg-zinc-900 px-4 text-sm font-medium text-white transition-[background-color,transform] duration-150 ease-[cubic-bezier(0.22,1,0.36,1)] hover:bg-zinc-800 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-zinc-950 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 dark:bg-zinc-50 dark:text-zinc-900 dark:hover:bg-zinc-200 dark:focus-visible:ring-zinc-300">
  Submit
</button>
```

## C. Dropdown or popover clipped inside a modal

```tsx
// Broken: overflow-hidden clips the absolutely positioned menu
<div className="overflow-hidden max-h-[500px]">
  <SelectDropdown />
</div>

// Fixed: scroll the modal body; render the menu in a portal
// (Radix/shadcn/Astryx popovers portal by default; keep that on)
<div className="relative max-h-[85vh] overflow-y-auto p-6">
  <SelectDropdown />
</div>
```

z-index fights usually mean a stacking context from `transform`, `filter`,
`opacity < 1`, or `isolation` on an ancestor. Portal the overlay instead of
raising numbers.

## D. Default card to a branded card

```tsx
// Slop: coloured left border, icon in the title, buzzword copy
<div className="border-l-4 border-indigo-500 p-4 rounded-lg bg-card shadow">
  <h3 className="flex items-center gap-2 font-bold">
    <Zap className="h-4 w-4 text-indigo-500" /> Fast Execution
  </h3>
  <p className="text-muted-foreground text-sm">Experience seamless workflows.</p>
</div>

// Crafted: neutral border, tight type, a real number, plain copy
<div className="rounded-lg border border-zinc-200 bg-white p-5 transition-colors hover:border-zinc-300 dark:border-zinc-800 dark:bg-zinc-900 dark:hover:border-zinc-700">
  <div className="flex items-baseline justify-between gap-2">
    <h3 className="text-sm font-medium tracking-tight text-zinc-900 dark:text-zinc-100">Execution latency</h3>
    <span className="font-mono text-xs tabular-nums text-zinc-500 dark:text-zinc-400">&lt; 14ms</span>
  </div>
  <p className="mt-2 text-xs leading-relaxed text-zinc-500 dark:text-zinc-400">
    Direct socket connection, no HTTP round trip.
  </p>
</div>
```

## E. Spinner to a skeleton

```tsx
// Slop: centred spinner, layout jumps when data lands
{isLoading ? <Spinner /> : <InvoiceList items={items} />}

// Crafted: skeleton shaped like the real rows, same height
{isLoading ? (
  <ul aria-busy="true" aria-label="Loading invoices" className="divide-y divide-zinc-200 dark:divide-zinc-800">
    {Array.from({ length: 5 }, (_, i) => (
      <li key={i} className="flex items-center justify-between py-3">
        <div className="h-4 w-40 animate-pulse rounded bg-zinc-200 dark:bg-zinc-800" />
        <div className="h-4 w-16 animate-pulse rounded bg-zinc-200 dark:bg-zinc-800" />
      </li>
    ))}
  </ul>
) : (
  <InvoiceList items={items} />
)}
```

## F. Blanket scroll fade to purposeful motion

```tsx
// Slop: every section fades in (slop rule 15)
<motion.section initial={{ opacity: 0, y: 40 }} whileInView={{ opacity: 1, y: 0 }}>

// Crafted: content renders immediately; animate only the thing that
// explains something (a chart drawing in, steps sequencing), and respect
// prefers-reduced-motion. Use the gsap skill with gsap.matchMedia().
<section>
```

## G. Icon-only button without a name

```tsx
// Broken: screen readers announce "button"
<button onClick={onClose}><X className="h-4 w-4" /></button>

// Fixed: accessible name, 44px target, focus ring
<button
  type="button"
  onClick={onClose}
  aria-label="Close dialog"
  className="inline-flex size-11 items-center justify-center rounded-md hover:bg-zinc-100 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-zinc-950 dark:hover:bg-zinc-800"
>
  <X aria-hidden="true" className="size-4" />
</button>
```
