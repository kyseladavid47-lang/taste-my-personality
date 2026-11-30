// David · Red Edition — interactions
// 1) the can spins on its own, faster on hover, drag to spin it with inertia
// 2) light mouse parallax (headline, wave, bubbles)

const root = document.documentElement;
const product = document.querySelector('.product');
const soda = document.querySelector('.soda');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- parallax ---------- */
if (!reduceMotion) {
    window.addEventListener('pointermove', (e) => {
        root.style.setProperty('--mx', ((e.clientX / window.innerWidth) * 2 - 1).toFixed(3));
        root.style.setProperty('--my', ((e.clientY / window.innerHeight) * 2 - 1).toFixed(3));
    });
}

/* ---------- can rotation ---------- */
let offset = 0;
let velocity = 0;
let hovering = false;
let dragging = false;
let lastX = 0;
let startX = 0;
let moved = 0;

const baseSpeed = reduceMotion ? 0 : 0.5;
const hoverSpeed = reduceMotion ? 0 : 2.2;

product.addEventListener('pointerenter', () => { hovering = true; });
product.addEventListener('pointerleave', () => { hovering = false; });

product.addEventListener('pointerdown', (e) => {
    dragging = true;
    startX = lastX = e.clientX;
    moved = 0;
    product.setPointerCapture(e.pointerId);
});

product.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    const dx = e.clientX - lastX;
    lastX = e.clientX;
    moved = Math.max(moved, Math.abs(e.clientX - startX));
    offset += dx * 1.4;
    velocity = dx * 1.4;
});

const endDrag = () => { dragging = false; };
product.addEventListener('pointerup', endDrag);
product.addEventListener('pointercancel', endDrag);

// click without dragging = quick spin
product.addEventListener('click', () => {
    if (moved < 6 && !reduceMotion) velocity = 26;
});

// keyboard
product.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') { velocity = -14; e.preventDefault(); }
    if (e.key === 'ArrowRight') { velocity = 14; e.preventDefault(); }
});

function frame() {
    if (!dragging) {
        const target = hovering ? hoverSpeed : baseSpeed;
        velocity += (target - velocity) * 0.04;
        offset += velocity;
    }
    // label is a square tile drawn at 85 % of the can height
    const w = soda.offsetHeight * 0.85;
    if (w > 0) offset = ((offset % w) + w) % w;
    soda.style.setProperty('--x', `${offset.toFixed(1)}px`);
    requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
