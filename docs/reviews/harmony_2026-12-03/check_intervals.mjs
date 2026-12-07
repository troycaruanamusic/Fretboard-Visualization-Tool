// Harmony · Intervals check (3 Dec 2026). Runs the mock-up's interval engine (harness intervals.js) against TC's corrected
// workbook (concept doc §6, fixes 1–9) and against an independent brute-force model for every key, both modes, every
// interval and string pair. Usage: node check_intervals.mjs <scratch repo root with the harness applied>
import path from "node:path";
const ROOT = path.resolve(process.argv[2] || ".");
const { intervalWalk, intervalAll, INT_PAIRS } = await import(path.join(ROOT, "apps/fretboard/intervals.js"));
const { STANDARD: T } = await import(path.join(ROOT, "apps/fretboard/tunings.js"));
const { MODE_IV } = await import(path.join(ROOT, "core/scales.js"));
const { keySpelling } = await import(path.join(ROOT, "core/spelling.js"));
const { DIATONIC } = await import(path.join(ROOT, "core/chords.js"));
const uni = (s) => s.replace(/#/g, "♯").replace(/b/g, "♭");
const strip = (rn) => rn.replace("°", "");
let fails = 0, checks = 0;
const ok = (c, msg) => { checks++; if (!c) { fails++; console.log("FAIL " + msg); } };

// Workbook blocks: [name, key pc, mode, n, kind, pair or null, lo, hi, list]
const KEY = { C: 0, E: 4, G: 7, A: 9 };
const WB = [
 ["3rds G shape · G", "G", 3, "box", 0, 5, "6/2+5/0 F♯–A vii · 6/3+5/2 G–B I · 6/5+5/3 A–C ii · 5/2+4/0 B–D iii · 5/3+4/2 C–E IV · 5/5+4/4 D–F♯ V · 4/2+3/0 E–G vi · 4/4+3/2 F♯–A vii · 3/0+2/0 G–B I · 3/2+2/1 A–C ii · 3/4+2/3 B–D iii · 2/1+1/0 C–E IV · 2/3+1/2 D–F♯ V · 2/5+1/3 E–G vi"],
 ["3rds G shape · A", "A", 3, "box", 0, 10, "6/2+5/0 F♯–A vi · 6/4+5/2 G♯–B vii · 6/5+5/4 A–C♯ I · 5/2+4/0 B–D ii · 5/4+4/2 C♯–E iii · 5/5+4/4 D–F♯ IV · 4/2+3/1 E–G♯ V · 4/4+3/2 F♯–A vi · 4/6+3/4 G♯–B vii · 3/2+2/2 A–C♯ I · 3/4+2/3 B–D ii · 3/6+2/5 C♯–E iii · 2/3+1/2 D–F♯ IV · 2/5+1/4 E–G♯ V · 2/7+1/5 F♯–A vi · 2/9+1/7 G♯–B vii · 2/10+1/9 A–C♯ I"],
 ["3rds C shape · C", "C", 3, "box", 0, 6, "6/3+5/2 G–B V · 6/5+5/3 A–C vi · 5/2+4/0 B–D vii · 5/3+4/2 C–E I · 5/5+4/3 D–F ii · 4/2+3/0 E–G iii · 4/3+3/2 F–A IV · 3/0+2/0 G–B V · 3/2+2/1 A–C vi · 3/4+2/3 B–D vii · 2/1+1/0 C–E I · 2/3+1/1 D–F ii · 2/5+1/3 E–G iii · 2/6+1/5 F–A IV"],
 ["3rds A shape · A", "A", 3, "box", 2, 10, "3/2+2/2 A–C♯ I · 3/4+2/3 B–D ii · 3/6+2/5 C♯–E iii · 2/3+1/2 D–F♯ IV · 2/5+1/4 E–G♯ V · 2/7+1/5 F♯–A vi · 2/9+1/7 G♯–B vii · 2/10+1/9 A–C♯ I"],
 ["3rds E shape · E", "E", 3, "box", 0, 6, "4/2+3/1 E–G♯ I · 4/4+3/2 F♯–A ii · 4/6+3/4 G♯–B iii · 3/2+2/2 A–C♯ IV · 3/4+2/4 B–D♯ V · 2/2+1/0 C♯–E vi · 2/4+1/2 D♯–F♯ vii · 2/5+1/4 E–G♯ I"],
 ["3rds E shaped box · A", "A", 3, "box", 3, 10, "4/7+3/6 A–C♯ I · 3/4+2/3 B–D ii · 3/6+2/5 C♯–E iii · 3/7+2/7 D–F♯ IV · 2/5+1/4 E–G♯ V · 2/7+1/5 F♯–A vi · 2/9+1/7 G♯–B vii · 2/10+1/9 A–C♯ I"],
 ["6ths G · G", "G", 6, "box", 0, 4, "5/2+3/0 B–G I · 5/3+3/2 C–A ii · 4/0+2/0 D–B iii · 4/2+2/1 E–C IV · 4/4+2/3 F♯–D V · 3/0+1/0 G–E vi · 3/2+1/2 A–F♯ vii · 3/4+1/3 B–G I"],
 ["6ths C · pair 2–4", "C", 6, "walk:24", 0, 21, "4/2+2/1 E–C I · 4/3+2/3 F–D ii · 4/5+2/5 G–E iii · 4/7+2/6 A–F IV · 4/9+2/8 B–G V · 4/10+2/10 C–A vi · 4/12+2/12 D–B vii · 4/14+2/13 E–C I"],
 ["6ths C · pair 1–3", "C", 6, "walk:13", 0, 21, "3/9+1/8 E–C I · 3/10+1/10 F–D ii · 3/12+1/12 G–E iii · 3/14+1/13 A–F IV · 3/16+1/15 B–G V · 3/17+1/17 C–A vi · 3/19+1/19 D–B vii · 3/21+1/20 E–C I"],
 ["6ths C · pair 3–5", "C", 6, "walk:35", 0, 21, "5/7+3/5 E–C I · 5/8+3/7 F–D ii · 5/10+3/9 G–E iii · 5/12+3/10 A–F IV · 5/14+3/12 B–G V · 5/15+3/14 C–A vi · 5/17+3/16 D–B vii · 5/19+3/17 E–C I"],
];
const parse = (s) => s.split(" · ").map((t) => { const m = /^(\d)\/(\d+)\+(\d)\/(\d+) (\S+)–(\S+) (\S+)$/.exec(t.trim()); return { s1: +m[1], f1: +m[2], s2: +m[3], f2: +m[4], n1: m[5], n2: m[6], rn: m[7] }; });
const sig = (p) => `${p.cells[0].s + 1}/${p.cells[0].f}+${p.cells[1].s + 1}/${p.cells[1].f}`;
let wbPairs = 0;
for (const [name, key, n, kind, lo, hi, list] of WB) {
  const kr = KEY[key], sp = keySpelling(kr, "major"), want = parse(list);
  const nm = (pc) => uni(sp[pc].name);
  if (kind === "box") {
    const got = intervalAll(T, kr, "major", n, lo, hi);
    const by = new Map(got.map((p) => [sig(p), p]));
    for (const w of want) {
      wbPairs++;
      const p = by.get(`${w.s1}/${w.f1}+${w.s2}/${w.f2}`);
      ok(p && strip(p.rn) === w.rn && nm(p.lpc) === w.n1 && nm(p.upc) === w.n2, `${name}: ${w.s1}/${w.f1}+${w.s2}/${w.f2} ${w.n1}–${w.n2} ${w.rn} → ${p ? `${nm(p.lpc)}–${nm(p.upc)} ${p.rn}` : "missing"}`);
    }
  } else {
    const pair = kind.split(":")[1];
    const got = intervalWalk(T, kr, "major", n, pair);
    ok(got.length === want.length, `${name}: ${got.length} pairs`);
    want.forEach((w, i) => { wbPairs++; const p = got[i]; ok(p && sig(p) === `${w.s1}/${w.f1}+${w.s2}/${w.f2}` && strip(p.rn) === w.rn && nm(p.lpc) === w.n1 && nm(p.upc) === w.n2, `${name} #${i + 1}: want ${w.s1}/${w.f1}+${w.s2}/${w.f2} ${w.rn}, got ${p ? sig(p) + " " + p.rn : "none"}`); });
  }
}

// Independent model: every two-note shape on the interval's string pairs, frets 0–21, both notes in the key, the right
// letter distance and size; numeral by the lower note (3rds, 4ths, 10ths) or by the upper note (6ths, decision 68).
const STEP = { 3: 2, 4: 3, 6: 5, 10: 2 }, SIZE = { 3: [3, 4], 4: [5, 6], 6: [8, 9], 10: [15, 16] };
let allPairs = 0, walks = 0;
for (const mode of ["major", "minor"]) for (let kr = 0; kr < 12; kr++) {
  const sc = MODE_IV[mode === "major" ? "ionian" : "aeolian"].map((x) => (kr + x) % 12);
  for (const n of [3, 4, 6, 10]) {
    const brute = new Set();
    for (const pair of INT_PAIRS[n]) {
      const sl = +pair[1] - 1, sh = +pair[0] - 1;
      for (let f1 = 0; f1 <= 21; f1++) for (let f2 = 0; f2 <= 21; f2++) {
        const a = T.openAbs[sl] + f1, b = T.openAbs[sh] + f2, ia = sc.indexOf(a % 12), ib = sc.indexOf(b % 12);
        if (ia < 0 || ib < 0 || b <= a || (ib - ia + 7) % 7 !== STEP[n] || !SIZE[n].includes(b - a)) continue;
        brute.add(`${sl + 1}/${f1}+${sh + 1}/${f2}:${n === 6 ? ib : ia}`);
      }
    }
    const got = new Set(intervalAll(T, kr, mode, n, 0, 21).map((p) => `${sig(p)}:${p.k}`));
    allPairs += brute.size;
    ok(got.size === brute.size && [...brute].every((x) => got.has(x)), `All ${mode} ${kr} ${n}: engine ${got.size}, model ${brute.size}`);
    // Walks: eight pairs, each in the model's set (octave drop aside), I first and last, climbing, I at its lowest place.
    for (const pair of INT_PAIRS[n]) {
      walks++;
      const w = intervalWalk(T, kr, mode, n, pair);
      ok(w.length === 8 && w[0].k === 0 && w[7].k === 0 && w.every((p, i) => p.k === i % 7), `walk order ${mode} ${kr} ${n} ${pair}`);
      ok(w.every((p) => brute.has(`${sig(p)}:${p.k}`)), `walk pairs in model ${mode} ${kr} ${n} ${pair}`);
      const lowest = [...brute].filter((x) => x.endsWith(":0") && x.startsWith(`${pair[1]}/`)).map((x) => +x.split("+")[0].split("/")[1]);
      ok(w[0].frets[0] === Math.min(...lowest), `walk I lowest ${mode} ${kr} ${n} ${pair}: ${w[0].frets[0]} vs ${Math.min(...lowest)}`);
      const drops = w.filter((p, i) => i > 0 && p.cells[0].f < w[i - 1].cells[0].f).length;
      ok(drops <= 1, `walk climbs ${mode} ${kr} ${n} ${pair}: ${drops} drops`);
    }
  }
}
console.log(`${checks} checks, ${fails} failed · workbook pairs ${wbPairs} · model pairs ${allPairs} (12 keys × 2 modes × 4 intervals, frets 0–21) · walks ${walks}`);
process.exit(fails ? 1 : 0);
