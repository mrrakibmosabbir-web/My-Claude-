// the hedgehog, the tanks and the effects of this film
import { T, INK, PI, sin, cos, abs, clamp, lerp, rng, tone, card, kit, paint, planks, halo } from './core.js';
import { star, poly, line, dot, shape } from './people.js';
const V = (x, y, z) => new T.Vector3(x, y, z), RUST = '#b4623f';
export const steel = () => planks(RUST, 3, 1.1, true);
// ------------------------------------------------ hedgehog: three angle beams at right angles, standing on three ends
export const LB = 2.3, CY = LB / 2 / Math.sqrt(3) + .05;
const D = [0, 1, 2].map(i => V(Math.sqrt(2 / 3) * cos(i * 2 * PI / 3 + .5), 1 / Math.sqrt(3), Math.sqrt(2 / 3) * sin(i * 2 * PI / 3 + .5)));
const Q = i => { const y = D[i], x = D[(i + 1) % 3], z = x.clone().cross(y); return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x, y, z)); };
function beam(k, i, x = 0, y = 0, z = 0, s = 1, turn = 0) {
  const q = Q(i), r = new T.Quaternion().setFromAxisAngle(V(0, 1, 0), turn), o = [.1, .1];
  for (const g of [new T.BoxGeometry(.23, LB, .045).translate(o[0], 0, 0), new T.BoxGeometry(.045, LB, .23).translate(0, 0, o[1])]) k.add(steel(), g.applyQuaternion(q).applyQuaternion(r).scale(s, s, s), x, y, z);
  for (const a of [-.34, -.2, .2, .34]) k.add(paint('#ffcf6a'), new T.SphereGeometry(.035, 8, 6).translate(.12, a, .03).applyQuaternion(q).applyQuaternion(r).scale(s, s, s), x, y, z, 0, { line: 0 });
}
/** static hedgehog inside a kit */
export const hogK = (k, x, z, turn = 0, s = 1) => { for (let i = 0; i < 3; i++) beam(k, i, x, CY * s, z, s, turn); };
/** movable hedgehog: g.core turns around the middle, g.beams[i].slide(metres) moves a beam along its own axis */
export function hog() { const g = new T.Group(), c = g.core = new T.Group(); c.position.y = CY; g.add(c); g.beams = [0, 1, 2].map(i => { const b = kit(k => beam(k, i)); b.slide = d => b.position.copy(D[i]).multiplyScalar(d); c.add(b); return b; });
  g.reset = () => { c.rotation.set(0, 0, 0); c.position.set(0, CY, 0); g.beams.forEach(b => { b.slide(0); b.rotation.set(0, 0, 0); b.visible = true; }); g.rotation.set(0, 0, 0); g.scale.setScalar(1); return g; }; return g; }
// ------------------------------------------------ tanks (front = +z, origin on the ground in the middle)
const prof = (pts, w) => { const s = new T.Shape(); pts.forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); s.closePath(); return new T.ExtrudeGeometry(s, { depth: w, bevelEnabled: false }).translate(0, 0, -w / 2).rotateY(-PI / 2); };
const H = 1.5, R = .46, PER = 4 * H + 2 * PI * R, NP = 30;
export function tank(us = 0) {
  const col = us ? '#8a9a4e' : '#8b96a4', m = paint(col), dk = paint(tone(col, -.32)), lt = paint(tone(col, .22)), blk = paint('#3b3642'), g = new T.Group(), b = g.body = new T.Group(), inn = new T.Group(); b.position.z = -1.6; inn.position.z = 1.6; b.add(inn); g.add(b); g.inn = inn;
  inn.add(kit(k => {
    k.add(dk, prof([[-1.9, .42], [-2, 1], [2, 1], [2.08, .78], [1.8, .42]], 1.62)); k.add(paint(tone(col, .5)), prof([[-1.7, .4], [-1.7, .44], [1.7, .44], [1.7, .4]], 1.5));
    k.add(m, us ? prof([[-2.05, 1], [-2.05, 1.42], [-1, 1.56], [.72, 1.56], [2.05, 1]], 2.56) : prof([[-2.05, 1], [-2.05, 1.38], [-.8, 1.52], [.86, 1.52], [1, 1.2], [1.98, 1.1], [2.05, 1]], 2.56));
    for (const s of [-1, 1]) { k.box(lt, .5, .07, 4.5, s * 1.05, .98, 0); k.box(blk, .3, .5, 3.2, s * 1.05, .25, 0); k.ball(paint('#ffe9a0', .7), .13, s * .92, us ? 1.36 : 1.32, us ? 1.35 : 1.62); k.cyl(blk, .09, .09, .6, s * .8, 1.05, -2.15, 10); }
    k.box(planks('#a8703c', 3, .6), .3, .22, 1.3, 1.08, 1.42, -.9); k.box(planks('#a8703c', 3, .6), .34, .26, .9, -1.06, 1.42, -1.1); k.box(blk, .5, .16, .06, -.42, us ? 1.32 : 1.28, us ? 1.32 : .98); // driver's slit, boxes
    for (let i = 0; i < 6; i++) k.ball(lt, .04, -1 + i * .4, 1.08, us ? 1.96 : 2.02, { line: 0 });
  }));
  const tu = g.turret = new T.Group(); tu.position.set(0, 1.54, -.15); inn.add(tu);
  tu.add(kit(k => { if (us) k.lathe(m, [[1.0, 0], [.98, .34], [.74, .6], [.001, .66]], 0, 0, 0); else k.add(m, new T.CylinderGeometry(.74, 1.0, .6, 6).rotateY(PI / 6).translate(0, .3, 0));
    k.box(dk, .62, .42, .4, 0, .1, .82); k.add(m, new T.CylinderGeometry(.085, .1, us ? 1.9 : 1.35, 12).rotateX(PI / 2), 0, .32, us ? 1.85 : 1.6); k.add(dk, new T.CylinderGeometry(.13, .13, .2, 12).rotateX(PI / 2), 0, .32, us ? 2.75 : 2.22);
    k.cyl(dk, .44, .42, .14, 0, .58, -.1, 16); k.add(lt, new T.CylinderGeometry(.42, .42, .07, 16).rotateX(PI / 2 - .3), 0, .95, -.55); }));
  if (us) for (const [x, y, z, ry, rx] of [[0, 1.3, 1.44, 0, -1.17], [1.29, 1.27, .2, PI / 2, 0], [-1.29, 1.27, .2, -PI / 2, 0]]) { const s = card(.5, .5, q => star(q, .25, .27, .23, '#ffffff', .02), 200); s.position.set(x, y, z); s.rotation.set(rx, ry, 0, 'YXZ'); if (!ry) { s.position.set(.45, 1.36, 1.27); s.rotation.x = -1.165; } else s.scale.setScalar(.62); inn.add(s); }
  const wk = kit(k => { k.add(dk, new T.CylinderGeometry(.33, .33, .16, 18).rotateZ(PI / 2)); k.add(lt, new T.CylinderGeometry(.13, .13, .2, 12).rotateZ(PI / 2)); for (let i = 0; i < 5; i++) k.add(lt, new T.SphereGeometry(.04, 8, 6).translate(0, .23 * cos(i * 1.257), .23 * sin(i * 1.257)), .09, 0, 0, 0, { line: 0 }); for (let i = 0; i < 5; i++) k.add(lt, new T.SphereGeometry(.04, 8, 6).translate(0, .23 * cos(i * 1.257), .23 * sin(i * 1.257)), -.09, 0, 0, 0, { line: 0 }); });
  g.wheels = []; for (const s of [-1, 1]) for (let i = 0; i < 5; i++) { const w = wk.clone(); w.position.set(s * 1.24, i % 4 ? .43 : .5, -1.5 + i * .75); inn.add(w); g.wheels.push(w); }
  const pg = new T.BoxGeometry(.5, .085, PER / NP * .82), pm = new T.MeshLambertMaterial({ color: '#5a5464' }), P = g.pads = new T.InstancedMesh(pg, pm, NP * 2), M = new T.Matrix4(), E = new T.Euler(), q = new T.Quaternion(); P.castShadow = P.receiveShadow = true; P.frustumCulled = false; inn.add(P);
  g.roll = d => { g.wheels.forEach(w => w.rotation.x = d / .4); for (let i = 0; i < NP; i++) { let s = ((i * PER / NP + d) % PER + PER) % PER, y, z, a; if (s < 2 * H) { z = H - s; y = -R; a = 0; } else if (s < 2 * H + PI * R) { const u = (s - 2 * H) / R; z = -H - R * sin(u); y = -R * cos(u); a = u; } else if (s < 4 * H + PI * R) { z = -H + s - 2 * H - PI * R; y = R; a = 0; } else { const u = (s - 4 * H - PI * R) / R; z = H + R * sin(u); y = R * cos(u); a = u; } q.setFromEuler(E.set(a, 0, 0)); for (const j of [0, 1]) P.setMatrixAt(i + j * NP, M.compose(V(j ? 1.06 : -1.06, .5 + y, z), q, V(1, 1, 1))); } P.instanceMatrix.needsUpdate = true; };
  if (us) { // cutter: prongs made of the same rusty beams
    const te = g.teeth = new T.Group(); te.position.set(0, .62, 2.05); inn.add(te); te.add(g.bar = kit(k => { k.box(steel(), 2.5, .2, .16, 0, -.08, .02); for (const x of [-.7, .7]) k.box(steel(), .16, .16, .4, x, -.06, -.2); }));
    g.tooth = [-1.05, -.52, 0, .52, 1.05].map((x, i) => { const p = kit(k => { const s = new T.Shape(); s.moveTo(0, -.19); s.lineTo(0, .19); s.lineTo(.62, .15); s.lineTo(1.05, -.02); s.lineTo(.6, -.15); k.add(steel(), new T.ExtrudeGeometry(s, { depth: .17, bevelEnabled: false }).translate(0, 0, -.085).rotateY(-PI / 2)); k.add(paint('#ffcf6a'), new T.SphereGeometry(.05, 8, 6), 0, .08, .12, 0, { line: 0 }); }); p.position.set(x, .02, .08); p.rotation.x = -.12; te.add(p); return p; });
  }
  /** place it: x, z, ry = heading, d = driven metres (turns wheels and tracks), pitch = nose up in radians, y */
  g.set = (o = {}) => { g.position.set(o.x || 0, o.y || 0, o.z || 0); g.rotation.set(0, o.ry || 0, 0); b.rotation.x = -(o.pitch || 0); b.rotation.z = o.lean || 0; tu.rotation.y = o.aim || 0; g.roll(o.d || 0); if (g.teeth) { const n = o.teeth ?? 5; g.teeth.visible = n > 0; g.tooth.forEach((p, i) => { const u = clamp(n - i); p.visible = u > 0; p.scale.setScalar(Math.max(.01, u)); }); } g.updateMatrixWorld(true); return g; };
  return g;
}
/** crew member standing in the open hatch */
export const crew = (F, tk, name, key, pose, up = 0) => { const p = tk.turret.localToWorld(V(0, .02 + up, -.1)); return F.actor(name, key, p.x, p.y, p.z, pose); };
// ------------------------------------------------ effects
export const dust = (F, key, t, x, y, z, n = 7, k = 1, col = '#d8b888', op = .7) => { for (let i = 0; i < n; i++) { const r = rng(i * 7 + 3), u = (t * (.7 + r() * .5) + r()) % 1, h = F.prop('du' + key + i, () => { const q = halo(1, col, .5); q.material.blending = T.NormalBlending; return q; }); h.position.set(x + (r() - .5) * k * (1 + u), y + u * .9 * k, z + (r() - .5) * k); h.scale.setScalar((.35 + u * 1.2) * k); h.material.opacity = op * (1 - u); } };
export const sparks = (F, key, t, x, y, z, n = 16, k = 1, col = '#ffd050') => { for (let i = 0; i < n; i++) { const r = rng(i * 11 + 1), sp = 2 + r() * 1.5, c = t * sp + r(), u = c % 1, q = rng(i * 31 + Math.floor(c) * 7), a = q() * PI * 2, v = (.4 + q() * .9) * k, h = F.prop('sp' + key + i, () => halo(1, i % 3 ? col : '#ffffff', 1)); h.position.set(x + cos(a) * v * u, y + (.9 * q() + .3) * k * u - 1.2 * k * u * u, z + abs(sin(a)) * v * u + .1); h.scale.setScalar(.17 * k * (1 - u * .7)); h.material.opacity = 1 - u * u; } const g = F.prop('sg' + key, () => halo(1, '#bfe8ff', 1)); g.position.set(x, y, z + .12); g.scale.setScalar(k * (.7 + .35 * abs(sin(t * 47)))); };
/** things thrown out of one point at time 0 */
export const burst = (F, key, u, x, y, z, n, make, k = 1) => { for (let i = 0; i < n; i++) { const r = rng(i * 13 + 5), p = F.prop('bu' + key + i, () => make(i)); p.visible = u > 0 && u < 3; const a = (r() - .5) * PI * 1.1, v = (2 + r() * 4) * k, up = (2.5 + r() * 4.5) * k; p.position.set(x + (r() - .5) * 1.6 + sin(a) * v * u, Math.max(.05, y + r() * 1.2 + up * u - 5.5 * u * u), z + cos(a) * v * u); p.rotation.set(u * 5 * r() + i, u * 6 * r(), u * 4); } };
export const cross = () => card(1.2, 1.2, g => { for (const [w, c] of [[.34, INK], [.23, '#ff3a2c']]) { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(.25, .25); g.lineTo(.95, .95); g.moveTo(.95, .25); g.lineTo(.25, .95); g.stroke(); } }, 260);
export const bigQ = (c = '#ffd23a') => card(1.3, 1.7, g => { g.font = '1.6px Archivo Black'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = INK; g.lineWidth = .2; g.strokeText('?', .65, .9); g.fillStyle = c; g.fillText('?', .65, .9); }, 240);
export const target = () => card(1, 1, g => { [[.47, '#ff3a2c'], [.33, '#fff'], [.19, '#ff3a2c']].forEach(([r, c]) => dot(g, .5, .5, r, c, .03)); }, 240);
/** the animal: walks, then rolls up (u 0-1) */
export const animal = (F, t, x, y, z, u, s = 1) => { const d = F.flat('igel', 1.4, 1, 260); d.draw(g => { g.translate(.7, .92); g.scale(.0085, .0085); g.lineJoin = g.lineCap = 'round'; const b = 2 * sin(t * 9) * (1 - u), sp = 8 + 9 * u, pts = []; for (let i = 0; i < 30; i++) { const a = PI * (1 + i / 29) * 1.0, r = i % 2 ? 1 : 1 + sp / 44; pts.push([-6 + 48 * cos(a) * r, -14 + b + 44 * sin(a) * r]); }
  for (const q of [-22, 14]) poly(g, [[q - 7 + 5 * sin(t * 18 + q), 0], [q + 7 + 5 * sin(t * 18 + q), 0], [q + 5, -14], [q - 5, -14]], '#8a5a3c', 3); shape(g, [[20, -34 + b], [44, -26 + b], [66 - 12 * u, -12 + b], [48, -3 + b], [-40, -3 + b], [-40, -20 + b]], '#ffd9ae', 4); poly(g, pts, '#7a4a34', 4.5); for (let i = 0; i < 14; i++) { const r = rng(i + 2), a = PI * (1.1 + r() * .8), v = 14 + r() * 24; line(g, [[-6 + v * cos(a), -16 + b + v * sin(a)], [-6 + (v + 9) * cos(a), -16 + b + (v + 9) * sin(a)]], '#e0a878', 3.4); }
  dot(g, 66 - 12 * u, -12 + b, 5.5, INK); if (u > .5) line(g, [[37, -20 + b], [46, -20 + b]], INK, 3.4); else { dot(g, 42, -21 + b, 5, INK); dot(g, 43.6, -23 + b, 1.7, '#fff'); } line(g, [[44, -7 + b], [51, -8 + b]], INK, 2.6); dot(g, 24, -36 + b, 7, '#e8a87c', 3); }); d.m.position.set(x, y + .42 * s, z); d.m.scale.setScalar(s); return d.m; };
export const shake = (c, t, t0, a, f = 6) => { if (t > t0) { const e = a * Math.exp(-(t - t0) * f); c[0][0] += e * sin(t * 71); c[0][1] += e * cos(t * 63); c[1][1] += e * .5 * sin(t * 57); } return c; };
