// cover picture 2160 x 3840: the farmer alone in the empty middle, forest all round; the heart is not given away
import { T, INK, PI, sin, cos, rng, cv } from './core.js';
import { CAST, Actor, line } from './people.js';
import { SETS } from './sets.js';
import { SHOTS } from './shots.js';
import { spade } from './props.js';
const W = 2160, H = 3840; SHOTS.length;
window.thumb = () => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(50, W / H, .1, 900); SETS.wood(S); S.bloom(null); S.fog.near = 120; S.fog.far = 400;
  cam.position.set(0, 9.4, 14.6); cam.lookAt(0, 2.5, -2);
  const A = new Actor(CAST.win, 6); A.draw({ t: 1.3, f: .1, look: [0, 0], mouth: 'flat', raise: 1, lid: 0, brow: -.3, L: [-84, -172], oL: 1, R: [64, -116], iR: spade(.08) }); const m = A.mesh(); m.position.set(0, 0, 4.6); m.scale.setScalar(3.1); m.rotation.x = -.42; S.add(m);
  R.render(S, cam); const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.36) brightness(1.08) contrast(1.03)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round';
  const word = (s, y, w, col) => { q.font = '400px "Archivo Black"'; const px = 400 * w / q.measureText(s).width; q.font = `${px}px "Archivo Black"`; q.lineWidth = 118; q.strokeStyle = INK; q.strokeText(s, W / 2, y); q.lineWidth = 54; q.strokeStyle = '#ffffff'; q.strokeText(s, W / 2, y); q.fillStyle = col; q.fillText(s, W / 2, y); };
  word('WHY', 500, 1130, '#ff3a2a'); word('EMPTY?', 1010, 1860, '#ffd400');
  return o.toDataURL('image/png').slice(22); };
