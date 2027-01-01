// small toolkit on top of three.js: painted textures, outlined static sets, cameras
import * as T from 'three';
import { mergeGeometries, mergeVertices } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export { T };
export const INK = '#17121c', PI = Math.PI, sin = Math.sin, cos = Math.cos, abs = Math.abs;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
export const smooth = x => (x = clamp(x), x * x * (3 - 2 * x));
export const seg = (t, a, b) => smooth((t - a) / (b - a));
export const back = (t, a, b) => { const x = clamp((t - a) / (b - a)) - 1; return x <= -1 ? 0 : 1 + 2.6 * x * x * x + 1.6 * x * x; };
export const mix = (a, b, k) => Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], k)) : lerp(a, b, k);
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
/** key frames [[time, value(s)], ...] with soft easing */
export const K = (t, ks) => { if (t <= ks[0][0]) return ks[0][1]; for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) return mix(ks[i - 1][1], ks[i][1], smooth((t - ks[i - 1][0]) / (ks[i][0] - ks[i - 1][0]))); return ks[ks.length - 1][1]; };
const _c = new T.Color(), _d = new T.Color();
export const tone = (c, k) => { _c.set(c); _d.set(k > 0 ? '#ffffff' : '#120818'); _c.convertLinearToSRGB(); _d.convertLinearToSRGB(); _c.lerp(_d, abs(k)); return `rgb(${_c.r * 255 | 0},${_c.g * 255 | 0},${_c.b * 255 | 0})`; };
export const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

export function tex(w, h, fn, rep = true) {
  const c = cv(w, h), g = c.getContext('2d'); g.lineJoin = g.lineCap = 'round'; fn(g, w, h);
  const x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; x.anisotropy = 8;
  if (rep) x.wrapS = x.wrapT = T.RepeatWrapping;
  return x;
}
export function speck(g, w, h, n, seed = 1, a = .1, s = 3) { const r = rng(seed); for (let i = 0; i < n; i++) { g.fillStyle = r() < .5 ? `rgba(255,255,255,${a})` : `rgba(20,8,30,${a})`; g.beginPath(); g.ellipse(r() * w, r() * h, r() * s + .6, r() * s * .6 + .5, r() * 3, 0, 7); g.fill(); } }
export function wash(g, w, h, seed, a = .06) { const r = rng(seed); for (let i = 0; i < 26; i++) { const x = r() * w, y = r() * h, q = 40 + r() * 130; for (const ox of [-w, 0, w]) for (const oy of [-h, 0, h]) { const d = g.createRadialGradient(x + ox, y + oy, 0, x + ox, y + oy, q), c = i % 2 ? '255,255,255' : '25,8,40'; d.addColorStop(0, `rgba(${c},${a})`); d.addColorStop(1, `rgba(${c},0)`); g.fillStyle = d; g.fillRect(x + ox - q, y + oy - q, q * 2, q * 2); } } }

const mats = {};
export function mat(key, o) { if (mats[key]) return mats[key]; const { tile = 1, basic, ...q } = o; const m = new (basic ? T.MeshBasicMaterial : T.MeshLambertMaterial)(q); m.tile = tile; m.name = key; return mats[key] = m; }
/** plain colour with a little hand-painted wash */
export const paint = (c, e = 0) => mat('paint' + c + e, { map: tex(256, 256, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); wash(g, w, h, 3, .07); speck(g, w, h, 60, 4, .07); }), tile: 2, emissive: e ? c : '#000', emissiveIntensity: e });
export const glowm = c => mat('glow' + c, { color: c, basic: true, fog: false });
export const stone = (c, n = 4, tile = 2) => mat('stone' + c + n, { tile, map: tex(512, 512, (g, w) => {
  const r = rng(n * 7 + 1), rows = n * 2, H = w / rows; g.fillStyle = tone(c, -.35); g.fillRect(0, 0, w, w);
  for (let j = 0; j < rows; j++) { const W = w / n, o = j % 2 ? W / 2 : 0; for (let i = -1; i < n + 1; i++) { const x = i * W + o; const q = rng(((i + n) % n) * 31 + j * 7 + 5)(); const k = (q - .5) * .26;
    const d = g.createLinearGradient(0, j * H, 0, j * H + H); d.addColorStop(0, tone(c, k + .12)); d.addColorStop(1, tone(c, k - .08)); g.fillStyle = d; g.beginPath(); g.roundRect(x + 3, j * H + 3, W - 6, H - 6, 6); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.3)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x + 9, j * H + H - 12); g.lineTo(x + 9, j * H + 8); g.lineTo(x + W - 14, j * H + 8); g.stroke(); } }
  wash(g, w, w, 8, .05); speck(g, w, w, 260, 9, .12); }) });
export const planks = (c, n = 5, tile = 1.6, v = false) => mat('planks' + c + n + v, { tile, map: tex(512, 512, (g, w) => {
  if (v) { g.translate(w, 0); g.rotate(PI / 2); }
  const H = w / n; for (let j = 0; j < n; j++) { const r = rng(j * 13 + n), k = (r() - .5) * .22; const cut = r() * w; for (const [a, b, e] of [[0, cut, 0], [cut, w, .05]]) { g.fillStyle = tone(c, k + e); g.fillRect(a, j * H, b - a, H); }
    for (let i = 0; i < 9; i++) { const y = j * H + 5 + r() * (H - 10); g.strokeStyle = i % 3 ? `rgba(30,8,20,${.08 + r() * .16})` : 'rgba(255,240,210,.18)'; g.lineWidth = 1 + r() * 2.4; const x = r() * w, l = 60 + r() * 260; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + l / 2, y + (r() - .5) * 10, x + l, y); g.stroke(); }
    g.strokeStyle = 'rgba(255,240,210,.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, j * H + 5); g.lineTo(w, j * H + 5); g.stroke();
    g.strokeStyle = tone(c, -.72); g.lineWidth = 5; g.beginPath(); g.moveTo(0, j * H); g.lineTo(w, j * H); g.moveTo(cut, j * H); g.lineTo(cut, j * H + H); g.stroke(); } }) });
export const roof = c => mat('roof' + c, { tile: 2.4, map: tex(512, 512, (g, w) => { const n = 6, W = w / n, H = w / 8; g.fillStyle = tone(c, -.5); g.fillRect(0, 0, w, w);
  for (let j = 0; j < 8; j++) for (let i = -1; i <= n; i++) { const o = j % 2 ? W / 2 : 0, k = (rng(((i + n) % n) * 17 + j * 5 + 2)() - .5) * .3; const y = j * H; const d = g.createLinearGradient(0, y, 0, y + H); d.addColorStop(0, tone(c, k - .16)); d.addColorStop(1, tone(c, k + .16)); g.fillStyle = d; g.strokeStyle = tone(c, -.72); g.lineWidth = 4; g.beginPath(); g.moveTo(i * W + o + 2, y - 4); g.lineTo(i * W + o + 2, y + H * .6); g.quadraticCurveTo(i * W + o + W / 2, y + H * 1.2, i * W + o + W - 2, y + H * .6); g.lineTo(i * W + o + W - 2, y - 4); g.fill(); g.stroke(); } }) });
export const ground = (c, d, tile = 9, blades = 1500) => mat('ground' + c, { tile, map: tex(1024, 1024, (g, w) => { g.fillStyle = c; g.fillRect(0, 0, w, w); wash(g, w, w, 5, .1); const r = rng(6);
  for (let i = 0; i < blades; i++) { const x = r() * w, y = r() * w; g.strokeStyle = r() < .55 ? d : tone(c, .3); g.lineWidth = 2 + r() * 2; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 2, y - 8, x + (r() - .5) * 14, y - 10 - r() * 10); g.stroke(); } speck(g, w, w, 220, 7, .16, 6); }) });
export const checker = (a, b, tile = 2) => mat('check' + a + b, { tile, map: tex(512, 512, (g, w) => { for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { g.fillStyle = (i + j) % 2 ? a : b; g.fillRect(i * 256, j * 256, 256, 256); g.strokeStyle = 'rgba(255,255,255,.25)'; g.lineWidth = 4; g.strokeRect(i * 256 + 8, j * 256 + 8, 240, 240); g.strokeStyle = 'rgba(15,5,25,.75)'; g.lineWidth = 5; g.strokeRect(i * 256, j * 256, 256, 256); } wash(g, w, w, 4, .08);
  const r = rng(3); for (let i = 0; i < 14; i++) { g.strokeStyle = `rgba(255,255,255,.14)`; g.lineWidth = 2; let x = r() * w, y = r() * w; g.beginPath(); g.moveTo(x, y); for (let q = 0; q < 4; q++) g.lineTo(x += (r() - .3) * 60, y += (r() - .3) * 60); g.stroke(); } }) });

const outline = new T.MeshBasicMaterial({ color: '#1a121e', side: T.BackSide });
outline.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vec3 oN = normal;').replace('#include <project_vertex>', `#include <project_vertex>
  vec3 vN = normalize(normalMatrix * oN); mvPosition.xyz += vN * clamp(-mvPosition.z * .0021, .003, .06); gl_Position = projectionMatrix * mvPosition;`); };
function hull(geo) { let g = geo.index ? geo.toNonIndexed() : geo.clone(); for (const k of Object.keys(g.attributes)) if (k !== 'position') g.deleteAttribute(k); g = mergeVertices(g, 1e-4); g.computeVertexNormals(); return g.toNonIndexed(); }
function uvs(g, tile, kind) { const p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv; if (kind === 'keep') return; for (let i = 0; i < p.count; i++) { const x = abs(n.getX(i)), y = abs(n.getY(i)), z = abs(n.getZ(i)); if (kind) u.setXY(i, u.getX(i) * kind[0] / tile, u.getY(i) * kind[1] / tile); else if (y > x && y > z) u.setXY(i, p.getX(i) / tile, -p.getZ(i) / tile); else if (x > z) u.setXY(i, p.getZ(i) / tile, p.getY(i) / tile); else u.setXY(i, p.getX(i) / tile, p.getY(i) / tile); } }
/** collects static pieces and merges them: one mesh per material plus one outline */
export class Kit {
  constructor() { this.m = new Map(); this.h = []; }
  add(m, geo, x = 0, y = 0, z = 0, ry = 0, o = {}) {
    geo = geo.clone(); if (geo.attributes.uv) uvs(geo, m.tile || 1, o.uv);
    const M = new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(o.rx || 0, ry, o.rz || 0, 'YXZ')), new T.Vector3(1, 1, 1).multiplyScalar(o.s || 1));
    if (o.line !== 0) this.h.push(hull(geo).applyMatrix4(M));
    geo = (geo.index ? geo.toNonIndexed() : geo).applyMatrix4(M); for (const k of Object.keys(geo.attributes)) if (!['position', 'normal', 'uv'].includes(k)) geo.deleteAttribute(k);
    if (!this.m.has(m)) this.m.set(m, []); this.m.get(m).push(geo); return this;
  }
  box(m, w, h, d, x, y, z, ry, o) { return this.add(m, new T.BoxGeometry(w, h, d).translate(0, h / 2, 0), x, y, z, ry, o); }
  cyl(m, r0, r1, h, x, y, z, n = 20, o = {}) { return this.add(m, new T.CylinderGeometry(r1, r0, h, n).translate(0, h / 2, 0), x, y, z, 0, { uv: [Math.max(1, Math.round(PI * 2 * r0 / (m.tile || 1))) * (m.tile || 1), h], ...o }); }
  ball(m, r, x, y, z, o = {}) { return this.add(m, new T.SphereGeometry(r, 18, 12), x, y, z, 0, { uv: [r * 6, r * 3], ...o }); }
  floor(m, w, d, x = 0, y = 0, z = 0) { return this.add(m, new T.PlaneGeometry(w, d).rotateX(-PI / 2), x, y, z, 0, { line: 0 }); }
  lathe(m, pts, x, y, z, o = {}) { return this.add(m, new T.LatheGeometry(pts.map(p => new T.Vector2(...p)), 24), x, y, z, 0, { uv: [2, 2], ...o }); }
  done(shadow = true) { const g = new T.Group(); for (const [m, l] of this.m) { const q = new T.Mesh(mergeGeometries(l), m); q.castShadow = shadow && !m.isMeshBasicMaterial; q.receiveShadow = true; g.add(q); } if (this.h.length) g.add(new T.Mesh(mergeGeometries(this.h), outline)); return g; }
}
export const kit = f => { const k = new Kit(); f(k); return k.done(); };
/** flat picture in the world */
export function card(w, h, fn, px = 200, o = {}) { const { double = true, basic = true, blend, ...q } = o; const m = new (basic ? T.MeshBasicMaterial : T.MeshLambertMaterial)({ map: tex(Math.round(w * px), Math.round(h * px), (g, a, b) => { g.scale(px, px); fn(g, w, h); }, false), transparent: true, side: double ? T.DoubleSide : T.FrontSide, ...(blend ? { blending: T.AdditiveBlending, depthWrite: false, fog: false } : { alphaTest: .4 }), ...q }); if (q.emissive) m.emissiveMap = m.map; return new T.Mesh(new T.PlaneGeometry(w, h), m); }
let _g; export function halo(size, color, a = 1) { _g ||= tex(256, 256, g => { const d = g.createRadialGradient(128, 128, 0, 128, 128, 128); d.addColorStop(0, 'rgba(255,255,255,1)'); d.addColorStop(.25, 'rgba(255,255,255,.55)'); d.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = d; g.fillRect(0, 0, 256, 256); }, false); const s = new T.Sprite(new T.SpriteMaterial({ map: _g, color, opacity: a, blending: T.AdditiveBlending, depthWrite: false, fog: false })); s.scale.set(size, size, 1); return s; }

export function sky(sc, top, mid, low, clouds = 14, seed = 2, dark = 0) {
  const t = tex(2048, 1024, (g, w, h) => { const d = g.createLinearGradient(0, 0, 0, h * .55); d.addColorStop(0, top); d.addColorStop(.6, mid); d.addColorStop(1, low); g.fillStyle = d; g.fillRect(0, 0, w, h); const r = rng(seed);
    for (let i = 0; i < clouds; i++) { const x = r() * w, y = h * (.12 + r() * .32), k = .28 + r() * .42; for (const ox of [-w, 0, w]) { const q = rng(i + 50); for (let j = 0; j < 26; j++) { const a = q() * 2 - 1, X = x + ox + a * 150 * k, Y = y - (1 - a * a) * q() * 46 * k, R = (16 + q() * 34) * k; const e = g.createRadialGradient(X - R * .2, Y - R * .3, 0, X, Y, R); const c = dark ? '150,160,220' : '255,255,255'; e.addColorStop(0, `rgba(${c},${dark ? .22 : .62})`); e.addColorStop(.6, `rgba(${c},${dark ? .12 : .4})`); e.addColorStop(1, `rgba(${c},0)`); g.fillStyle = e; g.fillRect(X - R, Y - R, 2 * R, 2 * R); } } }
    if (dark) for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(255,255,255,${r()})`; g.beginPath(); g.arc(r() * w, r() * h * .5, 1 + r() * 1.8, 0, 7); g.fill(); } }, false);
  t.wrapS = T.RepeatWrapping; const m = new T.Mesh(new T.SphereGeometry(400, 32, 20), new T.MeshBasicMaterial({ map: t, side: T.BackSide, fog: false, depthWrite: false })); m.renderOrder = -10; sc.add(m); return m; }
/** ring of painted mountains */
export function ridge(sc, R, h, color, seed, snow = 0, y = 0) {
  const t = tex(2048, 512, (g, w, H) => { const r = rng(seed), n = 26, ps = []; for (let i = 0; i <= n * 2; i++) ps.push(i % 2 ? .25 + r() * .3 : .6 + r() * .4); ps[n * 2] = ps[0]; const X = i => i * w / (n * 2), Y = i => H - ps[i] * H * .94;
    const path = () => { g.beginPath(); g.moveTo(0, H); for (let i = 0; i <= n * 2; i++) { if (i) g.lineTo((X(i) + X(i - 1)) / 2 + 8, (Y(i) + Y(i - 1)) / 2 - 9); g.lineTo(X(i), Y(i)); } g.lineTo(w, H); g.closePath(); };
    path(); const d = g.createLinearGradient(0, 0, 0, H); d.addColorStop(0, tone(color, -.1)); d.addColorStop(1, tone(color, .32)); g.fillStyle = d; g.fill(); g.save(); g.clip();
    for (let i = 0; i <= n * 2; i += 2) { g.fillStyle = 'rgba(255,255,255,.16)'; g.beginPath(); g.moveTo(X(i), Y(i)); g.lineTo(X(i) - 60, H); g.lineTo(X(i) - 5, H); g.lineTo(X(i) + 12, Y(i) + 70); g.fill(); if (snow) { g.fillStyle = '#f6faff'; g.beginPath(); g.moveTo(X(i), Y(i) - 4); g.lineTo(X(i) - 40, Y(i) + 84); g.lineTo(X(i) - 17, Y(i) + 60); g.lineTo(X(i) - 4, Y(i) + 98); g.lineTo(X(i) + 13, Y(i) + 62); g.lineTo(X(i) + 40, Y(i) + 88); g.fill(); } } g.restore();
    path(); g.strokeStyle = tone(color, -.45); g.lineWidth = 4; g.stroke(); }, false);
  t.wrapS = T.RepeatWrapping; const m = new T.Mesh(new T.CylinderGeometry(R, R, h, 64, 1, true).translate(0, h / 2 + y, 0), new T.MeshBasicMaterial({ map: t, side: T.BackSide, transparent: true, alphaTest: .4, fog: false })); sc.add(m); return m; }
export function lights(sc, o) {
  const s = new T.DirectionalLight(o.sun || '#fff0d8', o.i ?? 3), p = o.at || [6, 12, 8], r = o.r || 9; s.position.set(...p); s.castShadow = true; s.shadow.mapSize.set(2048, 2048); Object.assign(s.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: .5, far: 160 }); s.shadow.bias = -.0006; s.shadow.normalBias = .03; s.shadow.radius = 3; sc.add(s, s.target);
  if (o.to) s.target.position.set(...o.to); sc.add(new T.HemisphereLight(o.up || '#cfe0ff', o.down || '#b08a70', o.h ?? 1.7)); return s; }
