// Fretboard Trainer · the four Examples (Help) as a pure step from one state to the next, so Help and the starter saved
// views (v0.54, TC 29 Nov: they appear in Saved on first run and stay in Help) give the same view.
// An Example sets trainer state only, Strings included; Labels, View and Other notes stay (UX-15, decision 13 = a). A chosen
// path goes, as on any Key or Position change (Build B). st: { top, cfg, ch, md, at }, as url.js reads it.
import { normSpell } from "../../core/spelling.js";

export const EXAMPLES = [["interlock", "All five positions"], ["chordtones", "Chord tones in the scale"], ["dom7", "♭7 of a dominant 7th"], ["walk", "Chords in the key"]];

export function exampleState(st, p) {
  const c = st.cfg;
  const at = { ...st.at, pid: null, pstep: 0 };
  const to = (cfg, isolate, page, cshow = st.top.cshow) => ({ ...st, top: { ...st.top, isolate, page, cshow }, cfg: normSpell(cfg), at });
  if (p === "interlock") return to({ ...c, scope: "pentatonic", pos: "all", strGroup: null, focus: [] }, false, "scale");
  if (p === "chordtones") return to({ ...c, scope: "scale", pos: null, strGroup: null, focus: [] }, true, "scale");
  if (p === "dom7") return to({ ...c, arpMode: "quality", arp: "dom7", tonality: "major", keyMode: "major", root: c.keyRoot, pos: null, strGroup: null, focus: [10] }, false, "chord", "all");
  if (p === "walk") return to({ ...c, arpMode: "diatonic", diaLabel: "key", arp: "triad", tonality: c.keyMode, root: c.keyRoot, pos: null, strGroup: null, focus: [] }, false, "chord", "all");
  return st;
}
