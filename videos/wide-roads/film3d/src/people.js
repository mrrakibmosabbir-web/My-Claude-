// original round-headed characters, drawn fresh for every frame (breathing, blinking, glancing, cloth and weight shifts)
import { T, INK, PI, sin, cos, abs, clamp, lerp, tone, cv, rng, back } from './core.js';
const O = 5;
export function shape(g, pts, fill, line = O, closed = true) { // smooth outline through points
  g.beginPath(); const n = pts.length; if (closed) { const m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; let s = m(pts[n - 1], pts[0]); g.moveTo(...s); for (let i = 0; i < n; i++) g.quadraticCurveTo(...pts[i], ...m(pts[i], pts[(i + 1) % n])); g.closePath(); } else { g.moveTo(...pts[0]); for (let i = 1; i < n - 1; i++) g.quadraticCurveTo(...pts[i], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2); g.lineTo(...pts[n - 1]); }
  if (fill) { g.fillStyle = fill; g.fill(); } if (line) { g.strokeStyle = INK; g.lineWidth = line; g.stroke(); } }
export function poly(g, pts, fill, line = O) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (line) { g.strokeStyle = INK; g.lineWidth = line; g.stroke(); } }
export const dot = (g, x, y, r, f, l = 0, ry = r) => { g.beginPath(); g.ellipse(x, y, r, ry, 0, 0, 7); g.fillStyle = f; g.fill(); if (l) { g.strokeStyle = INK; g.lineWidth = l; g.stroke(); } };
export const line = (g, pts, c = INK, w = O) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.strokeStyle = c; g.lineWidth = w; g.stroke(); };
const hg = (g, x0, x1, c, a = .22, b = -.3) => { const d = g.createLinearGradient(x0, 0, x1, 0); d.addColorStop(0, tone(c, a)); d.addColorStop(.45, c); d.addColorStop(1, tone(c, b)); return d; };
export const star = (g, x, y, r, f = '#e2382f', l = 2.5) => poly(g, [...Array(10)].map((_, i) => [x + (i % 2 ? r * .42 : r) * sin(i * PI / 5), y - (i % 2 ? r * .42 : r) * cos(i * PI / 5)]), f, l);
const GOLD = '#ffcf45';

function ik(a, b, l1, l2, s) { const dx = b[0] - a[0], dy = b[1] - a[1], d = clamp(Math.hypot(dx, dy), .01, l1 + l2 - .5), q = Math.atan2(dy, dx), c = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)); const e = [a[0] + l1 * cos(q + s * c), a[1] + l1 * sin(q + s * c)]; return [e, [a[0] + d * cos(q), a[1] + d * sin(q)]]; }

function torso(g, s, t, sw) {
  const c = s.top, len = s.len || 0, W = s.w || 36, H = 40 + len * .22; // coat
  const y1 = -64 + len, f = sw;
  const body = () => { g.beginPath(); g.moveTo(-17, -170); g.quadraticCurveTo(-W, -168, -W - 1, -146); g.quadraticCurveTo(-W + 3, -118, -W + 3, -100); g.quadraticCurveTo(-H - f * .3, -86, -H - 3 + f, y1); g.quadraticCurveTo(0, y1 + 9, H + 3 + f, y1); g.quadraticCurveTo(H - f * .3, -86, W - 3, -100); g.quadraticCurveTo(W - 3, -118, W + 1, -146); g.quadraticCurveTo(W, -168, 17, -170); g.closePath(); };
  body(); g.fillStyle = hg(g, -W, W, c); g.fill(); g.save(); g.clip();
  g.fillStyle = 'rgba(20,6,40,.2)'; g.beginPath(); g.ellipse(4, -170, 44, 22, 0, 0, 7); g.fill(); // shadow of the head
  const k = s.kit;
  if (k === 'army') { line(g, [[0, -160], [f * .5, y1 + 6]], INK, 3.4); for (let i = 0; i < 4; i++) dot(g, 6, -148 + i * 17, 3.6, GOLD, 2); for (const q of [-1, 1]) { poly(g, [[q * 9, -138], [q * 28, -138], [q * 28, -118], [q * 18, -114], [q * 9, -118]], tone(c, .1), 2.8); dot(g, q * 18, -126, 2.4, GOLD, 1.4); } if (len) { line(g, [[-20 + f * .3, -84], [-24 + f, y1]], 'rgba(20,6,30,.45)', 3); line(g, [[20 + f * .3, -84], [24 + f, y1]], 'rgba(20,6,30,.45)', 3); } }
  if (k === 'suit') { poly(g, [[-15, -172], [15, -172], [0, -112]], '#fffaf0', 3); poly(g, [[-5, -164], [5, -164], [3, -152], [8, -124], [0, -112], [-8, -124], [-3, -152]], s.tie || '#d8383a', 3); for (const q of [-1, 1]) poly(g, [[q * 14, -174], [q * 30, -160], [q * 25, -142], [q * 30, -138], [0, -104], [0, -110]], tone(c, .16), 3.2); line(g, [[0, -106], [f * .5, y1 + 6]], INK, 3.4); dot(g, 7, -96, 3.4, GOLD, 2); dot(g, 7, -82, 3.4, GOLD, 2); poly(g, [[15, -134], [28, -136], [27, -128], [15, -127]], '#fffaf0', 2.2); }
  if (k === 'kimono') { poly(g, [[-14, -172], [14, -172], [3, -128]], '#fffaf0', 2.6); const r = rng(5); for (let i = 0; i < 13; i++) { const x = -40 + r() * 80, y = -150 + r() * 120; for (let a = 0; a < 5; a++) dot(g, x + 5 * cos(a * 1.257), y + 5 * sin(a * 1.257), 3.2, s.trim); dot(g, x, y, 2, GOLD); } for (const q of [-1, 1]) poly(g, [[q * 13, -175], [q * 22, -170], [q * -8, -112], [q * -16, -116]], tone(c, .35), 3); }
  if (k === 'cardi') { poly(g, [[-14, -172], [14, -172], [9, y1 + 9], [-9, y1 + 9]], '#fff6e2', 3); line(g, [[0, -160], [0, -70]], 'rgba(20,6,30,.35)', 2); for (let i = 0; i < 4; i++) dot(g, 13, -140 + i * 18, 3.2, GOLD, 1.8); for (const q of [-1, 1]) poly(g, [[q * 14, -90], [q * 34, -90], [q * 33, -72], [q * 15, -72]], tone(c, .14), 2.6); }
  if (k === 'vest') { poly(g, [[-26, -172], [26, -172], [0, -128]], '#fffaf0', 3); for (let i = -4; i < 5; i++) line(g, [[i * 11, -170], [i * 11, -60]], 'rgba(255,235,190,.2)', 2); line(g, [[0, -128], [0, y1 + 6]], INK, 3.2); for (let i = 0; i < 4; i++) dot(g, 6, -120 + i * 15, 3.2, GOLD, 1.8); poly(g, [[0, -156], [-15, -164], [-15, -146]], s.tie, 3); poly(g, [[0, -156], [15, -164], [15, -146]], s.tie, 3); dot(g, 0, -155, 4, s.tie, 2.4); g.beginPath(); g.arc(-14, -102, 14, .2, 2.4); g.strokeStyle = GOLD; g.lineWidth = 2.6; g.stroke(); }
  if (k === 'work') { poly(g, [[-15, -172], [15, -172], [0, -146]], '#fffaf0', 3); line(g, [[0, -146], [0, y1]], INK, 3); poly(g, [[-26, -134], [-8, -134], [-8, -116], [-26, -116]], tone(c, .12), 2.6); }
  if (s.strap) { line(g, [[-34, -162], [38, -88]], INK, 14); line(g, [[-34, -162], [38, -88]], s.strap, 8.5); }
  if (s.roll) { line(g, [[36, -160], [-36, -92]], INK, 24); line(g, [[36, -160], [-36, -92]], s.roll, 17); line(g, [[30, -164], [-38, -98]], 'rgba(255,255,255,.3)', 3); }
  if (s.belt) { g.fillStyle = INK; g.fillRect(-60, -101, 120, 19); g.fillStyle = s.belt; g.fillRect(-60, -98, 120, 13); g.fillStyle = 'rgba(255,255,255,.28)'; g.fillRect(-60, -97, 120, 3); if (k !== 'kimono') { poly(g, [[-10, -102], [10, -102], [10, -81], [-10, -81]], GOLD, 3); g.fillStyle = tone(s.belt, -.3); g.fillRect(-4.5, -96, 9, 9); } else dot(g, 0, -91, 5, GOLD, 2.4); }
  if (s.medals) for (let i = 0; i < s.medals; i++) { const x = 11 + i * 9; g.fillStyle = ['#e2382f', '#3f78d8', '#ffffff'][i % 3]; g.fillRect(x - 3.5, -146, 7, 8); g.strokeStyle = INK; g.lineWidth = 1.6; g.strokeRect(x - 3.5, -146, 7, 8); dot(g, x, -133, 4.4, GOLD, 1.8); }
  g.fillStyle = 'rgba(20,6,40,.16)'; g.beginPath(); g.moveTo(W + 9, -170); g.quadraticCurveTo(16, -120, 26, y1 + 10); g.lineTo(80, y1 + 10); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-W + 7, -152); g.lineTo(-W + 9, -112); g.stroke();
  g.restore(); body(); g.strokeStyle = INK; g.lineWidth = O; g.stroke();
  if (k === 'army' || s.collar) { poly(g, [[-19, -177], [19, -177], [22, -160], [0, -155], [-22, -160]], tone(c, -.06), 3.6); for (const q of [-1, 1]) poly(g, [[q * 7, -172], [q * 18, -173], [q * 19, -163], [q * 8, -160]], s.tab || '#e2382f', 2.4); }
  if (s.boards) for (const q of [-1, 1]) { poly(g, [[q * 18, -172], [q * 38, -166], [q * 40, -156], [q * 20, -162]], s.boards, 3); }
}
function sleeve(g, s, a, e, h, open, flip) {
  if (s.stick !== 0) { // one straight black line and a round hand
    const an = Math.atan2(h[1] - a[1], h[0] - a[0]); line(g, [a, h], INK, 10.5); if (open) { g.save(); g.translate(...h); g.rotate(an); for (const q of [-.95, -.3, .35, 1]) line(g, [[0, 0], [17 * cos(q), 17 * sin(q)]], INK, 6); g.restore(); } dot(g, ...h, 9.5, INK); return; }
  const c = s.sleeve || s.top, L = (w, col, k = 1) => { g.beginPath(); g.moveTo(...a); g.lineTo(...e); g.lineTo(lerp(e[0], h[0], k), lerp(e[1], h[1], k)); g.strokeStyle = col; g.lineWidth = w; g.stroke(); };
  const an = Math.atan2(h[1] - e[1], h[0] - e[0]); g.save(); g.translate(...h); g.rotate(an);
  if (open) for (const q of [-.9, -.3, .3, .9]) line(g, [[0, 0], [15 * cos(q), 15 * sin(q)]], INK, 6); else line(g, [[0, 0], [5, flip * -10]], INK, 6.5);
  dot(g, 0, 0, 9.5, INK); g.restore();
  L(20, INK, .78); L(12.5, c, .76); g.globalAlpha = .28; g.translate(-1.8, -1.8); L(3, '#fff', .6); g.translate(1.8, 1.8); g.globalAlpha = 1;
  const p = .74, x = lerp(e[0], h[0], p), y = lerp(e[1], h[1], p); g.save(); g.translate(x, y); g.rotate(an); g.fillStyle = s.cuff || tone(c, .25); g.strokeStyle = INK; g.lineWidth = 3; g.beginPath(); g.roundRect(-4, -10, 9, 20, 3); g.fill(); g.stroke(); g.restore(); }

function hat(g, s, f, t) {
  const h = s.hat, c = s.hatc, x = f * 5;
  if (h === 'cap') { // officer's peaked cap
    shape(g, [[-52, -36], [-70, -62], [-46, -86], [0, -95], [46, -86], [70, -62], [52, -36], [0, -30]], hg(g, -60, 60, c), O); line(g, [[-46, -72], [-20, -84], [4, -86]], 'rgba(255,255,255,.4)', 4);
    shape(g, [[-54, -26], [-55, -48], [0, -56], [55, -48], [54, -26], [0, -34]], s.band, 4); shape(g, [[-46 + x, -30], [x, -43], [46 + x, -30], [42 + x * 1.4, -17], [x * 1.4, -12], [-42 + x * 1.4, -17]], '#2c2433', 4); line(g, [[-30 + x, -26], [x, -31], [20 + x, -29]], 'rgba(255,255,255,.4)', 3); line(g, [[-44 + x, -34], [x, -43], [44 + x, -34]], GOLD, 3.4); if (s.badge !== 0) star(g, x * 1.5, -56, 9, GOLD); }
  if (h === 'helmet') { shape(g, [[-61, -14], [-64, -52], [-34, -84], [0, -90], [34, -84], [64, -52], [61, -14], [0, -24]], hg(g, -60, 60, c, .35, -.3), O); line(g, [[-45, -45], [-34, -64], [-18, -73]], 'rgba(255,255,255,.55)', 5); line(g, [[-60, -21], [0, -31], [60, -21]], INK, 3); if (s.badge !== 0) star(g, x * 1.6, -54, 12); g.beginPath(); g.moveTo(-52, -14); g.quadraticCurveTo(-46, 44, f * 14, 58); g.moveTo(52, -14); g.quadraticCurveTo(48, 44, f * 14, 58); g.strokeStyle = '#5a3a28'; g.lineWidth = 4; g.stroke(); }
  if (h === 'ushanka') { for (const q of [-1, 1]) shape(g, [[q * 46, -30], [q * 68, -20], [q * 70, 22 + 2 * sin(t * 5 + q)], [q * 58, 40 + 3 * sin(t * 5 + q)], [q * 48, 16]], hg(g, -70, 70, c), O); shape(g, [[-54, -32], [-58, -72], [-24, -92], [24, -92], [58, -72], [54, -32]], hg(g, -58, 58, tone(c, -.08)), O); shape(g, [[-62, -24], [-62, -58], [0, -66], [62, -58], [62, -24], [0, -32]], tone(c, .28), O); for (let i = 0; i < 11; i++) line(g, [[-50 + i * 10, -34 - (i % 3) * 5], [-47 + i * 10, -44 - (i % 3) * 4]], tone(c, -.2), 2.6); star(g, x * 1.6, -46, 13); }
  if (h === 'hair' || h === 'bun' || h === 'kid') { const m = 1.5 * sin(t * 3); if (h === 'bun') { dot(g, -f * 22, -72 + m * .5, 25, hg(g, -30, 30, c), O, 21); line(g, [[-f * 22 - 34, -84], [-f * 22 + 30, -62]], GOLD, 4.5); dot(g, -f * 22 - 34, -84, 5, '#e2382f', 2.4); for (const q of [-1, 1]) shape(g, [[q * 48, -28], [q * 63, -8], [q * 60 + m, 34], [q * 50, 22], [q * 50, -6]], c, 4); }
    shape(g, h === 'kid' ? [[-60, 8], [-64, -30], [-40, -66], [6, -73], [46, -60], [64, -26], [60, 8], [50, -24], [16, -22], [8, -26], [-20, -20], [-46, -22]] : [[-61, 6], [-65, -30], [-42, -64], [0, -74], [44, -62], [65, -28], [61, 6], [50, -20], [28 + f * 10, -40], [-16 + f * 12, -30], [-48, -16]], hg(g, -60, 60, c, .3, -.2), O); line(g, [[-44, -42], [-28, -56], [-8, -62]], 'rgba(255,255,255,.4)', 4.5); line(g, [[-52, -30], [-40, -44]], 'rgba(255,255,255,.25)', 3.5); }
  if (h === 'tanker') { // padded crew helmet with goggles
    for (const q of [-1, 1]) shape(g, [[q * 48, -30], [q * 66, -18], [q * 66, 20], [q * 54, 34], [q * 47, 10]], hg(g, -70, 70, c), O);
    shape(g, [[-60, -14], [-63, -50], [-34, -80], [0, -86], [34, -80], [63, -50], [60, -14], [0, -26]], hg(g, -60, 60, c, .35, -.3), O); for (const i of [-26, 0, 26]) line(g, [[i * 1.1, -80], [i * 1.5, -30]], 'rgba(0,0,0,.35)', 4);
    line(g, [[-60, -42], [0, -50], [60, -42]], INK, 9); for (const q of [-1, 1]) { g.beginPath(); g.ellipse(x * 1.4 + q * 19, -48, 17, 12, 0, 0, 7); g.fillStyle = '#9fe0f4'; g.fill(); g.strokeStyle = GOLD; g.lineWidth = 7; g.stroke(); g.strokeStyle = INK; g.lineWidth = 2.5; g.stroke(); line(g, [[x * 1.4 + q * 19 - 7, -50], [x * 1.4 + q * 19 - 1, -55]], '#fff', 3); } }
  if (h === 'hard') { // hair in a bun under a yellow hard hat
    if (s.bun) { dot(g, (f > 0 ? -1 : 1) * 62, 22, 19, hg(g, -70, -20, s.hairc), O); for (const q of [-1, 1]) shape(g, [[q * 46, -24], [q * 63, -6], [q * 60, 30], [q * 50, 20]], s.hairc, 4); }
    shape(g, [[-56, -28], [-56, -60], [-30, -86], [0, -92], [30, -86], [56, -60], [56, -28], [0, -36]], hg(g, -60, 60, c, .35, -.25), O); shape(g, [[-10, -34], [-10, -92], [0, -98], [10, -92], [10, -34]], tone(c, .2), 4); shape(g, [[-66 + x, -24], [-60, -36], [0, -45], [60, -36], [66 + x, -24], [x * 2, -28]], tone(c, -.08), O); line(g, [[-44, -52], [-34, -68], [-24, -75]], 'rgba(255,255,255,.65)', 5); }
  if (h === 'flat') { shape(g, [[-60, -20], [-68, -50], [-30, -78], [24, -80], [66, -54], [60, -20], [0, -32]], hg(g, -60, 60, c), O); shape(g, [[-34 + f * 30, -28], [f * 34, -40], [36 + f * 30, -28], [32 + f * 38, -16], [-28 + f * 38, -16]], tone(c, -.12), 4); line(g, [[-40, -54], [-14, -66]], 'rgba(255,255,255,.35)', 4); }
}
function face(g, s, p, t, f) {
  const sk = s.skin || '#fffdf8', r = 58; g.beginPath(); g.arc(0, 0, r, 0, 7); const d = g.createRadialGradient(-18, -20, 8, -4, -4, 72); d.addColorStop(0, '#ffffff'); d.addColorStop(.62, sk); d.addColorStop(1, '#c9c4da'); g.fillStyle = d; g.fill(); g.save(); g.clip();
  g.fillStyle = 'rgba(70,50,110,.2)'; g.beginPath(); g.ellipse(0, -48, 70, 33, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(70,50,110,.12)'; g.beginPath(); g.arc(0, 0, 60, 0, 7); g.arc(-13, -11, 58, 0, 7, true); g.fill();
  if (p.red) { g.fillStyle = `rgba(240,70,50,${p.red * .4})`; g.fillRect(-70, -70, 140, 140); } if (p.pale) { g.fillStyle = `rgba(90,130,230,${p.pale * .3})`; g.fillRect(-70, -70, 140, 60 + 50 * p.pale); }
  for (const q of [-1, 1]) { g.fillStyle = 'rgba(255,120,110,.2)'; g.beginPath(); g.ellipse(f * 14 + q * 36, 23, 11, 7, 0, 0, 7); g.fill(); } g.restore();
  g.beginPath(); g.arc(0, 0, r, 0, 7); g.strokeStyle = INK; g.lineWidth = O + .5; g.stroke();
  for (let i = 0; i < 3; i++) line(g, [[34 + i * 6, 32 - i * 7], [40 + i * 5, 26 - i * 7]], 'rgba(60,40,80,.35)', 2);
  if (s.beard) { const b = s.beard, m = 2 * sin(t * 2.4); shape(g, [[-56, 2], [-52, 40], [-28, 70], [f * 8 + m, 96], [28, 70], [54, 40], [56, 2], [40, 20], [f * 16 + 18, 18], [f * 16, 24], [f * 16 - 18, 18], [-40, 20]], b, O); for (const i of [-24, -8, 10, 26]) line(g, [[i, 52], [i * .8 + m, 70]], tone(b, -.25), 3); }
  // eyes: glance about and blink on their own unless told otherwise
  const sl = Math.floor(t / .85), rr = rng(sl * 7 + s.seed * 13), gx = (rr() - .5) * .7, gy = (rr() - .5) * .35, bl = (t % 2.3) < .13 && !(p.brow > .85) && (p.pupil || 1) > .85 ? 1 : 0; const look = p.look || [f * .75 + gx, gy]; let lid = p.lid ?? .12; if (bl) lid = 1; const br = p.brow || 0, up = p.raise || 0;
  for (const q of [-1, 1]) { const x = f * 17 + q * 20, R = (q * f > .1 ? 14.5 : 16.5) * (1 + .1 * up), y = 1;
    if (lid >= .97) { g.beginPath(); g.arc(x, y - 3, 13, .25, PI - .25); g.strokeStyle = INK; g.lineWidth = 5; g.stroke(); } else {
      dot(g, x, y, R, '#fff'); g.save(); g.beginPath(); g.arc(x, y, R, 0, 7); g.clip(); const P = (p.pupil || 1) * 6.6; dot(g, x + look[0] * 8.5, y + look[1] * 8, P, INK); dot(g, x + look[0] * 8.5 - 2.4, y + look[1] * 8 - 2.6, P * .32, '#fff');
      g.translate(x, y); g.rotate(-q * br * .38); g.fillStyle = tone(sk, -.12); g.fillRect(-26, -30, 52, 30 - R + lid * 2 * R); if (lid > .1 || br) line(g, [[-26, -R + lid * 2 * R], [26, -R + lid * 2 * R]], INK, 5); g.restore(); g.beginPath(); g.arc(x, y, R, 0, 7); g.strokeStyle = INK; g.lineWidth = 4.2; g.stroke(); }
    const by = -23 - up * 9 + (lid > .4 ? 2 : 0); g.save(); g.translate(x, by); g.rotate(-q * (br * .42 - up * .14)); shape(g, [[-15, 3], [-8, -5], [8, -5], [15, 3], [0, 0]], s.brow || s.hatc, 2.5); g.restore(); }
  if (s.specs) { for (const q of [-1, 1]) { g.beginPath(); g.arc(f * 17 + q * 20, 1, 20, 0, 7); g.strokeStyle = s.specs; g.lineWidth = 4.6; g.stroke(); } line(g, [[f * 17 - 3, -3], [f * 17 + 3, -3]], s.specs, 4.6); }
  const mx = f * 20, my = 33, tk = p.talk ? p.talk * (.25 + .75 * abs(sin(t * 11.3)) * (.45 + .55 * abs(sin(t * 4.7 + 1)))) : 0, m = p.mouth || 'flat';
  if (tk > .12 || m === 'open' || m === 'o') { const h = m === 'o' ? 7 : m === 'open' ? 15 : 4 + 11 * tk, w = m === 'o' ? 7 : 13; g.beginPath(); g.ellipse(mx, my + 2, w, h, 0, 0, 7); g.fillStyle = '#54141f'; g.fill(); g.save(); g.clip(); g.fillStyle = '#fff'; if (m !== 'o') g.fillRect(mx - 14, my - h - 4, 28, 7.5); dot(g, mx, my + h + 3, 10, '#e8606a', 0, 7); g.restore(); g.beginPath(); g.ellipse(mx, my + 2, w, h, 0, 0, 7); g.strokeStyle = INK; g.lineWidth = 4; g.stroke(); }
  else if (m === 'grit') { g.beginPath(); g.roundRect(mx - 15, my - 6, 30, 13, 5); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = INK; g.lineWidth = 3.8; g.stroke(); for (const i of [-7, 0, 7]) line(g, [[mx + i, my - 5], [mx + i, my + 6]], INK, 2.2); line(g, [[mx - 14, my], [mx + 14, my]], INK, 2.2); }
  else { const c = { flat: 0, smile: 9, frown: -8, smirk: 6 }[m] || 0; g.beginPath(); g.moveTo(mx - 14, my - (m === 'smirk' ? -3 : c * .4)); g.quadraticCurveTo(mx, my + c, mx + 14, my - c * .5); g.strokeStyle = INK; g.lineWidth = 4.8; g.stroke(); }
  if (s.stache) { const w = s.stache === 2 ? 32 : 25, y = 23 + (tk > .2 ? -2 : 0); shape(g, [[mx, y - 5], [mx + 12, y - 9], [mx + w, y + 3], [mx + w + 6, y - (s.stache === 2 ? 5 : -5)], [mx + w - 2, y + 11], [mx + 10, y + 6], [mx, y + 2], [mx - 10, y + 6], [mx - w + 2, y + 11], [mx - w - 6, y - (s.stache === 2 ? 5 : -5)], [mx - w, y + 3], [mx - 12, y - 9]], s.hairc || s.brow || s.hatc, 3.6); }
  if (p.sweat) for (let i = 0; i < p.sweat; i++) { const u = (t * .9 + i * .37) % 1, x = (i % 2 ? 1 : -1) * (47 + i * 4), y = -26 + u * 40; g.globalAlpha = 1 - u * u; shape(g, [[x, y - 11], [x + 7, y + 2], [x, y + 8], [x - 7, y + 2]], '#8fd8ff', 2.6); g.globalAlpha = 1; }
}
export function person(g, s, p) {
  const t = p.t + s.seed * 1.7, f = p.f ?? 0, dir = f < 0 ? -1 : 1, wk = p.walk, kn = p.kneel || 0, br = sin(t * 2.7); g.save(); g.lineJoin = g.lineCap = 'round';
  const bob = wk != null ? -5 * abs(sin(wk)) + 3 : br * 1.1, sway = wk != null ? 2 * sin(wk) : 3.2 * sin(t * 1.35), lean = (p.lean || 0) + (wk != null ? 4 * dir : 0) + .9 * sin(t * 1.1), hy = -76 + bob + kn * 58 + (p.crouch || 0);
  const rot = (x, y) => { const a = lean * PI / 180, X = x, Y = y + 76; return [sway + X * cos(a) - Y * sin(a), hy + X * sin(a) + Y * cos(a)]; };
  if (s.cape) { const w = 8 * sin(t * 3.4) + (wk != null ? -14 * dir : 0); shape(g, [rot(-30, -164), rot(-56, -120), rot(-62 + w * .6, -60), rot(-64 + w, -22), rot(-20 + w, -16), rot(20 + w, -20), rot(62 + w, -26), rot(56 + w * .5, -70), rot(32, -164)], hg(g, -60, 60, s.cape), O); for (const i of [-34, 0, 34]) line(g, [rot(i * .8, -110), rot(i + w, -28)], 'rgba(20,5,30,.35)', 3); }
  if (kn > .6) { shape(g, [[-62, -2], [-58, -30], [-30, -46], [30, -46], [58, -30], [62, -2], [0, 4]], hg(g, -60, 60, s.kit === 'kimono' ? s.top : s.legs || '#4a4458'), O); line(g, [[-6, -8], [14, -30]], 'rgba(20,5,30,.4)', 3); }
  else for (const q of [-1, 1]) { let fx = q * 19 + (p.step || 0) * q, fy = 0, ft = 0; if (wk != null) { const a = wk + (q > 0 ? PI : 0); fx = q * 5 + dir * (p.stride || 30) * cos(a); fy = -17 * Math.max(0, sin(a)); ft = -dir * .35 * Math.max(0, sin(a)); } else { fx += 0; }
    const hip = [sway + q * 13, hy + 2], [k, e] = ik(hip, [fx, fy - 9], wk != null || p.crouch ? 37 : 33.4, wk != null || p.crouch ? 37 : 33.4, -dir * (wk != null || q === dir ? 1 : -1)); if (s.stick !== 0) { line(g, [hip, [fx, fy - 2]], INK, 11); g.save(); g.translate(fx, fy); g.rotate(ft); const d = wk != null || abs(f) > .35 ? dir : q; line(g, [[0, -2], [17 * d, -1]], INK, 10.5); g.restore(); continue; }
    const L = (w, c, a) => line(g, a ? [hip, k, e] : [hip, k], c, w);
    if (s.legs) { L(21, INK, 0); L(13.5, s.legs, 0); } L(9, INK, 1); g.save(); g.translate(fx, fy); g.rotate(ft); const d = wk != null || abs(f) > .35 ? dir : q * .8; const bt = s.boot || '#5a3426';
    if (s.tall) { poly(g, [[-9, -34], [9, -34], [9, -8], [-9, -8]], bt, 4); line(g, [[-4, -29], [-4, -14]], 'rgba(255,255,255,.35)', 3); } shape(g, [[-10 * d, -15], [9 * d, -16], [27 * d, -9], [28 * d, 1], [6 * d, 3], [-11 * d, 2]], bt, 4); line(g, [[2 * d, -11], [14 * d, -8]], 'rgba(255,255,255,.35)', 2.6); g.restore(); }
  g.save(); g.translate(sway, hy); g.rotate(lean * PI / 180); g.scale(1, 1 + br * .008); g.translate(0, 76);
  const hands = [-1, 1].map(q => { const P = q < 0 ? p.L : p.R, sw = wk != null ? 20 * cos(wk + (q > 0 ? 0 : PI)) * dir : 0; const a = [q * 31, -150], b = P ? [P[0] + 2 * sin(t * 2.1 + q), P[1] + 2.2 * sin(t * 2.7 + q * 2)] : [q * 45 + sw + 2 * sin(t * 1.9 + q), -84 - abs(sw) * .25 + 1.6 * br]; const [e, h] = ik(a, b, 41, 40, (P && P[2]) || (q > 0 ? 1 : -1) * (b[1] < -118 ? -1 : 1) * -1); return { q, a, e, h }; });
  const arm = i => { const { q, a, e, h } = hands[i], it = q < 0 ? p.iL : p.iR; sleeve(g, s, a, e, h, q < 0 ? p.oL : p.oR, q); if (it) { g.save(); g.translate(...h); it(g, t); g.restore(); dot(g, ...h, 8.5, INK); } };
  const bk = p.behind || []; if (bk.includes('L')) arm(0); if (bk.includes('R')) arm(1); if (s.rifle && !p.norifle) { g.save(); g.translate(24, -150); g.rotate(.22); poly(g, [[-5, -120], [1, -120], [2, 0], [-6, 0]], '#4a4858', 3.4); poly(g, [[-7, -58], [4, -58], [8, 40], [16, 74], [-6, 74], [-8, 40]], '#a8623a', 4); g.restore(); }
  torso(g, s, t, 3 * sin(t * 2.2) + (wk != null ? 5 * sin(wk * 2) : 0));
  g.save(); g.translate(f * 4 + 1.4 * sin(t * 1.35 - .6), -170 - 46 + 1.6 * sin(t * 2.7 - .7) + (p.duck || 0)); g.rotate(((p.tilt || 0) + 2.2 * sin(t * 1.35 - .9)) * PI / 180); face(g, s, p, t, f); hat(g, s, f, t); if (p.over) p.over(g, t); g.restore();
  if (!bk.includes('L')) arm(0); if (!bk.includes('R')) arm(1);
  g.restore(); g.restore();
}
const base = { boot: '#5a3426' };
export const CAST = {
  gen: { kit: 'army', top: '#8a9a4c', hat: 'cap', hatc: '#7c8c42', band: '#d8342e', belt: '#7a4526', strap: '#8a5230', boards: GOLD, legs: '#7c8a46', tall: 1, boot: '#3a2a30', stache: 2, hairc: '#3a2c30', brow: '#3a2c30', medals: 3, cape: '#a82c34', len: 18 },
  adm: { kit: 'army', top: '#3f66b0', hat: 'cap', hatc: '#f4f1ea', band: '#2c4478', tab: GOLD, belt: '#2c3a5c', boards: GOLD, legs: '#365898', stache: 1, hairc: '#b8b4bc', brow: '#b8b4bc', medals: 2, len: 14 },
  gen2: { kit: 'army', top: '#a89a58', hat: 'cap', hatc: '#988a4c', band: '#d8342e', belt: '#7a4526', strap: '#8a5230', legs: '#988a4c', tall: 1, boot: '#3a2a30', brow: '#4a3830', medals: 2, len: 18 },
  min: { kit: 'suit', top: '#3f5fa8', hat: 'hair', hatc: '#33303c', brow: '#33303c', legs: '#4a4f68', specs: '#c88a34', tie: '#d8383a', boot: '#33262c', len: 10 },
  dip: { kit: 'suit', top: '#2f9484', hat: 'hair', hatc: '#4a3228', brow: '#4a3228', legs: '#4a4f68', tie: '#f0a830', stache: 1, hairc: '#4a3228', boot: '#33262c', len: 10 },
  clerk: { kit: 'vest', top: '#c8703c', sleeve: '#fff6e4', cuff: '#c8703c', tie: '#3f78d8', hat: 'hair', hatc: '#3a2c30', brow: '#3a2c30', legs: '#5a5068' },
  sov: { kit: 'army', top: '#b89058', hat: 'ushanka', hatc: '#8a6440', belt: '#6a3c22', strap: '#7a4a2c', tab: '#e2382f', legs: '#8a7048', tall: 1, boot: '#33262c', brow: '#6a4428', len: 40, rifle: 1 },
  off: { kit: 'army', top: '#b89058', hat: 'cap', hatc: '#a88048', band: '#d8342e', belt: '#6a3c22', boards: '#e2382f', legs: '#8a7048', tall: 1, boot: '#33262c', brow: '#5a3a28', stache: 0, medals: 3, len: 40 },
  inf: { kit: 'army', top: '#a8925a', hat: 'helmet', hatc: '#5f8048', belt: '#6a3c22', roll: '#c8a870', legs: '#8f7c4c', tall: 1, boot: '#33262c', brow: '#6a4428', rifle: 1, len: 14 },
  pa: { kit: 'work', top: '#4f86c0', hat: 'hair', hatc: '#33303c', brow: '#33303c', legs: '#54607a', belt: '#6a4426' },
  ma: { kit: 'kimono', top: '#e0607c', trim: '#ffe0d8', hat: 'bun', hatc: '#33303c', brow: '#33303c', belt: '#4a9a8c', len: 52, sleeve: '#e0607c' },
  kid: { kit: 'work', top: '#f0b03c', hat: 'kid', hatc: '#33303c', brow: '#33303c', legs: '#54607a' },
  man: { kit: 'work', top: '#6a9a5c', hat: 'flat', hatc: '#a8784a', brow: '#4a3228', legs: '#5a5068', belt: '#6a4426', stache: 1, hairc: '#4a3228' },
  her: { kit: 'cardi', top: '#ee7c34', hat: 'bun', hatc: '#8a4426', brow: '#8a4426', legs: '#3f5f8a', specs: '#3f78a8', boot: '#8a3a30', len: 14 },
  old: { kit: 'vest', top: '#5a62b4', sleeve: '#fff6e4', cuff: '#5a62b4', tie: '#d8383a', hat: 'hair', hatc: '#dcd8d4', brow: '#b8b0b0', beard: '#f1ece4', specs: '#c88a34', legs: '#6a5a50', len: 6 },
  crew: { kit: 'work', top: '#5f8a94', hat: 'flat', hatc: '#4a707c', brow: '#6a4428', legs: '#4f7682', belt: '#6a4426', boot: '#6a4028' },
};
Object.values(CAST).forEach((s, i) => { s.seed = i * 1.37 + .4; for (const k in base) s[k] ??= base[k]; });
const UW = 460, UH = 430, U = 1.75 / 300; // drawing units and metres
export class Actor {
  constructor(spec, res = 2.1) { this.s = spec; this.res = res; this.c = cv(UW * res, UH * res); this.g = this.c.getContext('2d'); this.x = new T.CanvasTexture(this.c); this.x.colorSpace = T.SRGBColorSpace; this.x.anisotropy = 4;
    this.m = new T.MeshBasicMaterial({ map: this.x, transparent: true, alphaTest: .35, side: T.DoubleSide }); this.geo = new T.PlaneGeometry(UW * U, UH * U).translate(0, (400 - UH / 2) * U, 0); }
  draw(p) { const { g, c, res } = this; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.setTransform(res, 0, 0, res, c.width / 2, 400 * res); person(g, this.s, p); this.x.needsUpdate = true; }
  mesh() { const m = new T.Mesh(this.geo, this.m); m.castShadow = true; return m; }
}
