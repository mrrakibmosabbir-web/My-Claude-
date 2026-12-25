// styles.js - drawing styles for the story-video-maker engine.
// Load after draw.js + people.js (+ props.js). Call useStyle(STYLES[n]) once, before drawing.
// The video stage uses style 10 unless the story says `style: <id>` (style 1 = the original look).
const STYLES = [
  { id: 1, name: 'নরম ক্লাসিক', note: 'এখনকার ভিডিওর স্টাইল: নরম রঙিন আউটলাইন', line: 1, eyes: null, head: 1, bg: '#f4ead8' },
  { id: 2, name: 'কমিক বোল্ড', note: 'মোটা কালো আউটলাইন, উজ্জ্বল রং', line: 1.7, lineCol: '#1b1720', eyes: 'comic', head: 1.05, bg: '#fff3c4', bright: .12 },
  { id: 3, name: 'ফ্ল্যাট মিনিমাল', note: 'কোনো আউটলাইন নেই, ছোট বিন্দু চোখ', line: 0, eyes: 'dot', head: 1, bg: '#e7eef0', mute: .18 },
  { id: 4, name: 'কিউট বড়-মাথা', note: 'বড় মাথা, বড় চকচকে চোখ', line: .8, eyes: 'big', head: 1.36, bg: '#fde4ec', bright: .06 },
  { id: 5, name: 'ড্রামা রিয়েলিস্টিক', note: 'লম্বা শরীর, ছোট মাথা, টানা চোখ', line: .6, lineCol: '#3b2a22', eyes: 'almond', head: .84, tall: 1.07, bg: '#e9e2d6', mute: .22 },
  { id: 6, name: 'পেস্টেল সফট', note: 'হালকা রং, হালকা আউটলাইন', line: .75, soft: true, eyes: null, head: 1.08, bg: '#eaf4ef', pastel: .32 },
  { id: 7, name: 'গ্রাম্য বোল্ড', note: 'গাঢ় বাদামি মোটা আউটলাইন, গোল চোখ', line: 1.35, lineCol: '#3a2418', eyes: 'round', head: 1.14, bg: '#f6e2c0', bright: .05 },
  { id: 8, name: 'সেমি-রিয়েলিস্টিক', note: 'মানুষের মতো মাপ, আলো-ছায়া, সত্যিকারের চোখ, চিকন আউটলাইন', line: .45, lineCol: '#3a2a24', eyes: 'real', head: .74, tall: 1.1, grad: true, bg: '#e8e1d5', mute: .1 },
  { id: 10, name: 'গ্রামের সহজ স্টাইল', note: 'চিকন হাত-পা, আধবোজা চোখ, পুরনো উষ্ণ রং', line: .55, lineCol: '#2e2420', eyes: 'lid', head: 1.32, tall: .84, round: true, limb: .3, hand: .55, slim: .8, bg: '#d9c7a4', mute: .22, muteTo: '#a08a6a', vignette: true },
  { id: 9, name: 'পেইন্টেড রিয়েলিস্টিক', note: 'আউটলাইন নেই, রং দিয়ে আলো-ছায়া, সত্যিকারের চোখ', line: 0, eyes: 'real', head: .76, tall: 1.1, grad: true, bg: '#dfe6e3', mute: .06 }
];
let STYLE = STYLES[0];
function useStyle(S) {
  STYLE = S;
  const _shape = shape, _limb = limb, _face = face;
  const edge = (fill, st) => S.lineCol || (S.soft && fill && fill[0] === '#' ? mix(inkOf(fill), '#ffffff', .35) : st);
  shape = function (fn, fill, lw = 4, st) { const f = tint(fill); _shape(fn, S.grad ? shade(f) : f, lw * S.line, edge(f, st) || (f && f[0] === '#' ? inkOf(f) : INK)); };
  limb = function (a, j, b, w, col) {
    col = tint(col); w *= S.limb || 1;
    const go = (ww, cc) => { c.beginPath(); c.moveTo(...a); c.quadraticCurveTo(mixN(a[0], j[0], .95), mixN(a[1], j[1], .95), (j[0] + b[0]) / 2, (j[1] + b[1]) / 2); c.lineTo(...b); c.lineWidth = ww; c.strokeStyle = cc; c.lineJoin = c.lineCap = 'round'; c.stroke(); };
    if (S.line) go(w + (S.limb ? 4.5 : 7) * S.line, S.lineCol || (S.soft ? mix(inkOf(col), '#ffffff', .35) : inkOf(col)));
    go(w, S.grad ? shade(col) : col);
  };
  for (const k in AGES) AGES[k].head *= S.head;
  if (S.round) FACES.ball = [58, 57, 53];
  if (S.slim || S.round || S.tall) { const _person = person; person = (p, o, t) => _person({ ...p, wide: p.wide * (S.slim || 1), tall: (p.tall || 1) * (S.tall || 1), shape: S.round ? 'ball' : p.shape }, o, t); }
  if (S.hand) { const E = CanvasRenderingContext2D.prototype.ellipse; CanvasRenderingContext2D.prototype.ellipse = function (x, y, rx, ry, ...r) { if ((rx === 14 && ry === 11.5) || (rx === 8 && ry === 4.6)) { x *= S.hand; y *= S.hand; rx *= S.hand; ry *= S.hand; } return E.call(this, x, y, rx, ry, ...r); }; }
  if (S.eyes) face = function (p, o, t) { _face(p, o, t); eyes(p, o, t); };
}
// light from the left: a soft left-to-right gradient gives the shapes volume
function shade(col) {
  if (!col || col[0] !== '#' || col.length < 7) return col;
  const g = c.createLinearGradient(-70, -40, 70, 40); g.addColorStop(0, light(col, .14)); g.addColorStop(.45, col); g.addColorStop(1, dark(col, .2)); return g;
}
// colour shift for the whole style
function tint(col) {
  if (!col || col[0] !== '#' || col.length < 7 || /^#f[a-f]f[a-f]f[a-f]$/i.test(col)) return col;
  if (STYLE.pastel && hex(col).reduce((a, b) => a + b) > 200) col = mix(col, '#ffffff', STYLE.pastel);
  if (STYLE.mute) col = mix(col, STYLE.muteTo || '#8c8378', STYLE.mute);
  if (STYLE.bright) { const [r, g, b] = hex(col), m = (r + g + b) / 3, k = 1 + STYLE.bright * 3; col = '#' + [r, g, b].map(v => Math.round(clamp(m + (v - m) * k, 0, 255)).toString(16).padStart(2, '0')).join(''); }
  return col;
}
// repaint the eyes in this style's way (the engine's eyes are covered with skin first)
function eyes(p, o, t) {
  const mood = o.mood || 'calm', kid = p.age === 'child' || p.age === 'toddler', er = 8.6 * p.eye * (kid ? 1.16 : 1);
  const lx = clamp(o.look ? o.look[0] : 1, -1, 1) * 5, ly = clamp(o.look ? o.look[1] : 0, -1, 1) * 5, fx = 9 + lx * .5, sk = tint(p.skin);
  const shut = mood === 'asleep' || o.shut || mood === 'laugh', big = mood === 'shock' || mood === 'scared' ? 1.22 : 1, L = STYLE.lineCol || INK;
  for (const ex of [fx - 22, fx + 20]) {
    c.fillStyle = STYLE.grad ? shade(sk) : sk; c.beginPath(); c.ellipse(ex, 0, er * 1.4 + 3, er * 1.6 + 3, 0, 0, TAU); c.fill();
    if (shut) { curve(ex - 9, mood === 'laugh' ? 3 : 0, ex, mood === 'laugh' ? -8 : 7, ex + 9, mood === 'laugh' ? 3 : 0, L, 4); continue; }
    const px = ex + lx * .7, py = ly * .7 + 1;
    if (STYLE.eyes === 'dot') { c.fillStyle = L; c.beginPath(); c.ellipse(px, py, 4.8 * big, 6.4 * big, 0, 0, TAU); c.fill(); }
    if (STYLE.eyes === 'round' || STYLE.eyes === 'comic') {
      const r = er * (STYLE.eyes === 'round' ? 1.12 : 1) * big;
      c.fillStyle = '#fff'; c.beginPath(); c.ellipse(ex, 0, r, r * 1.12, 0, 0, TAU); c.fill(); c.lineWidth = STYLE.eyes === 'comic' ? 3.6 : 3; c.strokeStyle = L; c.stroke();
      c.fillStyle = L; c.beginPath(); c.arc(px, py, r * .55, 0, TAU); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 2.4, py - 2.6, r * .2, 0, TAU); c.fill();
    }
    if (STYLE.eyes === 'big') {
      const rx = er * 1.32 * big, ry = er * 1.62 * big;
      c.fillStyle = '#fff'; c.beginPath(); c.ellipse(ex, -2, rx, ry, 0, 0, TAU); c.fill(); c.lineWidth = 2.6; c.strokeStyle = inkOf(sk); c.stroke();
      c.fillStyle = '#5b3a2a'; c.beginPath(); c.ellipse(px, py, rx * .74, ry * .78, 0, 0, TAU); c.fill();
      c.fillStyle = '#24161c'; c.beginPath(); c.ellipse(px, py + 1, rx * .42, ry * .46, 0, 0, TAU); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 3, py - 5, rx * .26, 0, TAU); c.fill(); c.beginPath(); c.arc(px - 3, py + 5, rx * .12, 0, TAU); c.fill();
      curve(ex - rx - 1, -4, ex, -ry * 1.5 - 4, ex + rx + 1, -4, INK, 4.4);
    }
    if (STYLE.eyes === 'lid') {
      const w = er * 1.2, h = er * .92 * big, L2 = STYLE.lineCol || INK, lid = { sad: .1, cry: .25, tired: .2, angry: -.05 }[mood] ?? (mood === 'shock' || mood === 'scared' ? -.6 : -.15);
      const almond = () => { c.beginPath(); c.moveTo(ex - w, 0); c.quadraticCurveTo(ex, -h * 1.9, ex + w, 0); c.quadraticCurveTo(ex, h * 1.7, ex - w, 0); c.closePath(); };
      c.save(); almond(); c.fillStyle = '#fbf7ee'; c.fill(); c.clip();
      c.fillStyle = L2; c.beginPath(); c.arc(ex + 2 + lx * .9, py + 1, h * .5, 0, TAU); c.fill();
      c.fillStyle = STYLE.grad ? shade(sk) : sk; c.fillRect(ex - w - 2, -h * 2, w * 2 + 4, h * (2 + lid)); c.restore();
      almond(); c.lineWidth = 2.2; c.strokeStyle = L2; c.stroke();
      stroke([[ex - w - 1, h * lid + 1], [ex + w + 1, h * lid - 1]], L2, 3.6);
    }
    if (STYLE.eyes === 'real') {
      const w = er * 1.25, h = er * .66 * big, skd = dark(sk, .28);
      curve(ex - w + 1, -h * 1.6, ex, -h * 3.2, ex + w + 1, -h * 1.9, skd, 2.2);
      c.save(); c.beginPath(); c.moveTo(ex - w, 1); c.quadraticCurveTo(ex - 2, -h * 2.1, ex + w, -1); c.quadraticCurveTo(ex + 2, h * 1.5, ex - w, 1); c.closePath(); c.fillStyle = '#f4ede4'; c.fill(); c.clip();
      c.fillStyle = '#4a2e1c'; c.beginPath(); c.arc(px, py - 1.5, h * 1.15, 0, TAU); c.fill(); c.fillStyle = '#120a0c'; c.beginPath(); c.arc(px, py - 1.5, h * .55, 0, TAU); c.fill();
      c.fillStyle = 'rgba(40,20,20,.28)'; c.fillRect(ex - w - 2, -h * 2.4, w * 2 + 4, h * 1.3);
      c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 2, py - 4, 1.8, 0, TAU); c.fill(); c.restore();
      curve(ex - w - 1, 1, ex - 2, -h * 2.1 - 1, ex + w + 1, -1, '#1d1214', 3.6);
      curve(ex - w + 3, 3, ex + 2, h * 1.5 + 1, ex + w - 1, 1, skd, 1.6);
    }
    if (STYLE.eyes === 'almond') {
      const w = er * 1.35, h = er * .82 * big;
      c.save(); c.beginPath(); c.moveTo(ex - w, 1); c.quadraticCurveTo(ex, -h * 2, ex + w, -1); c.quadraticCurveTo(ex, h * 1.6, ex - w, 1); c.closePath(); c.fillStyle = '#fbf6ef'; c.fill(); c.clip();
      c.fillStyle = '#3d2618'; c.beginPath(); c.arc(px, py - 1, h * 1.05, 0, TAU); c.fill(); c.fillStyle = '#140c10'; c.beginPath(); c.arc(px, py - 1, h * .5, 0, TAU); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 2, py - 3.5, 1.9, 0, TAU); c.fill(); c.restore();
      curve(ex - w - 1, 1, ex, -h * 2 - 1, ex + w + 1, -1, STYLE.lineCol || INK, 3.4);
    }
  }
}
