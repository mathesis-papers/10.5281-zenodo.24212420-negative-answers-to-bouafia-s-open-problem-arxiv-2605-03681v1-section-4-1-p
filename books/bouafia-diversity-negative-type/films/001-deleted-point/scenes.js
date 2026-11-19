/* 依据既有中英故事：01-example.md 的五点数据与机制；03-sources.md 的证据范围和归属。
   本文件只描述共享 film engine 中的确定性场景，不定义另一个播放器或渲染器。 */
'use strict';
FILM.hud = false;
const CERT = DATA.data.certificate;
const GID = 'D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.result';
const PX = [360, 660, 960, 1260, 1560];
const PN = CERT.p_numerators;
const PD = CERT.p_denominator;
const HBIT = CERT.bits.map(a => CERT.bits.map(b => a.reduce((s, v, k) => s + Math.abs(v - b[k]), 0)));

// 有理数运算保留屏幕上改善量的精确性；曲线坐标最后才转换为浮点数。
function gcdFilm(a, b) { while (b) { const r = a % b; a = b; b = r; } return a < 0n ? -a : a; }
function ratFilm(n, d = 1n) {
  n = BigInt(n); d = BigInt(d);
  if (d < 0n) { n = -n; d = -d; }
  const g = gcdFilm(n, d); return [n / g, d / g];
}
const rfAdd = (a, b) => ratFilm(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const rfMul = (a, b) => ratFilm(a[0] * b[0], a[1] * b[1]);
const rfNeg = a => [-a[0], a[1]];
const rfNum = a => Number(a[0]) / Number(a[1]);
const EC = ratFilm(...CERT.energy), DELTA = ratFilm(...CERT.delta);
const QUAD = rfAdd(rfAdd(ratFilm(1), rfNeg(EC)), rfMul(ratFilm(2), DELTA));
function energyChange(e) { return rfAdd(rfNeg(rfMul(rfMul(ratFilm(2), e), DELTA)), rfMul(rfMul(e, e), QUAD)); }
const DROP = rfNeg(energyChange(ratFilm(1, 1000)));
FILM.init.push(() => {
  if (!leanCite(GID)) throw new Error('影片所引用的定理未载入');
  if (DROP[0].toString() !== CERT.improvement[0] || DROP[1].toString() !== CERT.improvement[1]) {
    throw new Error('屏幕上的有理数改善量与故事数据不符');
  }
});
function heading(en, zh) {
  txt(en, 140, 158, { size: 48, fam: F.disp, w: 700, c: C.white });
  txt(zh, 142, 211, { size: 30, fam: F.zh, w: 700, c: C.cyan });
}
function formula(s, x, y, size = 38, a = 1, c = C.white, align = 'center') {
  txt(s, x, y, { size, fam: F.math, c, a, align });
}
function source(s, a = 1) { txt(s, 145, 814, { size: 21, fam: F.disp, c: C.dim, a }); }
function pointFilm(i, x, y, col = C.cyan, a = 1, r = 28) {
  ring(x, y, r, col, a, 2.5);
  txt(String(i), x, y + 10, { size: 29, fam: F.mono, w: 700, align: 'center', c: col, a });
}
function pStrip(y, nums, den, a = 1) {
  let x = 360;
  nums.forEach((n, i) => {
    const w = 1200 * n / den;
    if (w > 0) {
      fillBox(x, y, w - 3, 90, i === 3 ? C.now : C.cyan, 0.25 * a);
      box(x, y, w - 3, 90, i === 3 ? C.now : C.cyan, a);
      txt(String(i), x + w / 2, y + 58, { size: 34, fam: F.mono, c: C.white, a, align: 'center' });
    }
    x += w;
  });
}

SCENES.question = S => {
  heading('Can a deleted point come back?', '被删掉的点，还能回来吗？');
  PX.forEach((x, i) => pointFilm(i, x, 325));
  pStrip(403, [1, 1, 1, 1, 1], 5);
  txt('p ≥ 0     Σ pᵢ = 1', 960, 546, { size: 31, fam: F.math, align: 'center', c: C.white });
  const sim = at(S, 1, 0.8), energy = at(S, 2, 0.8);
  panel(290, 592, 560, 130, sim, C.cyan);
  formula('Zᵢⱼ = exp(−d(i,j))', 570, 670, 38, sim);
  panel(910, 592, 720, 130, energy, C.cyan);
  formula('E(p) = Σᵢⱼ pᵢ Zᵢⱼ pⱼ', 1270, 670, 38, energy);
  source('Bouafia · Magnitude and diversity of trees · arXiv:2605.03681v1, §4.1, p.18', at(S, 3));
};

SCENES.bits = S => {
  heading('Five strings, exact similarities', '五个二进制串，相似度全为有理数');
  const a = clamp(S.u / 0.5), compare = at(S, 0, 2.5, 2);
  CERT.bits.forEach((b, i) => {
    const y = 315 + i * 88;
    pointFilm(i, 210, y, C.cyan, a, 24);
    b.forEach((v, k) => {
      const focus = (i === 2 || i === 4) && k === 3;
      chip(340 + k * 105, y, 69, 58, String(v), focus && compare > 0.5 ? C.now : C.cyan, a, 32);
    });
  });
  panel(940, 275, 800, 475, 1, C.cyan);
  formula('H₂₄ = 1', 1340, 354, 42, compare, C.now);
  formula('d(i,j) = c Hᵢⱼ', 1340, 435, 39, at(S, 1));
  formula('c = log(20/19)', 1340, 493, 35, at(S, 1));
  formula('Zᵢⱼ = (19/20)ᴴⁱʲ', 1340, 562, 40, at(S, 1));
  formula('√d(i,j) = ‖√c bᵢ − √c bⱼ‖₂', 1340, 660, 31, at(S, 2));
  txt('NEGATIVE TYPE / 负型', 1340, 715, { size: 25, fam: F.zh, align: 'center', c: C.cyan, a: at(S, 2) });
  source('Ma–Zhang, version 2 · Theorem 1 · d is the metric; only √d is embedded here.');
};

SCENES.deletion = S => {
  heading('Two solves, then stop', '两次求解后停止');
  formula('Z_A w = 1', 960, 280, 44);
  const gone = at(S, 1, 1.0), stop = at(S, 2, 1.0);
  PX.forEach((x, i) => {
    const removed = i === 2 || i === 3;
    pointFilm(i, x, 375, removed ? C.dim : C.cyan);
    txt(removed ? '−' : '+', x, 465, { size: 66, fam: F.math, align: 'center', c: removed ? C.mag : C.cyan, a: at(S, 1) });
    if (removed) {
      line(x - 35, 340, x + 35, 410, C.dim, gone, 3);
      line(x + 35, 340, x - 35, 410, C.dim, gone, 3);
    }
  });
  formula('A = {0, 1, 4}', 960, 546, 38, gone);
  pStrip(585, PN, PD, stop);
  formula('p = (15961, 22820, 0, 0, 22820) / 61601', 960, 742, 36, stop);
  source('Ma–Zhang, version 2 · Theorem 1 · first nonnegative stop after two solves (k = 1).');
};

SCENES.returning = S => {
  heading('A deleted point lowers the energy', '被删点能让能量进一步下降');
  const move = at(S, 1, 2.0), expand = at(S, 2, 1.0);
  panel(155, 277, 810, 480, 1, C.cyan);
  formula('E(pε) − E(p)', 560, 325, 29);
  const x0 = 250, x1 = 850, y0 = 427, scale = 250 / 0.000008;
  arrow(x0, 710, x0, 375, C.dim, 1, 2);
  arrow(x0, y0, x1 + 35, y0, C.dim, 1, 2);
  txt('0', x0 - 28, y0 + 10, { size: 24, fam: F.mono, c: C.dim });
  txt('ε = 1/1000', x1, 739, { size: 25, fam: F.math, c: C.now, align: 'right' });
  // 横轴取 [0, 1/1000]；纵轴按能量真值等比例放大，非证明示意。
  ctx.save(); ctx.strokeStyle = C.cyan; ctx.lineWidth = 4; ctx.beginPath();
  for (let k = 0; k <= 100; k++) {
    const x = lerp(x0, x1, k / 100);
    const y = y0 - rfNum(energyChange(ratFilm(k, 100000))) * scale;
    if (k === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
  }
  ctx.stroke(); ctx.restore();
  const eNow = ratFilm(Math.round(move * 1000), 1000000);
  ring(lerp(x0, x1, move), y0 - rfNum(energyChange(eNow)) * scale, 11, C.now, 1, 4);
  panel(1010, 277, 755, 480, 1, C.argued);
  formula('δ = E(p) − (Zp)₃', 1387, 343, 37);
  formula('= 1735461 / 492808000 > 0', 1387, 393, 30);
  formula('pε = (1−ε)p + εe₃', 1387, 475, 38, move);
  formula('E(pε) − E(p)', 1387, 548, 32, expand);
  formula('= −2εδ + ε²(1−E(p)+2δ)', 1387, 597, 31, expand);
  txt('EXACT DECREASE / 精确下降量', 1387, 658, { size: 24, fam: F.zh, c: C.cyan, align: 'center', a: expand });
  formula(`${DROP[0]} / ${DROP[1]} > 0`, 1387, 710, 29, expand, C.cyan);
  source('Ma–Zhang, version 2 · Theorem 1 · curve from the exact quadratic; vertical differences enlarged.');
};

SCENES.lesson = S => {
  heading('Balance is only part of the test', '只检查幸存点的平衡，还不够');
  panel(180, 280, 1560, 470, 1, C.argued);
  txt('SYMMETRIC POSITIVE-DEFINITE Z / 对称正定 Z', 960, 337, { size: 27, fam: F.zh, c: C.argued, align: 'center' });
  formula('p minimizes E   ⇔', 960, 407, 40);
  formula('(Zp)ᵢ = E(p)    if pᵢ > 0', 960, 478, 42);
  formula('(Zp)ⱼ ≥ E(p)    for every point j', 960, 553, 42, at(S, 1));
  line(470, 610, 1450, 610, C.dim, 1);
  formula('Point 3:   (Zp)₃ < E(p)', 960, 676, 44, at(S, 1), C.now);
  source('Manuscript Proposition 2 · finite positive-definite case of Bouafia’s Proposition 3.');
};

SCENES.credit = S => {
  heading('Check every deleted point', '别忘了检查每个被删点');
  panel(140, 268, 800, 240, 1, C.argued);
  txt('Haobo Ma · Wenlin Zhang', 185, 323, { size: 35, fam: F.disp, c: C.white, w: 700 });
  txt('Five-point example; exponential-similarity extension', 185, 374, { size: 25, fam: F.disp, c: C.white });
  txt('Version 2 (2026) · CC BY 4.0', 185, 421, { size: 26, fam: F.mono, c: C.dim });
  txt('Bouafia’s question: arXiv:2605.03681v1, §4.1', 185, 471, { size: 24, fam: F.disp, c: C.cyan });
  panel(975, 268, 800, 240, 1, C.cyan);
  txt('Stephen Huntsman', 1020, 323, { size: 35, fam: F.disp, c: C.white, w: 700 });
  txt('Earlier eight-point distance-objective counterexample', 1020, 374, { size: 25, fam: F.disp, c: C.white });
  txt('Peeling metric spaces of strict negative type', 1020, 421, { size: 25, fam: F.disp, c: C.dim });
  txt('arXiv:2509.19565v3 · Appendix G.3, Theorem 4', 1020, 471, { size: 24, fam: F.disp, c: C.cyan });
  const formal = at(S, 1, 1);
  panel(140, 540, 1635, 123, formal, C.lean);
  txt('Lean: universal correctness on nonempty finite negative-type metrics is false.', 180, 588,
    { size: 32, fam: F.disp, c: C.lean, a: formal, w: 700 });
  txt('First nonnegative stop · positive normalization mass · comparison with ALL probabilities', 180, 633,
    { size: 25, fam: F.disp, c: C.white, a: formal });
  const written = at(S, 2, 0.8);
  txt('Manuscript arguments: full certificate · optimizer formula · Euclidean extension', 180, 715,
    { size: 29, fam: F.disp, c: C.argued, a: written });
  txt('Haobo Ma: Chrono AI, Singapore · Wenlin Zhang: NUS and Chrono AI, Singapore', 180, 770,
    { size: 23, fam: F.disp, c: C.dim });
  source('The five-point example does not settle minimality or refute Bouafia’s weighted-tree theorem.');
};

FILM.poster = () => {
  ctx.fillStyle = C.bg; ctx.fillRect(0, 0, W, H);
  heading('Can a deleted point come back?', '被删掉的点，还能回来吗？');
  txt('FIVE POINTS · ONE MISSING OPTIMALITY TEST', 145, 280, { size: 29, fam: F.disp, c: C.cyan, w: 700 });
  PX.forEach((x, i) => pointFilm(i, x, 438, i === 3 ? C.now : i === 2 ? C.dim : C.cyan, 1, 43));
  [2, 3].forEach(i => {
    line(PX[i] - 48, 390, PX[i] + 48, 486, C.dim, 0.8, 3);
    line(PX[i] + 48, 390, PX[i] - 48, 486, C.dim, 0.8, 3);
  });
  pStrip(550, PN, PD);
  arrow(1030, 550, PX[3] - 15, 494, C.now, 1, 5);
  chip(1190, 530, 240, 60, '+ 1/1000', C.now, 1, 30);
  formula('p′ = (999/1000)p + (1/1000)e₃', 960, 755, 47);
  formula('E(p′) < E(p)', 960, 850, 60, 1, C.cyan);
  txt('Haobo Ma · Wenlin Zhang · Version 2 (2026) · CC BY 4.0', 145, 986,
    { size: 27, fam: F.disp, c: C.dim });
};
