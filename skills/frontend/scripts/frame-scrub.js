// Plays a rendered frame sequence (sprite sheet) on a canvas and can change
// direction at any moment, because it eases towards a target frame.
//
// <canvas data-sheet="glaze.webp" data-cols="6" data-frames="24" data-rest="9"></canvas>
// The canvas keeps its poster image underneath, so it works before this loads.

export const reduced = matchMedia('(prefers-reduced-motion: reduce)');

export async function frameScrub(canvas, { speed = 5 } = {}) {
  const { sheet, cols, frames, rest = 0 } = canvas.dataset;
  const count = Number(frames), perRow = Number(cols);
  const image = new Image();
  image.src = sheet;
  await image.decode();
  const w = image.naturalWidth / perRow;
  const h = image.naturalHeight / Math.ceil(count / perRow);
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d');
  let now = Number(rest), target = now, last = 0, raf = 0, shown = -1, settled = null;

  function draw() {
    const i = Math.round(now);
    if (i === shown) return;
    shown = i;
    ctx.clearRect(0, 0, w, h);
    ctx.drawImage(image, (i % perRow) * w, Math.floor(i / perRow) * h, w, h, 0, 0, w, h);
  }
  function tick(time) {
    const dt = Math.min((time - last) / 1000, 0.05);
    last = time;
    now += (target - now) * (1 - Math.exp(-speed * dt));
    const done = Math.abs(target - now) < 0.3;
    if (done) now = target;
    draw();
    raf = done ? 0 : requestAnimationFrame(tick);
    if (done) settled?.();
  }
  draw();
  canvas.dataset.ready = '';

  return {
    rest: Number(rest),
    end: count - 1,
    to(frame) {
      target = Math.max(0, Math.min(count - 1, frame));
      if (reduced.matches) { now = target; draw(); return Promise.resolve(); }
      if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); }
      return new Promise((resolve) => { settled = resolve; });
    },
  };
}
