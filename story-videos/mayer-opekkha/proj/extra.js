// extra.js - drawings made only for this story

// a folded saree: deep red with a gold border
PROPS.saree = (o) => {
  const k = o.col || '#c0394f', g = '#f2c14e';
  box(-90, -70, 180, 70, 10, dark(k, .12));
  box(-96, -96, 192, 56, 10, k);
  box(-96, -58, 192, 12, 4, g, 2.4);
  box(-90, -120, 180, 44, 10, light(k, .08));
  box(-90, -86, 180, 10, 4, g, 2.4);
  for (let i = 0; i < 6; i++) oval(-66 + i * 26, -104, 4, 4, g, 0);
};
// a folded white panjabi with a collar and buttons
PROPS.panjabi = (o) => {
  const k = o.col || '#f7f3ea';
  box(-96, -86, 192, 86, 10, dark(k, .06));
  box(-100, -120, 200, 60, 12, k);
  poly([[-26, -120], [0, -88], [26, -120]], light('#e7dcc6', .1), 3);
  stroke([[0, -88], [0, -40]], inkOf(k), 3);
  for (let i = 0; i < 3; i++) oval(0, -80 + i * 16, 4, 4, '#c9a24a', 0);
  box(-100, -64, 200, 8, 3, '#d9cdb4', 0);
};
// low wooden stand in the corner, holding the panjabi
PROPS.panjabiStand = (o, t) => {
  PROPS.table({ w: 200, h: 120, col: '#a9764b' });
  if (!o.empty) at(0, -138, .82, () => PROPS.panjabi({}, t));
};
// an air ticket
PROPS.ticket = () => {
  box(-170, -80, 340, 160, 14, '#ffffff', 5);
  box(-170, -80, 340, 46, 14, '#3f7fb5', 0);
  words('✈', -120, -57, 34, '#ffffff');
  words('ঢাকা', 70, 10, 40, INK);
  stroke([[-120, 40], [130, 40]], '#c9c3d6', 4);
  stroke([[-40, -20], [-40, 70]], '#c9c3d6', 3);
};
// an airplane for the sky / card
PROPS.plane = () => {
  shape(() => { c.ellipse(0, 0, 210, 34, 0, 0, TAU); }, '#f4f6fa', 5);
  poly([[-30, 0], [60, 0], [-40, 120], [-80, 120]], '#d5dbe6', 4);
  poly([[-30, 0], [60, 0], [-40, -110], [-80, -110]], '#d5dbe6', 4);
  poly([[-170, -10], [-140, -10], [-180, -80], [-205, -80]], '#3f7fb5', 4);
  for (let i = 0; i < 6; i++) oval(-80 + i * 34, -6, 7, 8, '#8fb5d9', 0);
};

ITEMS.saree = (o, t) => at(10, 40, .62, () => PROPS.saree({}, t));
ITEMS.panjabi = (o, t) => at(10, 40, .62, () => PROPS.panjabi({}, t));

// a street in Saudi Arabia: sand, tall pale buildings, a crane, palms
SETS.saudi = (v, q, t) => {
  sky(v, q, t);
  hills(v, '#e8c98f', -HZ, 120);
  rep(v, 520, (x, i) => {
    const h = 520 + rnd(q.seed + i, 2) * 520, k = pick(['#efe0c2', '#e6d3ad', '#f3e8d2', '#dcc8a6'], q.seed + i, 3);
    box(x, -HZ - h, 380, h, 3, k);
    for (let y = -HZ - h + 60; y < -300; y += 120) for (const dx of [40, 150, 260]) box(x + dx, y, 70, 80, 6, q.time === 'night' || q.time === 'evening' ? (rnd(i, y + dx) > .45 ? '#ffdf94' : '#8a7f9a') : '#b9dbe6', 3);
    if (i % 3 === 0) { stroke([[x + 190, -HZ - h], [x + 190, -HZ - h - 260]], '#d9a53a', 12); stroke([[x + 40, -HZ - h - 250], [x + 420, -HZ - h - 250]], '#d9a53a', 10); }
  });
  rep(v, 700, x => at(x + 260, -HZ, 1.15, () => PROPS.palm({ x }, t)));
  floor(v, '#e3c48d');
  for (let i = 0; i < 26; i++) oval(-1400 + rnd(i, 4) * 2800, -50 + rnd(i, 5) * 600, 26, 6, dark('#e3c48d', .1), 0);
};
// an airport hall: big glass wall with a plane outside, seats
SETS.airport = (v, q, t) => {
  const g = TIMES[q.time] || TIMES.day, G = c.createLinearGradient(0, -1100, 0, -HZ);
  G.addColorStop(0, g[0]); G.addColorStop(1, g[1]);
  c.fillStyle = G; c.fillRect(v.l, v.t, v.r - v.l, v.b - v.t);
  const sc = q.scroll || 0;
  at(260 - sc * .2, -620, 1.3, () => PROPS.plane({}, t));
  rep(v, 300, x => box(x - 9, v.t - 10, 18, 4000, 0, '#8f93a8', 3), -sc * .6 % 300);
  box(v.l - 20, -HZ - 120, v.r - v.l + 40, 120, 0, '#b9bccb', 3);
  box(v.l - 20, v.t - 20, v.r - v.l + 40, 120 + (-1100 - v.t), 0, '#d5d8e3', 3);
  tiles(v, '#cfd3dc', 'tile');
};

// photo frame: the person sits lower and a little smaller so the head and cap stay inside the picture
PROPS.frame = (o, t) => {
  const w = o.w || 120, h = o.h || 150;
  box(-w / 2, -h / 2, w, h, 5, o.col || '#b9814f', 5);
  box(-w / 2 + 11, -h / 2 + 11, w - 22, h - 22, 2, '#f6efe0', 3);
  if (o.who && STORY.cast[o.who]) {
    c.save(); c.beginPath(); c.rect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24); c.clip();
    person(STORY.cast[o.who], { x: 0, y: h / 2 + 235 * .56 + 34, s: .56, face: 1, mood: o.mood || 'happy', photo: true }, 1);
    c.restore();
  }
};
