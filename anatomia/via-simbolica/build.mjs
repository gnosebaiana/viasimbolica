// O Engenho da Via Simbólica — figura Anatomy. node build.mjs [--light]
import { writeFileSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import * as k from "../../.claude/skills/anatomy/kit/iso-kit.mjs";
import { kitScript } from "../../.claude/skills/anatomy/scripts/inline-kit.mjs";
import { FICHA } from "./ficha.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const theme = process.argv.includes("--light") ? "light" : "dark";
const WIDTH = 900, HEIGHT = 580;

// ---------- embasamento: as seis camadas ----------
const PL0 = { x: -172, y: -116, w: 344, d: 214, r: 6 };
const CAMADAS = [ // [inset, z0, h]
  [0, -24, 7], [4, -17, 5], [8, -12, 2], [12, -10, 4], [16, -6, 3], [20, -3, 3],
];
const TOP = k.insetPlan(PL0, 20); // x -152..152, y -96..96
const FOOT_H = 4;

const P = k.fitProjection(
  [...k.boxCorners(PL0, -24 - FOOT_H, 0), [134, -88, 57], [-134, -72, 25], [-68, 45, 32], [144, 8, 32], [0, 98, -28]],
  WIDTH, HEIGHT, { pad: 22, azimuth: 45 },
);
const at = (p) => k.iso(p, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const D = (pts, style) => k.dotsSvg(pts, style);
const path3 = (pts, closed = false) => k.pathOf(pts.map(at), closed);

// ---------- coleção de peças com ordem do pintor ----------
const items = [];
const put = (piece, ref, svg, bias = 0) => { items.push({ piece, key: k.depthOf(ref, P) + bias, svg }); };
const cen = (plan, z, h) => [plan.x + plan.w / 2, plan.y + plan.d / 2, z + h / 2];
function box(piece, plan, z, h, o = {}) {
  const svg = S(k.slabOf(plan, z, h, P, o.steps ?? 3, o.bevel ?? 0), { tone: o.tone ?? "mid", crease: o.crease, lit: o.lit, inner: o.inner }) + (o.after ?? "");
  put(piece, o.ref ?? cen(plan, z, h), svg, o.bias ?? 0);
  return svg;
}
function cyl(piece, cx, cy, r, z, h, o = {}) {
  const svg = S(k.cylinder(cx, cy, r, z, h, P, o.steps ?? 24, o.bevel ?? 0), { tone: o.tone ?? "mid", crease: o.crease, lit: o.lit, inner: o.inner }) + (o.after ?? "");
  put(piece, o.ref ?? [cx, cy, z + h / 2], svg, o.bias ?? 0);
  return svg;
}
// linha de água (a ideia) sobre um leito: pontos 3D, tom lit, fluindo
const water = (piece, pts, ref, o = {}) => put(piece, ref, L(path3(pts), { tone: o.tone ?? "lit", flow: !o.still, dashed: o.dashed, free: o.free }), o.bias ?? 0.02);
// calha: leito + duas paredes, água no meio (ao longo de x ou y)
function trough(piece, plan, { axis = "x", wall = 2.6, wallW = 1.3, bed = 1.5, dry = false, water: wt = true, flowDir = 1 } = {}) {
  box(piece, plan, 0, bed, { tone: "mid", steps: 2 });
  if (axis === "x") {
    box(piece, { x: plan.x, y: plan.y, w: plan.w, d: wallW, r: 0.4 }, bed, wall, { tone: "mid", steps: 2 });
    box(piece, { x: plan.x, y: plan.y + plan.d - wallW, w: plan.w, d: wallW, r: 0.4 }, bed, wall, { tone: "mid", steps: 2 });
    const y = plan.y + plan.d / 2;
    if (wt) water(piece, flowDir > 0 ? [[plan.x, y, bed + 0.2], [plan.x + plan.w, y, bed + 0.2]] : [[plan.x + plan.w, y, bed + 0.2], [plan.x, y, bed + 0.2]], [plan.x + plan.w / 2, y, bed + 0.3], { dashed: dry, still: dry, tone: dry ? "mid" : "lit" });
  } else {
    box(piece, { x: plan.x, y: plan.y, w: wallW, d: plan.d, r: 0.4 }, bed, wall, { tone: "mid", steps: 2 });
    box(piece, { x: plan.x + plan.w - wallW, y: plan.y, w: wallW, d: plan.d, r: 0.4 }, bed, wall, { tone: "mid", steps: 2 });
    const x = plan.x + plan.w / 2;
    if (wt) water(piece, flowDir > 0 ? [[x, plan.y, bed + 0.2], [x, plan.y + plan.d, bed + 0.2]] : [[x, plan.y + plan.d, bed + 0.2], [x, plan.y, bed + 0.2]], [x, plan.y + plan.d / 2, bed + 0.3], { dashed: dry, still: dry, tone: dry ? "mid" : "lit" });
  }
}
// placa com linhas de texto (livres) numa face vertical voltada a +x ("right") ou +y ("left")
function plaque(piece, plan, z, h, lines, face = "left", tone = "hi") {
  const rules = [];
  const n = lines;
  for (let i = 0; i < n; i++) {
    const zz = z + h - 1.2 - (i * (h - 2.2)) / Math.max(1, n - 1);
    if (face === "left") rules.push(k.segment([plan.x + 0.8, plan.y + plan.d, zz], [plan.x + plan.w - 0.8 - (i === n - 1 ? plan.w * 0.3 : 0), plan.y + plan.d, zz], P));
    else rules.push(k.segment([plan.x + plan.w, plan.y + 0.8, zz], [plan.x + plan.w, plan.y + plan.d - 0.8 - (i === n - 1 ? plan.d * 0.3 : 0), zz], P));
  }
  box(piece, plan, z, h, { tone, steps: 2, after: L(rules.join(""), { tone: "lo", free: true }) });
}
// retângulo numa face vertical (porta, gaveta, tela)
const rectOnFace = (face, a, x0, x1, z0, z1) => face === "y"
  ? path3([[x0, a, z0], [x0, a, z1], [x1, a, z1], [x1, a, z0]], true)
  : path3([[a, x0, z0], [a, x0, z1], [a, x1, z1], [a, x1, z0]], true);
// mostrador: disco com traços e ponteiro
function dial(piece, cx, cy, z, r, { count = 12, every = 3, needle = null, tone = "hi", ticks = true, lit = false } = {}) {
  let after = "";
  if (ticks) { const t = k.radialTicks(cx, cy, r - 0.5, count, every, z + 0.8, [0.7, 1.3], P); after += L(t.minor, { tone: "lo" }) + L(t.major, { tone: "mid" }); }
  after += L(k.ring(cx, cy, r - 0.4, z + 0.8, P, 32), { tone: "lo" });
  if (needle !== null) {
    const a = needle * Math.PI * 2;
    after += L(k.lineOnTop([cx - Math.sin(a) * 0.6, cy + Math.cos(a) * 0.6], [cx + Math.sin(a) * (r - 1.1), cy - Math.cos(a) * (r - 1.1)], z + 0.9, P), { tone: lit ? "lit" : "hi", free: "start" });
  }
  after += D([at([cx, cy, z + 0.9])], { size: 0.45, tone: "hi" });
  cyl(piece, cx, cy, r, z, 0.8, { tone, steps: 32, after });
}
function book(piece, x, y, z, w, d, h, tone = "hi") {
  const plan = { x, y, w, d, r: 0.3 };
  box(piece, plan, z, h, { tone, steps: 2, inner: L(k.sideSeam(plan, z + h * 0.18, P, 2), { tone: "faint" }) });
}
const standing = (piece, x, y, z, w, d, h, tone = "hi") => box(piece, { x, y, w, d, r: 0.2 }, z, h, { tone, steps: 2, crease: "lo" });

// ================= BASE =================
const base = [];
base.push(`<path class="iso-halo" d="${k.haloOf(PL0, -24 - FOOT_H, 20, P)}"/>`);
const feet = k.corners(PL0, 26).sort((a, b) => k.depthOf([a[0], a[1], 0], P) - k.depthOf([b[0], b[1], 0], P));
for (const [x, y] of feet) base.push(S(k.cylinder(x, y, 8, -24 - FOOT_H, FOOT_H, P, 28), { tone: "lo" }));
CAMADAS.forEach(([inset, z, h], i) => {
  const plan = k.insetPlan(PL0, inset);
  base.push(S(k.slabOf(plan, z, h, P, 8, i === 5 ? 1.2 : 0.6), { tone: i === 5 ? "mid" : "lo", crease: i === 2 ? "lo" : "faint" }));
});
// parafusos da laje de cima
const screws = k.corners(TOP, 7);
base.push(L(screws.map(([x, y]) => k.ring(x, y, 1.8, 0, P, 16)).join(""), { tone: "lo" }));
base.push(D(screws.map(([x, y]) => at([x, y, 0])), { size: 0.5 }));
// ranhura da laje de cima
base.push(L(k.planOutline(k.insetPlan(TOP, 3.5), 0, P), { tone: "faint" }));
// rótulo gravado (o único texto do desenho) na face da frente da primeira laje
base.push(k.faceTextSvg(k.sideMatrix([-150, PL0.y + PL0.d], -19.2, P, "left"), "VIA SIMBÓLICA", { size: 3.4, tone: "mid" }));
// régua da história: 2020–2027, maior a cada ano, marcador em dezembro de 2026
const RULER = { x: -140, y: 71, w: 280, d: 4.5, r: 0.6 };
base.push(S(k.slabOf(RULER, 0, 0.6, P, 2), { tone: "lo", crease: "none" }));
const YEAR = 272 / 7;
const ticks = k.topTicks(-136, 136, YEAR / 4, 4, RULER.y + 0.6, 0.6, [1.6, 3.2], P);
base.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
const monthX = (m) => -136 + (6 + m / 12) * YEAR;
base.push(D([7.5, 8.5, 9.5, 10.5, 11.5].map((m) => at([monthX(m), RULER.y + 3.6, 0.6])), { size: 0.5, tone: "hi" }));
base.push(S(k.slabOf({ x: monthX(11.6) - 0.8, y: RULER.y + 0.3, w: 1.6, d: 3.9, r: 0.2 }, 0.6, 1.4, P, 2), { tone: "hi", lit: true, crease: "none" }));

// ================= A FONTE: os estudos =================
{
  const pc = "fonte";
  const CIS = { x: -146, y: -92, w: 46, d: 40, r: 2 };
  box(pc, CIS, 0, 16, { tone: "mid", steps: 4, bevel: 0.8, inner: L(k.sideSeam(CIS, 4, P, 4), { tone: "faint" }) });
  box(pc, k.insetPlan(CIS, 2.5), 16, 0.6, { tone: "lo", steps: 4, crease: "none" }); // borda interna
  // alçapão da cisterna com argola, e quatro parafusos da tampa
  const HATCH = { x: -117, y: -80, w: 10, d: 10, r: 0.4 };
  box(pc, HATCH, 16.6, 0.5, { tone: "lo", steps: 2, crease: "none", after: L(k.ring(-112, -75, 1.7, 17.1, P, 18) + k.ring(-112, -75, 1.1, 17.1, P, 14), { tone: "mid" }) });
  put(pc, [-112, -75, 17.3], D(k.corners(HATCH, 1.3).map(([x, y]) => at([x, y, 17.1])), { size: 0.4, tone: "mid" }), 0.3);
  cyl(pc, -134, -72, 7, 16.6, 6, { tone: "mid", steps: 32, inner: L(k.knurl(-134, -72, 7, 16.6, 22.6, 28, P, 0.5), { tone: "faint" }) });
  cyl(pc, -134, -72, 5.2, 22.6, 2.4, { tone: "hi", steps: 28 }); // tampa do poço
  cyl(pc, -134, -72, 1, 25, 1.6, { tone: "hi", steps: 12 });
  // quatro jarros (as linhas de pesquisa) e duas pedras de base (filosofia, simbólica)
  [-141, -135, -129, -123].forEach((x) => { cyl(pc, x, -87, 2.1, 16.6, 4.6, { tone: "hi", steps: 18 }); cyl(pc, x, -87, 1.3, 21.2, 0.8, { tone: "hi", steps: 12 }); });
  [-116, -110].forEach((x) => cyl(pc, x, -87, 2.5, 16.6, 1.4, { tone: "mid", steps: 18, inner: L(k.sideArc(x, -87, 2.5, 17.3, P, 14), { tone: "faint" }) }));
  // estante das sete fontes do método
  box(pc, { x: -146, y: -61, w: 15, d: 6, r: 0.3 }, 16.6, 0.8, { tone: "lo", steps: 2 });
  [7.5, 6.4, 7, 6, 6.8, 5.6, 6.6].forEach((h, i) => standing(pc, -145.4 + i * 1.95, -60.5, 17.4, 1.5, 5, h, i % 2 ? "mid" : "hi"));
  // placa da pergunta-mestra (quatro linhas) e disco das nove perguntas
  plaque(pc, { x: -128, y: -62.2, w: 12, d: 1.2, r: 0.2 }, 16.6, 7, 4, "left");
  {
    const cx = -113, cy = -59, z = 16.6;
    const t = k.radialTicks(cx, cy, 3.6, 8, 8, z + 1, [1, 1], P);
    const across = k.lineOnTop([cx - 3.6, cy], [cx + 3.6, cy], z + 1, P);
    cyl(pc, cx, cy, 4, z, 1, { tone: "hi", steps: 28, after: L(k.ring(cx, cy, 3.6, z + 1, P, 28), { tone: "lo" }) + L(t.major, { tone: "mid" }) + L(across, { tone: "hi" }) + D([at([cx, cy, z + 1])], { size: 0.45, tone: "hi" }) });
  }
  // grade de sete barras: o filtro das matérias
  for (let i = 0; i < 7; i++) cyl(pc, -99, -78 + i * 2, 0.55, 0, 13.5, { tone: "hi", steps: 8, crease: "none" });
  // cascata das sete matérias
  const steps = [];
  for (let i = 0; i < 7; i++) {
    const h = 14 - i * 2;
    const plan = { x: -98 + i * 6, y: -80, w: 6, d: 16, r: 0.3 };
    box(pc, plan, 0, h, { tone: i % 2 ? "mid" : "hi", steps: 2, bevel: 0.4 });
    steps.push([plan.x, -72, h + 0.2], [plan.x + 6, -72, h + 0.2]);
  }
  water(pc, [[-100, -72, 16.6], [-100, -72, 14.2], ...steps, [-56, -72, 1.7]], [-77, -72, 9], { bias: 0.4 });
  // a escrivaninha da obra
  const DESK = { x: -128, y: -46, w: 20, d: 12, r: 0.6 };
  box(pc, DESK, 0, 9, { tone: "mid", steps: 3, bevel: 0.5, inner: L(k.sideSeam(DESK, 6.5, P, 3), { tone: "faint" }) });
  for (let i = 0; i < 10; i++) standing(pc, -127.4 + i * 1.45, -45.4, 9, 1.1, 3.6, 5 - (i % 3) * 0.4, "lo"); // dez livros previstos, em branco
  book(pc, -127, -40.5, 9, 5.2, 4.2, 2.6, "hi"); // A Psicologia das 12 Casas
  book(pc, -121, -40.5, 9, 4.6, 4, 1.4, "hi"); // Os Doze Signos
  book(pc, -115.6, -40.5, 9, 4.2, 3.8, 1, "hi"); // autoestima
  cyl(pc, -110.6, -39.5, 2.3, 9, 4.2, { tone: "mid", steps: 18, inner: L(k.sideArc(-110.6, -39.5, 2.3, 12.4, P, 14), { tone: "faint" }) }); // lata do corpus
  // quadro das sete teses, em dois postes, e cinco pinos das questões doutrinais em aberto
  [-93, -77].forEach((x) => cyl(pc, x, -41, 0.7, 0, 11, { tone: "mid", steps: 10, crease: "none" }));
  plaque(pc, { x: -94, y: -41.7, w: 18, d: 1.4, r: 0.2 }, 3, 7.4, 7, "left");
  box(pc, { x: -92, y: -36, w: 14, d: 3, r: 0.3 }, 0, 1.2, { tone: "lo", steps: 2 });
  for (let i = 0; i < 5; i++) cyl(pc, -90 + i * 2.5, -34.5, 0.6, 1.2, 3 - (i % 2) * 0.6, { tone: i < 2 ? "hi" : "mid", steps: 10, crease: "none" });
}

// ================= AS COMPORTAS: os princípios =================
{
  const pc = "comportas";
  trough(pc, { x: -56, y: -77, w: 46, d: 10, r: 0.5 }, { axis: "x", wall: 3, wallW: 1.4, bed: 1.5 });
  [-44, -30, -16].forEach((x) => {
    [-78.4, -65.6].forEach((y) => cyl(pc, x, y, 1.2, 0, 11, { tone: "mid", steps: 12, crease: "none" }));
    box(pc, { x: x - 1.6, y: -79.6, w: 3.2, d: 15.2, r: 0.4 }, 11, 1.6, { tone: "mid", steps: 2 }); // jugo
    box(pc, { x: x - 0.8, y: -75.6, w: 1.6, d: 7.2, r: 0.2 }, 4.2, 6.8, { tone: "hi", steps: 2 }); // comporta erguida
    cyl(pc, x, -72, 2.4, 12.6, 1.3, { tone: "hi", steps: 20, inner: L(k.knurl(x, -72, 2.4, 12.7, 13.9, 16, P, 0.3), { tone: "lo" }) }); // volante
    cyl(pc, x, -72, 0.6, 13.9, 1.2, { tone: "hi", steps: 8, crease: "none" });
  });
  const SPL = { x: -10, y: -82, w: 50, d: 14, r: 1.2 };
  box(pc, SPL, 0, 7, { tone: "mid", steps: 4, bevel: 0.7, after: L(k.planOutline(k.insetPlan(SPL, 2.2), 7, P, 4), { tone: "faint" }) });
  // água atravessa a caixa repartidora por cima
  water(pc, [[-10, -72, 1.7], [-8, -72, 7.3], [-4, -72, 7.3]], [-7, -72, 7.5], { bias: 0.5 });
  water(pc, [[-4, -72, 7.3], [-3, -68.5, 7.3], [-3, -68, 1.7]], [-3, -69, 7.5], { bias: 0.5 });
  water(pc, [[-4, -72, 7.3], [9, -70, 7.3], [9, -68, 1.7]], [8, -70, 7.5], { bias: 0.5 });
  water(pc, [[-4, -72, 7.3], [21.5, -70, 7.3], [21.5, -68, 7.1]], [20, -70, 7.5], { bias: 0.5 });
  // bueiros de saída
  [-3, 9, 21.5].forEach((x) => box(pc, { x: x - 2.6, y: -69.2, w: 5.2, d: 1.4, r: 0.2 }, 0, 9, { tone: "mid", steps: 2 }));
}

// ================= OS CANAIS GRATUITOS =================
{
  const pc = "canais";
  // Instagram: calha larga e rasa
  trough(pc, { x: -8, y: -68, w: 10, d: 28, r: 0.5 }, { axis: "y", wall: 2.2, wallW: 1.2, bed: 1.5 });
  // YouTube: calha funda, comporta baixada (parado)
  trough(pc, { x: 6, y: -68, w: 6, d: 28, r: 0.5 }, { axis: "y", wall: 5, wallW: 1.1, bed: 1.5, water: false });
  water(pc, [[9, -68, 1.7], [9, -60.6, 1.7]], [9, -64, 1.9], { bias: 0.4 });
  water(pc, [[9, -59.4, 1.7], [9, -40, 1.7]], [9, -50, 1.9], { dashed: true, still: true, tone: "mid", bias: 0.4 });
  box(pc, { x: 6, y: -60.6, w: 6, d: 1.2, r: 0.1 }, 1.5, 7.5, { tone: "hi", steps: 2 }); // comporta fechada
  cyl(pc, 9, -60, 1.6, 9, 1, { tone: "hi", steps: 14, inner: L(k.knurl(9, -60, 1.6, 9.05, 10, 10, P, 0.25), { tone: "lo" }) });
  // programa ao vivo (Terceira Via): toco tampado ao lado do YouTube
  box(pc, { x: 12.2, y: -56, w: 4, d: 3, r: 0.3 }, 1.5, 3.6, { tone: "mid", steps: 2 });
  box(pc, { x: 11.7, y: -56.5, w: 5, d: 4, r: 0.4 }, 5.1, 0.9, { tone: "hi", steps: 2 });
  // Correspondências: cano sobre selas, torneira, relógio das 18h
  [-64, -54, -44].forEach((y) => box(pc, { x: 19, y: y - 1, w: 5, d: 2, r: 0.2 }, 0, 4, { tone: "lo", steps: 2 }));
  const DUCT = { x: 20, y: -68, w: 3, d: 28, r: 0.6 };
  box(pc, { ...DUCT, d: 14 }, 4, 3, { tone: "hi", steps: 2 });
  box(pc, { ...DUCT, y: -54, d: 14 }, 4, 3, { tone: "hi", steps: 2 });
  water(pc, [[21.5, -68, 7.1], [21.5, -40, 7.1]], [21.5, -54, 7.2], { bias: 0.5 });
  cyl(pc, 21.5, -62, 1.3, 7, 2.4, { tone: "mid", steps: 12 }); // torneira
  cyl(pc, 21.5, -62, 0.9, 9.4, 0.8, { tone: "hi", steps: 10, inner: L(k.knurl(21.5, -62, 0.9, 9.4, 10.2, 8, P, 0.2), { tone: "lo" }) });
  cyl(pc, 27.5, -59, 0.8, 0, 9, { tone: "mid", steps: 10, crease: "none" }); // poste do relógio
  dial(pc, 27.5, -59, 9, 3, { count: 12, every: 3, needle: 0.5 }); // 18h
  // Glosas: ramal e caixa; caderno do mês junto ao tanque
  box(pc, { x: 23, y: -50.5, w: 4.5, d: 1.8, r: 0.2 }, 4.4, 2, { tone: "hi", steps: 2 });
  const GL = { x: 27.5, y: -52, w: 5, d: 5, r: 0.4 };
  box(pc, GL, 0, 5.6, { tone: "mid", steps: 2, inner: L(k.sideSeam(GL, 4.2, P, 2), { tone: "faint" }) });
  const CAD = { x: 26, y: -42.5, w: 6, d: 5, r: 0.4 };
  box(pc, CAD, 0, 4, { tone: "mid", steps: 2, inner: L(k.sideSeam(CAD, 3, P, 2), { tone: "faint" }) });
  // Substack e Revista LiterAstro: tocos tampados no cano
  [[-66, 1], [-46, 1]].forEach(([y]) => {
    box(pc, { x: 23, y: y - 1, w: 3.6, d: 2, r: 0.2 }, 4.6, 1.8, { tone: "mid", steps: 2 });
    box(pc, { x: 26.2, y: y - 1.5, w: 1.2, d: 3, r: 0.2 }, 4.2, 2.6, { tone: "hi", steps: 2 });
  });
  // balcão do WhatsApp
  const BAL = { x: -30, y: -62, w: 12, d: 6, r: 0.6 };
  box(pc, BAL, 0, 8, { tone: "mid", steps: 3, inner: L(k.sideSeam(BAL, 2.5, P, 3), { tone: "faint" }) });
  box(pc, { x: -31, y: -63, w: 14, d: 8, r: 0.8 }, 8, 1, { tone: "hi", steps: 3 });
  cyl(pc, -21, -59, 1.3, 9, 1.6, { tone: "hi", steps: 14 }); // sineta
  cyl(pc, -21, -59, 0.4, 10.6, 0.8, { tone: "hi", steps: 8, crease: "none" });
}

// ================= O TANQUE: o site e as páginas =================
{
  const pc = "tanque";
  const POND = { x: -36, y: -40, w: 72, d: 46, r: 3 };
  box(pc, POND, 0, 6, { tone: "mid", steps: 6, bevel: 0.8, ref: [-36, -40, 3], bias: -2 });
  const WAT = k.insetPlan(POND, 3);
  box(pc, WAT, 4.2, 0.1, { tone: "lo", steps: 6, crease: "none", ref: [-30, -35, 4.3], bias: -1.5, after: L(k.planOutline(k.insetPlan(WAT, 4), 4.3, P, 6), { tone: "faint" }) + L(k.planOutline(k.insetPlan(WAT, 9), 4.3, P, 6), { tone: "faint" }) });
  // nove ladrilhos (as páginas) na borda
  for (let i = 0; i < 5; i++) box(pc, { x: -35.6, y: -36 + i * 7, w: 2.2, d: 3.8, r: 0.2 }, 6, 0.9, { tone: "hi", steps: 2, crease: "none" });
  for (let i = 0; i < 4; i++) box(pc, { x: -28 + i * 9, y: 3.4, w: 3.8, d: 2.2, r: 0.2 }, 6, 0.9, { tone: "hi", steps: 2, crease: "none" });
  // três depoimentos na borda do fundo
  [22, 26, 30].forEach((x) => standing(pc, x, -38.8, 6, 2.6, 0.8, 2.6, "hi"));
  // medidor sem ponteiro (o site não mede)
  cyl(pc, 33, -36, 0.6, 6, 4, { tone: "mid", steps: 8, crease: "none" });
  dial(pc, 33, -36, 10, 1.8, { count: 8, every: 8, ticks: true });
  // as três portas: conhecer-se (Oficina), formar-se (Escola), ordenar-se (acompanhamento)
  const porta = (posts, plate) => { posts.forEach(([x, y]) => cyl(pc, x, y, 0.8, 0, 9.5, { tone: "hi", steps: 10, crease: "none" })); box(pc, plate, 5.2, 3.6, { tone: "hi", steps: 2 }); };
  porta([[-36.6, -13], [-36.6, -7]], { x: -37.2, y: -12.6, w: 1.2, d: 5.2, r: 0.1 });
  porta([[36.6, -29], [36.6, -23]], { x: 36, y: -28.6, w: 1.2, d: 5.2, r: 0.1 });
  porta([[9, 6.6], [15, 6.6]], { x: 9.4, y: 6, w: 5.2, d: 1.2, r: 0.1 });
  // a ponte da Via para a Escola, ainda sem tabuleiro: dois encontros e uma linha tracejada
  [48, 62].forEach((x) => {
    const AB = { x, y: -13, w: 4, d: 7, r: 0.4 };
    box(pc, AB, 0, 3, { tone: "mid", steps: 2, bevel: 0.3, inner: L(k.sideSeam(AB, 1.2, P, 2), { tone: "faint" }) });
    [-12, -7].forEach((y) => cyl(pc, x + 2, y, 0.55, 3, 4.5, { tone: "hi", steps: 8, crease: "none" }));
  });
  put(pc, [57, -9.5, 3.1], L(path3([[52, -9.5, 3], [62, -9.5, 3]]), { tone: "hi", dashed: true }), 0.2);
  // o público: tapete de ladrilhos, banco e três figuras diante do tanque
  const TAP = { x: 27, y: 9, w: 20, d: 13, r: 0.5 };
  box(pc, TAP, 0, 0.4, { tone: "lo", steps: 2, crease: "none", flat: true, after: D(k.dotGrid(29, 11, 5, 3, 4, 0.4, P), { size: 0.3, tone: "lo" }) });
  [30.5, 42.5].forEach((x) => box(pc, { x: x - 0.6, y: 17.6, w: 1.2, d: 2.2, r: 0.1 }, 0.4, 2.2, { tone: "mid", steps: 1, crease: "none" }));
  box(pc, { x: 29, y: 17.2, w: 15, d: 3, r: 0.3 }, 2.6, 1, { tone: "hi", steps: 2 });
  [33, 37, 41].forEach((x, i) => { cyl(pc, x, 14, 1, 0.4, 3.2, { tone: "mid", steps: 12 }); cyl(pc, x, 14, 0.7, 3.6, 1.2, { tone: "hi", steps: 10, crease: "none" }); });
  // entradas de água no tanque
  water(pc, [[-3, -40, 1.7], [-3, -37.4, 4.4], [-30, -10, 4.4], [-37, -10, 1.7]], [-18, -25, 4.5], { bias: 1 });
  water(pc, [[21.5, -40, 7.1], [21.5, -37.4, 4.4], [30, -26, 4.4], [37, -26, 1.7]], [26, -32, 4.5], { bias: 1 });
  water(pc, [[-3, -37.4, 4.4], [12, 2.6, 4.4], [12, 6, 1.7]], [5, -16, 4.5], { bias: 1 });
}

// ================= A OFICINA: o mapa natal =================
{
  const pc = "oficina";
  trough(pc, { x: -72, y: -14, w: 35, d: 8, r: 0.5 }, { axis: "x", flowDir: -1 });
  trough(pc, { x: -72, y: -6, w: 8, d: 42, r: 0.5 }, { axis: "y" });
  trough(pc, { x: -90, y: 30, w: 18, d: 8, r: 0.5 }, { axis: "x", flowDir: -1 });
  water(pc, [[-68, -10, 1.7], [-68, -6, 1.7]], [-68, -8, 1.9]);
  water(pc, [[-68, 36, 1.7], [-68, 34, 1.7], [-72, 34, 1.7]], [-70, 35, 1.9]);
  // a mó (o Aspectarian) e o seu eixo
  cyl(pc, -104, 44, 15, 0, 4, { tone: "lo", steps: 48, bevel: 0.6, inner: L(k.sideArc(-104, 44, 15, 2, P, 40), { tone: "faint" }) });
  cyl(pc, -104, 44, 12, 4, 6, { tone: "hi", steps: 48, bevel: 0.5, inner: L(k.knurl(-104, 44, 12, 4, 10, 36, P, 0.4), { tone: "faint" }), after: L(k.ring(-104, 44, 9.4, 10.05, P, 40), { tone: "faint" }) + L(k.ring(-104, 44, 7.4, 10.05, P, 36), { tone: "lo" }) + `<g data-part="mo"></g>` + L(k.ring(-104, 44, 3, 10.05, P, 20), { tone: "lo" }) });
  cyl(pc, -104, 44, 1.5, 10, 14, { tone: "mid", steps: 12, crease: "none" });
  [-120, -88].forEach((x) => cyl(pc, x, 44, 1.6, 0, 24, { tone: "mid", steps: 12, crease: "none" }));
  box(pc, { x: -121.8, y: 42.4, w: 35.6, d: 3.2, r: 0.4 }, 24, 2.4, { tone: "mid", steps: 2 }); // trave da mó
  cyl(pc, -116, 59, 0.8, 0, 8, { tone: "mid", steps: 10, crease: "none" });
  dial(pc, -116, 59, 8, 3, { count: 12, every: 3, needle: 0.31 }); // mostrador do céu
  // a prensa
  [[-80, 34], [-80, 56], [-56, 34], [-56, 56]].forEach(([x, y]) => cyl(pc, x, y, 1.6, 0, 26, { tone: "mid", steps: 12, crease: "none" }));
  box(pc, { x: -82, y: 32.4, w: 28, d: 3.2, r: 0.4 }, 26, 2.6, { tone: "mid", steps: 2 });
  box(pc, { x: -82, y: 54.4, w: 28, d: 3.2, r: 0.4 }, 26, 2.6, { tone: "mid", steps: 2 });
  box(pc, { x: -72, y: 32.4, w: 8, d: 25.2, r: 0.6 }, 26, 3, { tone: "mid", steps: 3, bevel: 0.4 }); // castelo do fuso
  cyl(pc, -68, 45, 3.6, 29, 2.2, { tone: "hi", steps: 24, inner: L(k.knurl(-68, 45, 3.6, 29.2, 31, 24, P, 0.3), { tone: "lo" }) }); // cabeça do fuso
  // bigorna e matriz do método: sete forças, doze casas, cinco aspectos
  const ANV = { x: -77, y: 38, w: 18, d: 14, r: 0.8 };
  box(pc, ANV, 0, 6, { tone: "mid", steps: 3, inner: L(k.sideSeam(ANV, 1.5, P, 3), { tone: "faint" }) });
  {
    const DIE = k.insetPlan(ANV, 2.2); const z = 7;
    const cx = -68, cy = 45;
    const t = k.radialTicks(cx, cy, 4.6, 12, 3, z, [0.6, 1.1], P);
    const forces = Array.from({ length: 7 }, (_, i) => { const a = (i / 7) * Math.PI * 2; return at([cx + Math.cos(a) * 2.6, cy + Math.sin(a) * 2.6, z]); });
    box(pc, DIE, 6, 1, { tone: "hi", steps: 3, crease: "lo", after: L(k.ring(cx, cy, 4.6, z, P, 32) + k.ring(cx, cy, 1.1, z, P, 12), { tone: "lo" }) + L(t.minor, { tone: "lo" }) + L(t.major, { tone: "mid" }) + D(forces, { size: 0.5, tone: "hi" }) });
    for (let i = 0; i < 5; i++) cyl(pc, -75.6 + i * 1.6, 39.6, 0.4, 7, 0.7, { tone: "hi", steps: 8, crease: "none" });
  }
  // a platina (move-se): é um grupo à parte
  const PLATEN = { x: -77.6, y: 37.4, w: 19.2, d: 15.2, r: 0.8 };
  const platenSvg = S(k.slabOf(PLATEN, 0, 3, P, 3, 0.5), { tone: "hi", inner: L(k.sideSeam(PLATEN, 1, P, 3), { tone: "faint" }) }) + S(k.cylinder(-68, 45, 1.3, 3, 18, P, 12), { tone: "mid", crease: "none" });
  put(pc, [-68, 45, 15], `<g data-part="platina" transform="${k.translateAlong(P, [0, 0, 14])}">${platenSvg}</g>`, 0.3);
  // bandeja de saída com três mapas-livro e as duas portas do fim do mapa
  box(pc, { x: -77, y: 58, w: 18, d: 10, r: 0.6 }, 0, 2, { tone: "lo", steps: 3 });
  book(pc, -74, 59.5, 2, 10.5, 7, 1.6); book(pc, -73.4, 59.9, 3.6, 10.5, 7, 1.6); book(pc, -74.3, 59.3, 5.2, 10.5, 7, 1.6);
  [[-73, 68.2], [-62, 68.2]].forEach(([x, y]) => { [x - 2, x + 2].forEach((px) => cyl(pc, px, y, 0.5, 0, 4.5, { tone: "hi", steps: 8, crease: "none" })); box(pc, { x: x - 1.6, y: y - 0.5, w: 3.2, d: 1, r: 0.1 }, 2, 2, { tone: "hi", steps: 2 }); });
  // estante dos nove complementos
  box(pc, { x: -50, y: 36, w: 3.2, d: 26, r: 0.3 }, 0, 1, { tone: "lo", steps: 2 });
  for (let i = 0; i < 9; i++) standing(pc, -49.6, 36.8 + i * 2.8, 1, 2.4, 2, 3.6 - (i > 1 && i < 7 ? 0.6 : 0), i < 2 ? "hi" : "mid");
  // o mapa impresso, embrulhado (parado)
  const PAC = { x: -134, y: 52, w: 10, d: 8, r: 0.5 };
  box(pc, PAC, 0, 5, { tone: "mid", steps: 2, inner: L(k.sideSeam(PAC, 2.5, P, 2), { tone: "faint" }), after: L(k.lineOnTop([-129, 52], [-129, 60], 5, P) + k.lineOnTop([-134, 56], [-124, 56], 5, P), { tone: "lo" }) });
  // o canal de retorno: os casos voltam ao estudo
  trough(pc, { x: -134, y: 40, w: 15, d: 8, r: 0.5 }, { axis: "x", flowDir: -1 });
  trough(pc, { x: -142, y: 16, w: 8, d: 32, r: 0.5 }, { axis: "y", flowDir: -1 });
  trough(pc, { x: -142, y: -18, w: 8, d: 34, r: 0.5 }, { axis: "y", flowDir: -1 });
  trough(pc, { x: -142, y: -52, w: 8, d: 34, r: 0.5 }, { axis: "y", flowDir: -1 });
  water(pc, [[-134, 44, 1.7], [-138, 44, 1.7], [-138, 48, 1.7]], [-137, 45, 1.9]);
  water(pc, [[-138, -52, 1.7], [-138, -54, 1.7]], [-138, -53, 1.9]);
}

// ================= A ESCOLA LITERASTRO =================
{
  const pc = "escola";
  trough(pc, { x: 37, y: -30, w: 37, d: 8, r: 0.5 }, { axis: "x" });
  const HOUSE = { x: 75, y: -93, w: 54, d: 40, r: 1 };
  // três portas e a campainha, desenhadas na face da frente
  const doors = rectOnFace("y", -53, 80, 86, 0, 9) + rectOnFace("y", -53, 92, 100, 0, 11) + rectOnFace("y", -53, 106, 114, 0, 11);
  const handles = D([at([84.8, -53, 4.5]), at([98.6, -53, 5.2]), at([112.6, -53, 5.2])], { size: 0.45, tone: "hi" });
  const bell = D([at([116.5, -53, 7.5])], { size: 0.55, tone: "hi" });
  // janelas na face lateral (+x), em duas fileiras
  let windows = "";
  for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) windows += rectOnFace("x", 129, -88 + c * 11, -83 + c * 11, 14 + r * 9, 20 + r * 9);
  box(pc, HOUSE, 0, 32, { tone: "mid", steps: 2, bevel: 0.8, inner: L(k.sideSeam(HOUSE, 12.5, P, 2), { tone: "faint" }), after: L(doors + windows, { tone: "lo" }) + handles + bell, ref: [75, -93, 16], bias: -3 });
  box(pc, { x: 73, y: -95, w: 58, d: 44, r: 1.2 }, 32, 2, { tone: "mid", steps: 2, ref: [73, -95, 33], bias: -2.5 }); // cornija
  {
    const TER = { x: 76, y: -92, w: 52, d: 38, r: 1 };
    let tiles = "";
    for (let y = -84; y <= -62; y += 7.5) tiles += k.lineOnTop([76, y], [128, y], 35, P);
    for (let x = 89; x <= 115; x += 13) tiles += k.lineOnTop([x, -92], [x, -54], 35, P);
    box(pc, TER, 34, 1, { tone: "lo", steps: 2, crease: "faint", ref: [76, -92, 34.5], bias: -2.4, after: L(tiles, { tone: "faint" }) + D(k.corners(TER, 2.4).map(([x, y]) => at([x, y, 35])), { size: 0.45, tone: "lo" }) }); // terraço
    const CLA = { x: 94, y: -84, w: 11, d: 9, r: 0.4 };
    box(pc, CLA, 35, 2.6, { tone: "mid", steps: 2, bevel: 0.3 }); // claraboia
    box(pc, k.insetPlan(CLA, 1.2), 37.6, 0.3, { tone: "lo", steps: 2, crease: "faint", after: L(k.lineOnTop([99.5, -82.8], [99.5, -75.8], 37.9, P), { tone: "faint" }) });
    cyl(pc, 121, -86, 2, 35, 6.5, { tone: "mid", steps: 16, inner: L(k.sideArc(121, -86, 2, 39.5, P, 12), { tone: "faint" }) }); // chaminé
    cyl(pc, 121, -86, 2.5, 41.5, 0.8, { tone: "hi", steps: 16 });
  }
  // a torre: cúpula, sino, relógio dos três tempos
  cyl(pc, 134, -88, 7, 0, 48, { tone: "hi", steps: 36, inner: L(k.sideArc(134, -88, 7, 12, P, 28) + k.sideArc(134, -88, 7, 36, P, 28), { tone: "faint" }), ref: [134, -88, 24], bias: -1 });
  cyl(pc, 134, -88, 7.8, 48, 1.6, { tone: "mid", steps: 36, ref: [134, -88, 49] });
  cyl(pc, 134, -88, 5.2, 49.6, 3, { tone: "hi", steps: 32, ref: [134, -88, 51] });
  cyl(pc, 134, -88, 2.6, 52.6, 2.6, { tone: "hi", steps: 20, ref: [134, -88, 54] });
  cyl(pc, 134, -88, 0.8, 55.2, 2.4, { tone: "hi", steps: 10, crease: "none", ref: [134, -88, 56] });
  box(pc, { x: 132.6, y: -82, w: 2.8, d: 1.4, r: 0.2 }, 43.4, 1.2, { tone: "mid", steps: 2 }); // suporte do sino
  cyl(pc, 134, -80.6, 2.1, 40.2, 3.2, { tone: "hi", steps: 18, inner: L(k.sideArc(134, -80.6, 2.1, 41, P, 14), { tone: "faint" }) }); // sino
  cyl(pc, 134, -80.6, 0.5, 39.4, 0.8, { tone: "hi", steps: 8, crease: "none" });
  {
    // relógio na face da torre voltada ao observador (+y): três ponteiros, diário, semanal, mensal
    const c = [134, -81, 30]; const r = 3.4;
    const ringD = k.sideRing(c, r, "y", P, 32);
    const hand = (a, len) => k.segment(c, [c[0] + Math.sin(a) * len, c[1], c[2] + Math.cos(a) * len], P);
    put(pc, [134, -81, 30], L(ringD, { tone: "lo" }) + L(hand(0.9, 2.8), { tone: "hi", free: "start" }) + L(hand(2.6, 2.2), { tone: "hi", free: "start" }) + L(hand(4.6, 1.5), { tone: "hi", free: "start" }) + D([at(c)], { size: 0.45, tone: "hi" }), 0.8);
  }
  // três degraus: Leitor (firme), Intérprete e Formador (guardados)
  box(pc, { x: 78, y: -53, w: 38, d: 3.5, r: 0.3 }, 0, 2, { tone: "mid", steps: 2, bevel: 0.4 });
  box(pc, { x: 80, y: -49.5, w: 34, d: 3, r: 0.3 }, 0, 1.2, { tone: "lo", steps: 2, crease: "none" });
  box(pc, { x: 82, y: -46.5, w: 30, d: 2.5, r: 0.3 }, 0, 0.6, { tone: "lo", steps: 2, crease: "none" });
  // pátio lajeado (WhatsApp)
  const PATIO = { x: 74, y: -44, w: 54, d: 26, r: 0.8 };
  box(pc, PATIO, 0, 1, { tone: "lo", steps: 2, crease: "none", ref: [74, -44, 0.5], bias: -1.5, after: D(k.dotGrid(78, -41, 12, 5, 4.4, 1, P), { size: 0.3, tone: "lo" }) });
  // bancos do auditório (Discord)
  [[80, -41], [94, -41], [80, -36], [94, -36]].forEach(([x, y]) => { box(pc, { x, y, w: 9, d: 2.4, r: 0.3 }, 3, 1, { tone: "hi", steps: 2 }); [x + 1, x + 8].forEach((px) => box(pc, { x: px - 0.5, y: y + 0.4, w: 1, d: 1.6, r: 0.1 }, 1, 2, { tone: "mid", steps: 1, crease: "none" })); });
  // púlpito dos Seminários com seis livros
  box(pc, { x: 106, y: -40, w: 8, d: 5, r: 0.4 }, 1, 8, { tone: "mid", steps: 2, bevel: 0.3 });
  for (let i = 0; i < 6; i++) standing(pc, 106.6 + i * 1.2, -39.6, 9, 0.9, 4.2, i < 4 ? 4.2 : 3.4, i < 4 ? "hi" : "lo");
  // mesa do Laboratório: a esfera das casas e cinco discos previstos
  box(pc, { x: 106, y: -31, w: 14, d: 10, r: 0.5 }, 1, 7, { tone: "mid", steps: 2, bevel: 0.4 });
  {
    const c = [113, -27, 11.5];
    cyl(pc, 113, -27, 1.2, 8, 2.4, { tone: "hi", steps: 10, crease: "none" }); // pé
    cyl(pc, 113, -27, 1.4, 10.4, 2.2, { tone: "hi", steps: 12, crease: "none" }); // globo
    put(pc, [113, -27, 12], L(k.ring(113, -27, 3.8, 11.5, P, 32), { tone: "hi" }) + L(k.sideRing(c, 3.8, "x", P, 32) + k.sideRing(c, 3.8, "y", P, 32), { tone: "mid" }), 0.6);
  }
  for (let i = 0; i < 5; i++) cyl(pc, 107.6 + i * 2.6, -22.6, 1.1, 8, 0.5, { tone: "lo", steps: 12, crease: "none" });
  // estante dos cinco cursos antigos e bandejas do material de apoio
  box(pc, { x: 116, y: -43, w: 10, d: 5, r: 0.4 }, 1, 12, { tone: "mid", steps: 2, bevel: 0.3 });
  [7, 6.2, 6.6, 5.4, 5.8].forEach((h, i) => standing(pc, 116.6 + i * 1.8, -42.6, 13, 1.4, 4.2, h, i % 2 ? "mid" : "hi"));
  for (let i = 0; i < 4; i++) box(pc, { x: 116.4 + (i % 2) * 0.4, y: -36, w: 6, d: 4.6, r: 0.3 }, 1 + i * 1.3, 1.2, { tone: i % 2 ? "mid" : "hi", steps: 2 });
  // secretaria, caixa-arquivo Telegram, caixote da biblioteca
  box(pc, { x: 78, y: -30, w: 10, d: 6, r: 0.4 }, 1, 6, { tone: "mid", steps: 2 });
  book(pc, 80.5, -28.6, 7, 5, 3.4, 1.1);
  const TEL = { x: 78, y: -23, w: 7, d: 5, r: 0.4 };
  box(pc, TEL, 1, 6, { tone: "mid", steps: 2, inner: L(k.sideSeam(TEL, 5.4, P, 2), { tone: "faint" }) });
  const CXT = { x: 88, y: -23.5, w: 7, d: 5.5, r: 0.4 };
  box(pc, CXT, 1, 8, { tone: "mid", steps: 2, inner: L(k.sideSeam(CXT, 3, P, 2) + k.sideSeam(CXT, 6, P, 2), { tone: "faint" }) });
  // placas do Regimento (cinco atos) e da Regra (nove regras)
  plaque(pc, { x: 100, y: -32, w: 0.8, d: 6, r: 0.1 }, 1, 7, 5, "right");
  plaque(pc, { x: 100, y: -24.5, w: 0.8, d: 5.5, r: 0.1 }, 1, 9, 9, "right");
  // brasão em estudo (medalhão) e tabuleta do site da Escola
  cyl(pc, 96.5, -20, 1.1, 1, 6, { tone: "mid", steps: 10, crease: "none" });
  cyl(pc, 96.5, -20, 3.2, 7, 1, { tone: "hi", steps: 28, after: L(k.ring(96.5, -20, 2.3, 8, P, 24), { tone: "lo" }) });
  cyl(pc, 124, -26, 0.8, 1, 10, { tone: "mid", steps: 10, crease: "none" });
  box(pc, { x: 121, y: -26.6, w: 6, d: 1.2, r: 0.2 }, 8, 4, { tone: "hi", steps: 2 });
}

// ================= O ACOMPANHAMENTO =================
{
  const pc = "acompanhamento";
  trough(pc, { x: 8, y: 6, w: 8, d: 36, r: 0.5 }, { axis: "y" });
  cyl(pc, 12, 52, 1.3, 0, 7, { tone: "mid", steps: 12, crease: "none" });
  cyl(pc, 12, 52, 8, 7, 1.2, { tone: "hi", steps: 40 });
  cyl(pc, 12, 52, 8.8, 8.2, 0.7, { tone: "lo", steps: 40, crease: "none", inner: L(k.sideArc(12, 52, 8.8, 8.5, P, 32), { tone: "faint" }) }); // a coberta
  dial(pc, 14, 52, 8.9, 2, { count: 1, every: 1, needle: 0.02, ticks: true }); // a hora
  [[12, 65], [-1, 52]].forEach(([x, y], i) => {
    cyl(pc, x, y, 0.8, 0, 5, { tone: "mid", steps: 10, crease: "none" });
    box(pc, { x: x - 2, y: y - 2, w: 4, d: 4, r: 0.4 }, 5, 0.8, { tone: "hi", steps: 2 });
    if (i === 0) box(pc, { x: x - 2, y: y + 1.2, w: 4, d: 0.8, r: 0.2 }, 5.8, 5, { tone: "hi", steps: 2 });
    else box(pc, { x: x - 2, y: y - 2, w: 0.8, d: 4, r: 0.2 }, 5.8, 5, { tone: "hi", steps: 2 });
  });
  cyl(pc, 25, 46, 0.8, 0, 9, { tone: "mid", steps: 10, crease: "none" });
  box(pc, { x: 23, y: 45.4, w: 4, d: 1.2, r: 0.2 }, 7, 3, { tone: "hi", steps: 2 }); // placa do nome, em branco
  [22, 25, 28].forEach((x) => cyl(pc, x, 59, 1, 0, 2.6, { tone: "mid", steps: 12 })); // fila de espera
  // a Conversa do Mapa: calha tracejada vinda da Oficina, portinhola meio aberta
  trough(pc, { x: -58, y: 60, w: 30, d: 6, r: 0.4 }, { axis: "x", wall: 2, wallW: 1, bed: 1.2, dry: true });
  trough(pc, { x: -28, y: 60, w: 30, d: 6, r: 0.4 }, { axis: "x", wall: 2, wallW: 1, bed: 1.2, dry: true });
  [-23.4, -16.6].forEach((y) => cyl(pc, -20, y + 86.4, 0.6, 0, 6, { tone: "hi", steps: 8, crease: "none" }));
  box(pc, { x: -20.5, y: 60.6, w: 1, d: 4.8, r: 0.1 }, 2.8, 3.6, { tone: "hi", steps: 2 });
}

// ================= A CASA DE MÁQUINAS: o governo =================
{
  const pc = "governo";
  const PISO = { x: 84, y: -8, w: 64, d: 66, r: 1 };
  box(pc, PISO, 0, 2, { tone: "mid", steps: 3, bevel: 0.6, ref: [84, -8, 1], bias: -4, after: L(k.planOutline(k.insetPlan(PISO, 2.5), 2, P, 3), { tone: "faint" }) });
  // armário Notion: doze gavetas, a Casa 10 aberta e acesa
  const CAB = { x: 128, y: -6, w: 18, d: 14, r: 0.6 };
  let drawers = "", handles = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) {
    const x0 = 129.6 + c * 5.6, z0 = 25.2 - r * 6.4;
    drawers += rectOnFace("y", 8, x0, x0 + 4.6, z0, z0 + 5.2);
    handles.push(at([x0 + 2.3, 8, z0 + 2.6]));
  }
  box(pc, CAB, 2, 30, { tone: "mid", steps: 2, bevel: 0.6, after: L(drawers, { tone: "lo" }) + D(handles, { size: 0.4, tone: "hi" }) });
  box(pc, { x: 129.6, y: 8, w: 4.6, d: 5, r: 0.2 }, 6, 5.2, { tone: "hi", lit: true, steps: 2 }); // Casa 10
  box(pc, { x: 140.8, y: 8, w: 4.6, d: 1.4, r: 0.2 }, 25.2, 5.2, { tone: "hi", steps: 2 }); // Casa 3
  box(pc, { x: 140.8, y: 8, w: 4.6, d: 1.4, r: 0.2 }, 12.4, 5.2, { tone: "hi", steps: 2 }); // Casa 9
  box(pc, { x: 135.2, y: 8, w: 4.6, d: 1.4, r: 0.2 }, 25.2, 5.2, { tone: "hi", steps: 2 }); // Casa 2
  // painel: placar, relógio da semana, roda de cores, catorze alavancas, seis chaves
  const PAN = { x: 86, y: -6, w: 38, d: 12, r: 0.8 };
  box(pc, PAN, 2, 10, { tone: "mid", steps: 3, bevel: 0.6, inner: L(k.sideSeam(PAN, 4, P, 3), { tone: "faint" }) });
  dial(pc, 91, -2, 12, 3.1, { count: 10, every: 5, needle: 0.26 * 0.75 - 0.375 }); // mapas: ~13 de 50
  dial(pc, 98.5, -2, 12, 3.1, { count: 10, every: 5, needle: 0.037 * 0.75 - 0.375 }); // Escola: 11 de 300
  dial(pc, 106, -2, 12, 3.1, { count: 10, every: 5, needle: 0.75 - 0.375 }); // acompanhamento: 10 de 10
  dial(pc, 114, -2, 12, 3.4, { count: 7, every: 7, needle: 0.86 }); // a semana: sete partes, domingo livre
  {
    const cx = 121.5, cy = -2, z = 12.8;
    const dots = [0, 120, 180, 240].map((deg, i) => { const a = (deg * Math.PI) / 180; return at([cx + Math.sin(a) * 2.4, cy - Math.cos(a) * 2.4, z]); });
    dial(pc, cx, cy, 12, 3.4, { count: 12, every: 12, ticks: true });
    put(pc, [cx, cy, 13], D(dots.slice(0, 3), { size: 0.6, tone: "hi" }) + D([dots[3]], { size: 0.7, tone: "hi" }) + L(k.lineOnTop([cx, cy - 2.4], [cx, cy + 2.4], z + 0.1, P), { tone: "lo" }), 0.4);
  }
  for (let i = 0; i < 14; i++) { const x = 88 + i * 1.55; cyl(pc, x, 3.4, 0.4, 12, 2.6 + (i % 2) * 0.5, { tone: "hi", steps: 8, crease: "none" }); cyl(pc, x, 3.4, 0.65, 14.6 + (i % 2) * 0.5, 0.7, { tone: "hi", steps: 8, crease: "none" }); }
  for (let i = 0; i < 6; i++) box(pc, { x: 111 + i * 2, y: 2.8, w: 1.3, d: 1.1, r: 0.2 }, 12, 1.3 + (i % 2) * 0.4, { tone: "hi", steps: 1, crease: "none" });
  // atas, caixa do dinheiro, pote da reserva, dois painéis
  book(pc, 86, 10, 2, 7, 5, 1.8, "hi");
  const CX = { x: 96, y: 10, w: 6, d: 5, r: 0.4 };
  box(pc, CX, 2, 4, { tone: "mid", steps: 2, after: L(k.planOutline({ x: 97.5, y: 12, w: 3, d: 1, r: 0.4 }, 6, P, 2), { tone: "lo" }) });
  cyl(pc, 107, 12.5, 2, 2, 5, { tone: "hi", steps: 18, inner: L(k.sideArc(107, 12.5, 2, 5.6, P, 14), { tone: "faint" }) });
  [112, 120].forEach((x) => box(pc, { x, y: 11, w: 7, d: 1.4, r: 0.2 }, 2, 5.4, { tone: "mid", steps: 2, after: L(rectOnFace("y", 12.4, x + 0.8, x + 6.2, 2.8, 6.6), { tone: "lo" }) }));
  // três lugares: fundador, Tiago, Claude (com a luz), e a pilha das oito rotinas
  cyl(pc, 90, 30, 3, 2, 5, { tone: "mid", steps: 24, inner: L(k.knurl(90, 30, 3, 2, 7, 20, P, 0.4), { tone: "faint" }) });
  cyl(pc, 100, 30, 2.4, 2, 5, { tone: "mid", steps: 20, inner: L(k.knurl(100, 30, 2.4, 2, 7, 16, P, 0.4), { tone: "faint" }) });
  box(pc, { x: 106, y: 28, w: 5, d: 4, r: 0.4 }, 2, 3, { tone: "hi", steps: 2, after: D([at([110, 31.4, 5])], { size: 0.55, tone: "hi", pulse: true }) });
  for (let i = 0; i < 8; i++) cyl(pc, 115 + (i % 2) * 0.3, 30, 1.6, 2 + i * 0.55, 0.5, { tone: i % 2 ? "mid" : "hi", steps: 14, crease: "none" });
  // luneta dos pares (aponta para fora)
  cyl(pc, 124, 36, 0.9, 2, 8, { tone: "mid", steps: 10, crease: "none" });
  box(pc, { x: 121, y: 35.1, w: 8, d: 1.8, r: 0.6 }, 9.6, 1.8, { tone: "hi", steps: 3 });
  cyl(pc, 121.5, 36, 0.5, 9, 3, { tone: "hi", steps: 8, crease: "none" });
  // prateleira das treze ferramentas; lata das quatro a aposentar
  box(pc, { x: 86, y: 46, w: 40, d: 4, r: 0.3 }, 2, 1, { tone: "lo", steps: 2 });
  for (let i = 0; i < 13; i++) cyl(pc, 88 + i * 3, 48, 1.1, 3, 2.6 + (i % 3) * 0.3, { tone: i % 2 ? "hi" : "mid", steps: 12 });
  cyl(pc, 134, 48, 2.6, 2, 3.6, { tone: "mid", steps: 20, inner: L(k.sideArc(134, 48, 2.6, 4.4, P, 16), { tone: "faint" }) });
  [[132.8, 47], [135.2, 47], [132.8, 49.2], [135.2, 49.2]].forEach(([x, y]) => cyl(pc, x, y, 0.5, 5.6, 1.2, { tone: "lo", steps: 8, crease: "none" }));
  // bandeja de entrada: cinco cartões do que falta decidir
  box(pc, { x: 134, y: 30, w: 12, d: 6, r: 0.4 }, 2, 1, { tone: "lo", steps: 2 });
  for (let i = 0; i < 5; i++) standing(pc, 135 + i * 2.2, 30.8, 3, 0.6, 4.4, 4.2 - (i % 2) * 0.4, "hi");
}

// ================= A ÁRVORE DA VIDA (pátio do governo) =================
{
  const pc = "governo";
  const cx = 58, cy = 42;
  cyl(pc, cx, cy, 7, 0, 1.4, { tone: "lo", steps: 36, inner: L(k.sideArc(cx, cy, 7, 0.7, P, 28), { tone: "faint" }) }); // canteiro
  cyl(pc, cx, cy, 1.5, 1.4, 9.6, { tone: "mid", steps: 14, crease: "none" }); // tronco
  [[6.5, 11, 3.2], [4.8, 14.2, 3], [3, 17.2, 2.6], [1.2, 19.8, 1.6]].forEach(([r, z, h], i) => cyl(pc, cx, cy, r, z, h, { tone: i === 3 ? "hi" : "mid", steps: 28, bevel: 0.4 })); // copa em quatro ramos
  [[cx - 9, cy + 1], [cx + 9, cy + 1]].forEach(([x, y]) => cyl(pc, x, y, 1, 0, 2.8, { tone: "mid", steps: 10 })); // dois marcos: raiz e tronco da árvore do governo
}

// ================= O GUARDADO E O ARQUIVO MORTO =================
{
  const pc = "guardado";
  const CH = { x: 44, y: -94, w: 22, d: 12, r: 0.8 };
  box(pc, CH, 0, 11, { tone: "mid", steps: 3, inner: L(k.sideSeam(CH, 3, P, 3), { tone: "faint" }) });
  box(pc, { x: 43, y: -95, w: 24, d: 14, r: 1 }, 11, 2.6, { tone: "mid", steps: 3, bevel: 0.5 });
  box(pc, { x: 54, y: -82.2, w: 2, d: 1.2, r: 0.3 }, 6, 2.6, { tone: "hi", steps: 2 }); // cadeado
  cyl(pc, 34, -90, 5.5, 0, 9, { tone: "mid", steps: 32, inner: L(k.sideArc(34, -90, 5.5, 4, P, 24), { tone: "faint" }) });
  cyl(pc, 34, -90, 6.1, 9, 1.3, { tone: "hi", steps: 32 }); // tampa selada
}

// ---------- ordem do pintor e SVG ----------
items.sort((a, b) => a.key - b.key);
const drawn = items.map((it, i) => `<g class="it" data-piece="${it.piece}" data-i="${i}">${it.svg}</g>`).join("");
const bead = `<g data-part="conta" style="display:none"><circle class="vs-bead-halo" r="3.2"/><circle class="vs-bead" r="1.5"/></g>`;
const svg = k.figureSvg({
  width: WIDTH, height: HEIGHT,
  label: "O engenho da Via Simbólica: um moinho de água de pedra sobre seis lajes. A água nasce na fonte dos estudos, desce a cascata das sete matérias, passa por três comportas, reparte-se em três canais gratuitos, junta-se no tanque do site e sai por três portas: a Oficina do mapa natal, a Escola LiterAstro e a mesa do acompanhamento. À direita, a casa de máquinas do governo; atrás, o baú do guardado.",
  body: [base.join(""), drawn, bead],
});

// ---------- rotas da conta (a ideia) ----------
const casc = []; for (let i = 0; i < 7; i++) { const h = 14 - i * 2; casc.push([-98 + i * 6, -72, h + 0.4], [-92 + i * 6, -72, h + 0.4]); }
const toSplit = [[-134, -72, 25.5], [-100, -72, 16.8], [-100, -72, 14.4], ...casc, [-56, -72, 1.9], [-10, -72, 1.9], [-8, -72, 7.5], [-4, -72, 7.5]];
const ROUTES = [
  { name: "oficina", pts: [...toSplit, [-3, -68.5, 7.5], [-3, -68, 1.9], [-3, -40, 1.9], [-3, -37.4, 4.6], [-30, -10, 4.6], [-37, -10, 1.9], [-68, -10, 1.9], [-68, 34, 1.9], [-90, 34, 1.9], [-104, 44, 10.6], [-80, 45, 10.6], [-68, 45, 7.6], [-68, 63, 7], [-80, 63, 7], [-104, 44, 10.6], [-120, 44, 1.9], [-138, 44, 1.9], [-138, -54, 1.9], [-138, -60, 16.9], [-134, -72, 25.5]],
    stages: [[0, "a ideia nasce no estudo"], [3, "desce as sete matérias"], [17, "passa pelas comportas: critério, fronteira, voz"], [22, "vira conteúdo no Instagram"], [24, "chega às páginas do site"], [27, "entra na Oficina: conhecer-se"], [30, "o céu é levantado na mó"], [32, "a prensa faz o mapa-livro"], [35, "o caso volta ao estudo"]] },
  { name: "escola", pts: [...toSplit, [21.5, -70, 7.5], [21.5, -68, 7.3], [21.5, -40, 7.3], [21.5, -37.4, 4.6], [30, -26, 4.6], [37, -26, 1.9], [72, -26, 1.9], [78, -26, 1.4], [96, -33, 1.4], [110, -37.5, 9.6]],
    stages: [[0, "a ideia nasce no estudo"], [3, "desce as sete matérias"], [17, "passa pelas comportas: critério, fronteira, voz"], [22, "vira carta: Correspondências às 18h"], [24, "chega às páginas do site"], [27, "entra na Escola: formar-se"], [29, "vira aula no Seminário"]] },
  { name: "acompanhamento", pts: [...toSplit, [-3, -68.5, 7.5], [-3, -68, 1.9], [-3, -40, 1.9], [-3, -37.4, 4.6], [12, 2.6, 4.6], [12, 6, 1.9], [12, 42, 1.9], [12, 48, 9.2]],
    stages: [[0, "a ideia nasce no estudo"], [3, "desce as sete matérias"], [17, "passa pelas comportas"], [22, "vira conteúdo no Instagram"], [24, "chega às páginas do site"], [27, "a terceira porta: ordenar-se (em espera)"]] },
];

const live = `
const P = ${JSON.stringify(P)};
const ROUTES = ${JSON.stringify(ROUTES)};
const FICHA = ${JSON.stringify(FICHA)};
const ORDER = FICHA.map((f) => f.id);
const stage = document.querySelector(".vs-stage");
const svg = stage.querySelector("svg");
const readout = document.querySelector("[data-readout]");
const ficha = document.querySelector("[data-ficha]");
const live = document.querySelector("[data-live]");
const still = matchMedia("(prefers-reduced-motion: reduce)");
const bead = svg.querySelector('[data-part="conta"]');
const beadDot = bead.querySelector(".vs-bead"), beadHalo = bead.querySelector(".vs-bead-halo");
const platen = svg.querySelector('[data-part="platina"]');
const mo = svg.querySelector('[data-part="mo"]');
const buttons = [...document.querySelectorAll(".vs-part")];
const nodes = [...svg.querySelectorAll(".it")];
let selected = null, hovering = null, touring = !still.matches, idleTimer = 0;
let frame = 0, last = 0, visible = false, clock = 0;
let route = 0, s = 0, speed = 30, stageText = "", holdAt = -1;
const platenZ = { at: 14, rate: 0 }; let platenTarget = 14, stamping = 0, moAngle = 0, loops = 0;
const lens = ROUTES.map((r) => { const out = [0]; for (let i = 1; i < r.pts.length; i++) { const [a, b] = [r.pts[i - 1], r.pts[i]]; out.push(out[i - 1] + Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])); } return out; });
function posAt(r, dist) {
  const L = lens[r], pts = ROUTES[r].pts; let i = 1; while (i < L.length - 1 && L[i] < dist) i++;
  const t = Math.min(1, Math.max(0, (dist - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1])));
  const a = pts[i - 1], b = pts[i];
  return { p: [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t], seg: i - 1 };
}
function fichaFor(id) {
  const f = FICHA.find((x) => x.id === id);
  if (!f) { ficha.innerHTML = '<p class="vs-ficha-lead">Passe o ponteiro ou escolha uma estação para ver todas as suas peças.</p>'; return; }
  ficha.innerHTML = '<p class="vs-ficha-lead"><span class="vs-num">' + f.num + '</span>' + f.name + ' <span class="vs-count">' + f.items.length + ' peças</span></p><p class="vs-ficha-note">' + f.note + '</p><ul>' + f.items.map((it) => '<li>' + it + '</li>').join("") + '</ul>';
}
function select(id, fromTour = false) {
  selected = id;
  nodes.forEach((n) => (id && n.dataset.piece === id ? n.setAttribute("data-on", "") : n.removeAttribute("data-on")));
  if (id) stage.setAttribute("data-focus", ""); else stage.removeAttribute("data-focus");
  buttons.forEach((b) => (b.dataset.part === id ? b.setAttribute("data-on", "") : b.removeAttribute("data-on")));
  fichaFor(id);
  const f = FICHA.find((x) => x.id === id);
  stage.setAttribute("aria-valuetext", f ? f.num + " " + f.name + ": " + f.items.length + " peças" : "Nenhuma estação escolhida");
  if (!fromTour) live.textContent = f ? f.name : "";
  say();
}
function say() {
  const f = FICHA.find((x) => x.id === selected);
  const text = f ? f.num + " · " + f.name + " · " + f.items.length + " peças" : (stageText || "o engenho da Via Simbólica");
  if (readout.textContent !== text) readout.textContent = text;
}
function steer(fn) { touring = false; clearTimeout(idleTimer); fn(); idleTimer = setTimeout(() => { if (!still.matches) { touring = true; run(); } }, 4200); run(); }
function draw() {
  const { p, seg } = posAt(route, s);
  const [x, y] = iso(p, P);
  bead.style.display = "";
  beadDot.setAttribute("cx", x); beadDot.setAttribute("cy", y); beadHalo.setAttribute("cx", x); beadHalo.setAttribute("cy", y);
  const st = ROUTES[route].stages; let text = st[0][1]; for (const [i, t] of st) if (seg >= i) text = t;
  stageText = text;
  if (!selected) say();
  platen.setAttribute("transform", translateAlong(P, [0, 0, platenZ.at]));
  const t = radialTicks(-104, 44, 12, 8, 2, 10.05, [2.6, 4.6], P, moAngle);
  mo.innerHTML = lineSvg(t.minor, { tone: "lo" }) + lineSvg(t.major, { tone: "mid" });
}
function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 30) : 1 / 60; last = now; clock += dt;
  const calm = still.matches;
  const total = lens[route][lens[route].length - 1];
  if (holdAt > 0) { holdAt -= dt; } else { s += speed * dt; }
  const { seg } = posAt(route, s);
  // a prensa bate quando a conta chega à bigorna
  if (route === 0 && seg === 32 && stamping === 0) { stamping = 1; platenTarget = 7.8; holdAt = 0.9; }
  if (stamping === 1 && holdAt <= 0.3) { platenTarget = 14; stamping = 2; }
  if (s >= total + 6) { s = 0; stamping = 0; loops++; route = loops % ROUTES.length; }
  const stiff = 260, drag = calm ? 2 * Math.sqrt(260) : 20;
  for (let i = 0; i < 4; i++) { platenZ.rate += ((platenTarget - platenZ.at) * stiff - platenZ.rate * drag) * dt / 4; platenZ.at += platenZ.rate * dt / 4; }
  if (Math.abs(platenTarget - platenZ.at) < 0.01 && Math.abs(platenZ.rate) < 0.01) { platenZ.at = platenTarget; platenZ.rate = 0; }
  moAngle += dt * (route === 0 && seg >= 29 && seg <= 34 ? 1.6 : 0.25);
  if (touring && !calm) { const k2 = Math.floor(clock / 3.4) % (ORDER.length + 1); const id = k2 === ORDER.length ? null : ORDER[k2]; if (id !== selected) select(id, true); }
  draw();
  frame = visible && !calm ? requestAnimationFrame(tick) : 0;
}
const run = () => { if (!frame && visible) { last = 0; frame = requestAnimationFrame(tick); } };
new IntersectionObserver((entries) => { visible = entries[entries.length - 1].isIntersecting; if (visible) run(); }, { rootMargin: "120px 0px" }).observe(stage);
nodes.forEach((n) => {
  n.addEventListener("pointerenter", () => steer(() => select(n.dataset.piece)));
  n.addEventListener("click", () => steer(() => select(n.dataset.piece)));
});
svg.addEventListener("pointerleave", () => { if (!buttons.some((b) => b.matches(":hover"))) steer(() => select(selected)); });
buttons.forEach((b) => { b.addEventListener("pointerenter", () => steer(() => select(b.dataset.part))); b.addEventListener("click", () => steer(() => select(b.dataset.part))); b.addEventListener("focus", () => steer(() => select(b.dataset.part))); });
stage.addEventListener("keydown", (e) => {
  const here = Math.max(0, ORDER.indexOf(selected));
  let to = null;
  if (e.key === "ArrowRight" || e.key === "ArrowDown") to = ORDER[(here + 1) % ORDER.length];
  if (e.key === "ArrowLeft" || e.key === "ArrowUp") to = ORDER[(here - 1 + ORDER.length) % ORDER.length];
  if (e.key === "Home") to = ORDER[0];
  if (e.key === "End") to = ORDER[ORDER.length - 1];
  if (/^[0-9]$/.test(e.key)) to = ORDER[(Number(e.key) + 9) % 10];
  if (e.key === "Escape") { e.preventDefault(); steer(() => select(null)); return; }
  if (to === null) return;
  e.preventDefault(); steer(() => select(to));
});
stage.addEventListener("focus", () => { const f = FICHA.find((x) => x.id === selected); live.textContent = f ? f.name : "o engenho da Via Simbólica"; });
if (still.matches) { touring = false; s = lens[0][lens[0].length - 1] * 0.62; }
fichaFor(null);
draw();
if (still.matches) { stage.setAttribute("data-still", ""); }
`;

// ---------- card, legenda, ficha completa ----------
const parts = FICHA.map((f) => `<button type="button" class="vs-part" data-part="${f.id}"><span class="vs-num">${f.num}</span>${f.name}</button>`).join("");
const fichaAll = FICHA.map((f) => `<section class="vs-sec"><h3><span class="vs-num">${f.num}</span>${f.name}</h3><p class="vs-sec-note">${f.note}</p><ul>${f.items.map((i) => `<li>${i}</li>`).join("")}</ul></section>`).join("");
const corners = `<div class="iso-plate-corners" aria-hidden="true"><span class="iso-plate-corner" data-corner="fig">Fig 1</span><span class="iso-plate-corner" data-corner="title">O engenho da Via Simbólica</span><span class="iso-plate-corner" data-corner="hint">Passe o ponteiro pelas estações · setas e números pelo teclado</span><span class="iso-plate-corner" data-corner="readout" data-readout>o engenho da Via Simbólica</span></div>`;
const stageHtml = `<div class="vs-stage" tabindex="0" role="slider" aria-label="O engenho da Via Simbólica. Setas, Home, End e os números de 1 a 0 escolhem uma estação; Escape solta." aria-valuemin="0" aria-valuemax="10" aria-valuenow="0" aria-valuetext="Nenhuma estação escolhida">${svg}<span class="vs-live" aria-live="polite" data-live></span></div>`;
const caption = "A Via Simbólica, desenhada como um engenho de água sobre seis lajes de pedra, as seis camadas da instituição. A água é a ideia: nasce na fonte dos estudos, desce a cascata das sete matérias, passa pelas comportas do critério, da fronteira e da voz, reparte-se nos três canais gratuitos e junta-se no tanque do site. Dali saem as três portas pagas: a Oficina, onde a mó levanta o céu e a prensa imprime o mapa-livro; a Escola LiterAstro, com a sua torre, o pátio e o púlpito dos Seminários; e a mesa do acompanhamento, ainda coberta. A casa de máquinas, à direita, é o governo. O baú guarda o que espera a sua hora. Tudo o que está nos documentos de 18 de dezembro de 2026 tem uma peça aqui; a ficha abaixo diz qual.";
const figure = `<figure class="iso-figure vs"><div class="iso-plate">${corners}${stageHtml}</div><figcaption class="iso-legend"><span class="vs-parts">${parts}</span><div class="vs-ficha" data-ficha></div><span class="iso-caption">${caption}</span></figcaption></figure>`;
const header = `<header class="vs-head"><p class="vs-kicker">Via Simbólica · esquema de 18 de dezembro de 2026 · <a class="vs-theme" href="${theme === "light" ? "noite.html" : "index.html"}">${theme === "light" ? "ver em noite" : "ver em papel"}</a></p><h1>O engenho da Via Simbólica</h1><p class="vs-sub">Tudo o que a casa é, tal como está nos documentos do Notion e nos artefatos, numa única máquina. Cada estação é uma parte da Via; cada peça, um elemento dos documentos.</p></header>`;
const inventory = `<section class="vs-inv"><h2>A ficha completa: toda peça e o que ela é</h2><p class="vs-inv-lead">A lista segue a ordem da água: da fonte ao governo. O que está decidido aparece como decidido; o que está em aberto, como em aberto. Números e preços são os de dezembro de 2026.</p>${fichaAll}</section>`;

const b64 = (f) => readFileSync(join(HERE, "..", "..", "assets", "fontes", f)).toString("base64");
const CSS = `
@font-face{font-family:"Chillax";src:url(data:font/woff2;base64,${b64("Chillax-Variable.woff2")}) format("woff2");font-weight:200 700;font-display:swap}
@font-face{font-family:"Satoshi";src:url(data:font/woff2;base64,${b64("Satoshi-Variable.woff2")}) format("woff2");font-weight:300 900;font-display:swap}
` + readFileSync(join(HERE, "engenho.css"), "utf8");

const body = `<style>${CSS}</style>${header}${figure}${inventory}`;
const out = theme === "light" ? "index.html" : "noite.html";
const search = `<meta name="claude:search" content="Esquema interativo da Via Simbólica inteira, desenhado como um engenho de água isométrico sobre seis lajes de pedra: fonte dos estudos, cascata das sete matérias, comportas, canais gratuitos, tanque do site, Oficina do mapa natal, Escola LiterAstro, mesa do acompanhamento, casa de máquinas do governo e baú do guardado. Passe o ponteiro ou use o teclado para acender cada estação e ler a sua ficha; abaixo, o inventário completo de todas as peças e o que cada uma é. Também chamado de mapa, organograma ou anatomia da Via Simbólica.">`;
let page = k.pageHtml({ title: "O engenho da Via Simbólica", theme, body, script: kitScript() + live, width: 980 }).replace('<html lang="en">', '<html lang="pt-BR">');
page = page.replace(/(<title>[^<]*<\/title>)/, `$1${search}`);
writeFileSync(join(HERE, out), page);
console.log("wrote", out, "·", items.length, "peças", "·", base.length, "da base");
