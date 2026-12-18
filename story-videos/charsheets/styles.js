// styles.js - drawing styles for the story-video-maker engine.
// Load after draw.js + people.js (+ props.js). Call useStyle(STYLES[n]) once, before drawing.
// To use a style in a story project: copy this file's code into the project's extra.js and add `useStyle(STYLES[n]);`.
const STYLES = [
  { id: 1, name: 'নরম ক্লাসিক', note: 'এখনকার ভিডিওর স্টাইল: নরম রঙিন আউটলাইন', line: 1, eyes: null, head: 1, bg: '#f4ead8' },
  { id: 2, name: 'কমিক বোল্ড', note: 'মোটা কালো আউটলাইন, উজ্জ্বল রং', line: 1.7, lineCol: '#1b1720', eyes: 'comic', head: 1.05, bg: '#fff3c4', bright: .12 },
  { id: 3, name: 'ফ্ল্যাট মিনিমাল', note: 'কোনো আউটলাইন নেই, ছোট বিন্দু চোখ', line: 0, eyes: 'dot', head: 1, bg: '#e7eef0', mute: .18 },
  { id: 4, name: 'কিউট বড়-মাথা', note: 'বড় মাথা, বড় চকচকে চোখ', line: .8, eyes: 'big', head: 1.36, bg: '#fde4ec', bright: .06 },
  { id: 5, name: 'ড্রামা রিয়েলিস্টিক', note: 'লম্বা শরীর, ছোট মাথা, টানা চোখ', line: .6, lineCol: '#3b2a22', eyes: 'almond', head: .84, tall: 1.07, bg: '#e9e2d6', mute: .22 },
  { id: 6, name: 'পেস্টেল সফট', note: 'হালকা রং, হালকা আউটলাইন', line: .75, soft: true, eyes: null, head: 1.08, bg: '#eaf4ef', pastel: .32 },
  { id: 7, name: 'গ্রাম্য বোল্ড', note: 'গাঢ় বাদামি মোটা আউটলাইন, গোল চোখ', line: 1.35, lineCol: '#3a2418', eyes: 'round', head: 1.14, bg: '#f6e2c0', bright: .05 }
];
let STYLE = STYLES[0];
function useStyle(S) {
  STYLE = S;
  const _shape = shape, _limb = limb, _face = face;
  const edge = (fill, st) => S.lineCol || (S.soft && fill && fill[0] === '#' ? mix(inkOf(fill), '#ffffff', .35) : st);
  shape = function (fn, fill, lw = 4, st) { _shape(fn, tint(fill), lw * S.line, edge(tint(fill), st)); };
  limb = function (a, j, b, w, col) {
    col = tint(col);
    const go = (ww, cc) => { c.beginPath(); c.moveTo(...a); c.quadraticCurveTo(mixN(a[0], j[0], .95), mixN(a[1], j[1], .95), (j[0] + b[0]) / 2, (j[1] + b[1]) / 2); c.lineTo(...b); c.lineWidth = ww; c.strokeStyle = cc; c.lineJoin = c.lineCap = 'round'; c.stroke(); };
    if (S.line) go(w + 7 * S.line, S.lineCol || (S.soft ? mix(inkOf(col), '#ffffff', .35) : inkOf(col)));
    go(w, col);
  };
  for (const k in AGES) AGES[k].head *= S.head;
  if (S.eyes) face = function (p, o, t) { _face(p, o, t); eyes(p, o, t); };
}
// colour shift for the whole style
function tint(col) {
  if (!col || col[0] !== '#' || col.length < 7 || /^#f[a-f]f[a-f]f[a-f]$/i.test(col)) return col;
  if (STYLE.pastel && hex(col).reduce((a, b) => a + b) > 200) col = mix(col, '#ffffff', STYLE.pastel);
  if (STYLE.mute) col = mix(col, '#8c8378', STYLE.mute);
  if (STYLE.bright) { const [r, g, b] = hex(col), m = (r + g + b) / 3, k = 1 + STYLE.bright * 3; col = '#' + [r, g, b].map(v => Math.round(clamp(m + (v - m) * k, 0, 255)).toString(16).padStart(2, '0')).join(''); }
  return col;
}
// repaint the eyes in this style's way (the engine's eyes are covered with skin first)
function eyes(p, o, t) {
  const mood = o.mood || 'calm', kid = p.age === 'child' || p.age === 'toddler', er = 8.6 * p.eye * (kid ? 1.16 : 1);
  const lx = clamp(o.look ? o.look[0] : 1, -1, 1) * 5, ly = clamp(o.look ? o.look[1] : 0, -1, 1) * 5, fx = 9 + lx * .5, sk = tint(p.skin);
  const shut = mood === 'asleep' || o.shut || mood === 'laugh', big = mood === 'shock' || mood === 'scared' ? 1.22 : 1, L = STYLE.lineCol || INK;
  for (const ex of [fx - 22, fx + 20]) {
    c.fillStyle = sk; c.beginPath(); c.ellipse(ex, 0, er * 1.4 + 3, er * 1.6 + 3, 0, 0, TAU); c.fill();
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
    if (STYLE.eyes === 'almond') {
      const w = er * 1.35, h = er * .82 * big;
      c.save(); c.beginPath(); c.moveTo(ex - w, 1); c.quadraticCurveTo(ex, -h * 2, ex + w, -1); c.quadraticCurveTo(ex, h * 1.6, ex - w, 1); c.closePath(); c.fillStyle = '#fbf6ef'; c.fill(); c.clip();
      c.fillStyle = '#3d2618'; c.beginPath(); c.arc(px, py - 1, h * 1.05, 0, TAU); c.fill(); c.fillStyle = '#140c10'; c.beginPath(); c.arc(px, py - 1, h * .5, 0, TAU); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 2, py - 3.5, 1.9, 0, TAU); c.fill(); c.restore();
      curve(ex - w - 1, 1, ex, -h * 2 - 1, ex + w + 1, -1, STYLE.lineCol || INK, 3.4);
    }
  }
}
