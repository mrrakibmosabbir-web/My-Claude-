// 4K cover picture (2160 x 3840): the empty-eyed driver, the endless straight road, and the brain leaving
import { T, INK, PI, sin, cos, lerp, cv } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS } from './sets.js';
import './shots.js';
import { road, lineX, truck, brain } from './things.js';
const W = 2160, H = 3840;
window.thumb = (words) => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = true;
  const S = new T.Scene(); SETS.land(S); S.fog.near = 90; S.add(road(lineX(-.1), 16, -170, 6.4)); S.children.at(-1).show(1);
  const tk = truck('#ff3a2a'); tk.set({ x: -1.55, z: -2.6, ry: .16, roll: .03 }); tk.scale.setScalar(1.15); S.add(tk); tk.updateMatrixWorld(true);
  const A = new Actor(CAST.drv, 6); A.draw({ t: 1.3, f: 0, lid: 0, raise: 1, pupil: .5, look: [0, 0], brow: .9, mouth: 'open', L: [-42, -118], R: [42, -118] });
  const p = tk.b.localToWorld(new T.Vector3(0, .52, 2.45)), a = A.mesh(); a.position.copy(p); a.scale.setScalar(1.62); a.castShadow = false; S.add(a); R.localClippingEnabled = true; A.m.clippingPlanes = [new T.Plane(new T.Vector3(0, 1, 0), -tk.b.localToWorld(new T.Vector3(0, 1.75, 2.45)).y)];
  const c = cv(2.4 * 620, 2.4 * 620), g = c.getContext('2d'); g.scale(620, 620); g.translate(1.2, 2.16); brain(g, .4, { walk: 2.55, bag: 1, hat: 1, f: .55, L: [-.78, -.42], R: [.6, .02] });
  const x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; const b = new T.Mesh(new T.PlaneGeometry(2.4, 2.4), new T.MeshBasicMaterial({ map: x, transparent: true, alphaTest: .3 })); b.castShadow = true; b.position.set(.5, .96, 3.3); b.scale.setScalar(.93); S.add(b);
  const sh = new T.Mesh(new T.CircleGeometry(.62, 48).rotateX(-PI / 2), new T.MeshBasicMaterial({ color: '#2a2440', transparent: true, opacity: .38, depthWrite: false })); sh.scale.z = .32; sh.position.set(.55, .06, 3.28); S.add(sh);
  const cam = new T.PerspectiveCamera(52, W / H, .1, 900); cam.position.set(.35, 2.7, 9.3); cam.lookAt(-.05, 2.35, 0); cam.rotateZ(-.025); for (const m of [a, b]) m.rotation.y = Math.atan2(cam.position.x - m.position.x, cam.position.z - m.position.z);
  R.render(S, cam);
  const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.28) brightness(1.15) contrast(1.04)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  // the hook
  q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; q.save(); q.translate(W / 2, 800); q.rotate(-.045);
  words.forEach(([w, y, max, col]) => { q.font = '600px "Archivo Black"'; const k = max / q.measureText(w).width; q.save(); q.translate(0, y); q.scale(k, k); q.strokeStyle = INK; q.lineWidth = 120 / k; q.shadowColor = 'rgba(10,0,20,.55)'; q.shadowBlur = 50; q.shadowOffsetY = 36; q.strokeText(w, 0, 0); q.shadowColor = 'transparent'; const l = q.createLinearGradient(0, -230, 0, 230); l.addColorStop(0, col[0]); l.addColorStop(1, col[1]); q.fillStyle = l; q.fillText(w, 0, 0); q.restore(); });
  q.restore(); return o.toDataURL('image/png').slice(22);
};
