import { T, INK, PI, clamp, lerp, cv } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS } from './sets.js';
import { SHOTS } from './shots.js';
import timing from '../../timing.json';
const W = 1080, H = 1920; let R, out, og, small, sg; const scenes = {};
function init() { R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; out = cv(W, H); og = out.getContext('2d'); small = cv(135, 240); sg = small.getContext('2d'); }
const camera = new T.PerspectiveCamera(50, W / H, .1, 900);
function scene(s) { if (scenes[s.loc]) return scenes[s.loc]; if (!SETS[s.loc]) throw Error('no set called ' + s.loc); const q = new T.Scene(); SETS[s.loc](q); q.fog ||= new T.Fog('#dfe8f4', 60, 300); q.key = q.children.find(c => c.isDirectionalLight); q.key0 = [q.key.position.clone(), q.key.color.clone(), q.key.intensity]; q.hemi = q.children.find(c => c.isHemisphereLight); q.hemi0 = [q.hemi.color.clone(), q.hemi.intensity]; q.fog0 = q.fog.color.clone(); q.bg0 = q.background?.isColor && q.background.clone(); q.pool = {}; return scenes[s.loc] = q; }
class Frame { constructor(S, t) { this.S = S; this.t = t; this.flash = 0; this.shade = 0; this.faces = []; }
  prop(k, f) { const p = this.S.pool; if (!p[k]) { p[k] = f(); this.S.add(p[k]); } p[k].visible = true; return p[k]; }
  drawn(k) { return this.done?.has(k); }
  actor(name, key, x, y, z, pose, k = 1) { const p = this.S.pool, id = 'A' + name + key; const a = p[id] ||= Object.assign(new Actor(CAST[name]), { ms: [] }); this.done ||= new Set(); if (!this.done.has(id)) { a.n = 0; this.done.add(id); if (pose) a.draw({ t: this.t, ...pose }); } const m = a.ms[a.n] ||= (() => { const m = a.mesh(); this.S.add(m); return m; })(); a.n++; m.visible = true; m.userData.roll = 0; m.position.set(x, y, z); m.scale.setScalar(k); this.faces.push(m); return m; }
  flat(key, w, h, px) { const p = this.S.pool, id = 'F' + key; if (!p[id]) { const c = cv(w * px, h * px), g = c.getContext('2d'), x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: x, transparent: true, alphaTest: .3, side: T.DoubleSide })); this.S.add(m); p[id] = { m, isFlat: 1, draw(f) { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.scale(px, px); g.save(); f(g); g.restore(); x.needsUpdate = true; } }; } p[id].m.visible = true; return p[id]; } }
function hideAll(S) { for (const k in S.pool) { const p = S.pool[k]; if (p.ms) p.ms.forEach(m => m.visible = false); else if (p.isFlat) p.m.visible = false; else p.visible = false; } }
const chunks = timing.shots.map(s => { const o = []; for (const w of s.words) { const l = o[o.length - 1]; if (l && !/[.,?!;:।]$/.test(l.t) && (l.t + ' ' + w[0]).length <= 11) { l.t += ' ' + w[0]; l.b = w[2]; } else o.push({ t: w[0], a: w[1], b: w[2] }); } return o; }).flat(); chunks.forEach((c, i) => c.e = chunks[i + 1] && chunks[i + 1].a - c.b < .5 ? chunks[i + 1].a : c.b + .25);
if (SHOTS.length !== timing.shots.length) throw Error(`shots.js has ${SHOTS.length} scenes, the narration has ${timing.shots.length}`);
function render(time) {
  let i = timing.shots.findIndex(s => time < s.start + s.length - 1e-4); if (i < 0) i = SHOTS.length - 1; const sh = SHOTS[i], ti = timing.shots[i], t = time - ti.start, d = ti.length, S = scene(sh);
  const w = (q, nth = 1, end = false) => { const f = x => x.toLowerCase().replace(/[^\p{L}\p{N}\p{M}]/gu, ''); const x = ti.words.filter(x => f(x[0]) === f(q))[nth - 1]; if (!x) throw Error(`shot ${i + 1}: no word "${q}" in "${ti.text}"`); return x[end ? 2 : 1] - ti.start; };
  hideAll(S); S.key.position.copy(S.key0[0]); S.key.color.copy(S.key0[1]); S.key.intensity = S.key0[2]; S.hemi.color.copy(S.hemi0[0]); S.hemi.intensity = S.hemi0[1]; S.fog.color.copy(S.fog0); if (S.bg0) S.background.copy(S.bg0); S.night = 0;
  S.reset?.(sh); // a set can put its movable parts back here
  const F = new Frame(S, time); const [p, q, fov, roll] = sh.act(F, S, t, d, w);
  if (S.night) { S.key.color.set('#a8b8ff'); S.key.intensity = 2.2; S.hemi.color.set('#b8b8f0'); S.hemi.intensity = 1.6; S.background?.isColor && S.background.set('#2a3478'); }
  let yaw = 0, blur = 0; if (sh.cut === 'whip' && t < .16) { const u = 1 - t / .16; yaw = .5 * u * u * (i % 2 ? 1 : -1); blur = u; } const nx = SHOTS[i + 1]; if (nx?.cut === 'whip' && d - t < .1) { const u = 1 - (d - t) / .1; yaw = -.4 * u * u * ((i + 1) % 2 ? 1 : -1); blur = u; }
  camera.fov = fov; camera.updateProjectionMatrix(); camera.position.set(...p); camera.up.set(0, 1, 0); camera.lookAt(...q); camera.rotateZ(roll); camera.rotateOnWorldAxis(new T.Vector3(0, 1, 0), yaw);
  const pitch = Math.atan2(q[1] - p[1], Math.hypot(q[0] - p[0], q[2] - p[2])); for (const m of F.faces) { m.rotation.set(0, 0, 0); m.rotation.order = 'YXZ'; m.rotation.y = Math.atan2(p[0] - m.position.x, p[2] - m.position.z); m.rotation.x = clamp(pitch * .55, -.35, .1); m.rotation.z = m.userData.roll; m.material.color.set(S.night ? '#e4e4ff' : '#ffffff'); }
  R.render(S, camera); const g = og, c = R.domElement; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'saturate(1.14) brightness(1.07)'; g.drawImage(c, 0, 0); g.filter = 'none';
  if (blur > .05) for (let j = 1; j < 9; j++) { g.globalAlpha = 1 / (j + 1); g.drawImage(c, (j % 2 ? 1 : -1) * Math.ceil(j / 2) * 26 * blur, 0); } g.globalAlpha = 1;
  // bloom, colour and vignette
  sg.globalCompositeOperation = 'source-over'; sg.filter = 'blur(3px) contrast(1.6) brightness(.72)'; sg.drawImage(out, 0, 0, 135, 240); sg.filter = 'none'; sg.globalCompositeOperation = 'multiply'; sg.drawImage(small, 0, 0); g.globalCompositeOperation = 'screen'; g.globalAlpha = .2; g.imageSmoothingQuality = 'high'; g.drawImage(small, 0, 0, W, H); g.globalAlpha = 1;
  g.globalCompositeOperation = 'multiply'; const v = g.createRadialGradient(W / 2, H * .44, 620, W / 2, H * .46, 1240); v.addColorStop(0, '#ffffff'); v.addColorStop(1, '#a898c4'); g.fillStyle = v; g.fillRect(0, 0, W, H); if (F.shade) { g.fillStyle = `rgba(90,30,90,${F.shade})`; g.fillRect(0, 0, W, H); } g.globalCompositeOperation = 'source-over';
  const fl = Math.max(F.flash, sh.cut === 'flash' && t < .14 ? .85 * (1 - t / .14) : 0); if (fl > 0) { g.fillStyle = `rgba(255,250,232,${clamp(fl)})`; g.fillRect(0, 0, W, H); }
  if (F.over) { g.save(); F.over(g, W, H); g.restore(); }
  const s = chunks.find(s => time >= s.a - .03 && time < s.e - .03); if (s) { const u = clamp((time - s.a + .03) / .11), k = .72 + .28 * (1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2)); g.save(); g.translate(W / 2, 1375); g.scale(k, k); g.font = '78px "Archivo Black"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 14; g.shadowOffsetY = 7; g.strokeStyle = '#0c0810'; g.lineWidth = 25; const tw = Math.min(1, 980 / g.measureText(s.t).width); g.scale(tw, tw); g.strokeText(s.t, 0, 0); g.shadowColor = 'transparent'; g.fillStyle = '#fff'; g.fillText(s.t, 0, 0); g.restore(); }
}
window.film = { init, render, jpg: (t, q = .95) => { render(t); return out.toDataURL('image/jpeg', q).slice(23); }, length: timing.length, shots: timing.shots.map(s => [s.start, s.length]) };
