// Shared core · saved views (v0.54, BACKLOG §2, review §5.3). A saved view is the query string the app already writes to its
// address (so it reopens after an update for the same reason an old link does), plus a name, an optional note and the date
// it was saved. Kept in this browser only (localStorage, beside the theme), in the list's order, newest saved first. A file
// moves them between browsers: export writes them all; import adds, never replaces, and skips a view already in the list.
// No accounts, no sync. The app supplies canon (a query string → the form the app writes, "" when nothing in it was read),
// so two links to the same view compare equal and a file's junk is not added.

export const SAVED_MAX = 500;
export const NAME_MAX = 80;
export const NOTE_MAX = 280;
const FILE_KIND = "saved-views";
const FILE_V = 1;

const str = (v, max) => (typeof v === "string" ? v.replace(/\s+/g, " ").trim().slice(0, max) : "");
// A real calendar day (2026-02-30 is not one), or null.
const dayOf = (d) => {
  const m = typeof d === "string" && /^(\d{4})-(\d{2})-(\d{2})/.exec(d);
  if (!m) return null;
  const t = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return t.getUTCMonth() === +m[2] - 1 && t.getUTCDate() === +m[3] ? m[0] : null;
};
export const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
let seq = 0;
export const newId = () => Date.now().toString(36) + (seq++).toString(36) + Math.random().toString(36).slice(2, 6);

// One view, checked: { id, name, note, q, date }, or null when its link holds nothing the app reads. A missing name takes
// fallback; a missing or unreadable date takes today.
export function cleanView(v, canon, fallback = "Saved view") {
  if (!v || typeof v !== "object" || typeof v.q !== "string" || v.q.length > 4000) return null;
  const raw = v.q.trim().replace(/^\?/, "");
  const q = canon(raw ? "?" + raw : "");
  if (raw && !q) return null;
  return { id: typeof v.id === "string" && /^[a-z0-9]{4,40}$/.test(v.id) ? v.id : newId(), name: str(v.name, NAME_MAX) || fallback, note: str(v.note, NOTE_MAX), q, date: dayOf(v.date) || today() };
}

// The stored list: { views, seeded } (seeded: the starter views were offered once, so deleting them is final), or null on
// a browser that has never stored any.
export function readSaved(key, canon) {
  let raw = null;
  try { raw = window.localStorage.getItem(key); } catch (e) { return { views: [], seeded: true, off: true }; }
  if (raw === null) return null;
  try {
    const d = JSON.parse(raw);
    const views = (Array.isArray(d.views) ? d.views : []).map((v) => cleanView(v, canon)).filter(Boolean).slice(0, SAVED_MAX);
    return { views, seeded: d.seeded !== false };
  } catch (e) { return { views: [], seeded: true }; }
}
// Writes the list; false when the browser keeps nothing (storage off or full).
export function writeSaved(key, views) {
  try { window.localStorage.setItem(key, JSON.stringify({ v: FILE_V, seeded: true, views })); return true; } catch (e) { return false; }
}

// List edits: each returns a new list.
export const addView = (views, v) => (views.length >= SAVED_MAX ? views : [v, ...views]);
export const deleteView = (views, id) => views.filter((v) => v.id !== id);
export function restoreView(views, v, at) { const n = views.filter((x) => x.id !== v.id); n.splice(Math.max(0, Math.min(at, n.length)), 0, v); return n; }
export function moveView(views, id, d) {
  const i = views.findIndex((v) => v.id === id), j = i + d;
  if (i < 0 || j < 0 || j >= views.length) return views;
  const n = views.slice();
  [n[i], n[j]] = [n[j], n[i]];
  return n;
}
export const renameView = (views, id, name, note) => views.map((v) => (v.id === id ? { ...v, name: str(name, NAME_MAX) || v.name, note: str(note, NOTE_MAX) } : v));

// The file: every view in list order, with the app's name and the date. Views hold musical settings, and a name and note
// only if one was typed.
export function exportText(views, app) {
  return JSON.stringify({ app, kind: FILE_KIND, v: FILE_V, exported: today(), views: views.map(({ name, note, q, date }) => ({ name, note, q, date })) }, null, 1) + "\n";
}
export const exportName = (slug) => `${slug}-saved-views-${today()}.json`;

// Import: the file's views are added after the list's own, in the file's order. A view whose link and name match one
// already in the list (or earlier in the file) is skipped; so is one the app cannot read, and any past SAVED_MAX.
// Returns { views, added, same, bad, over } or { error } when the file is not a saved-views file.
export function importText(views, text, canon) {
  let d;
  try { d = JSON.parse(text); } catch (e) { return { error: "not a saved-views file" }; }
  const list = Array.isArray(d) ? d : d && Array.isArray(d.views) && (d.kind === undefined || d.kind === FILE_KIND) ? d.views : null;
  if (!list) return { error: "not a saved-views file" };
  const keyOf = (v) => v.q + "\n" + v.name.toLowerCase();
  const have = new Set(views.map(keyOf));
  const out = views.slice();
  let added = 0, same = 0, bad = 0, over = 0;
  for (const raw of list) {
    const v = cleanView({ ...(raw && typeof raw === "object" ? raw : {}), id: undefined }, canon);
    if (!v) { bad++; continue; }
    if (have.has(keyOf(v))) { same++; continue; }
    if (out.length >= SAVED_MAX) { over++; continue; }
    have.add(keyOf(v));
    out.push(v);
    added++;
  }
  return { views: out, added, same, bad, over };
}
