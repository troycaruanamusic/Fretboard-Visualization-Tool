// Shared core · dot palette (v0.55, BACKLOG §1 item 5, review §6.1; mock-up docs/reviews/CVD_CAGED_Mockup_2026-11-29.md).
// Colour-blind swaps the five CAGED colours for a set that stays apart under red-green and blue-yellow colour-vision loss,
// one set for all four themes. Stored per browser, not in the link, as Theme and Hand (HANDOFF §4 item 18 b, TC 29 Nov): a
// colour-vision need belongs to the reader, so a shared link opens in each reader's own palette. Applied to
// <html data-dots="cb">; design.css swaps the --c-* and --h-* values there, so every place that draws a CAGED colour follows
// (item 21 a). The default palette is unchanged.
// v0.57 (TC 30 Nov, HANDOFF §4 items 31 and 36): shown as Settings → CAGED colors: Standard · Color-safe (was the Dot colour
// cell "Colour-blind"); the stored value "cb" and the attribute are unchanged, so a stored choice still applies.
export const PALETTES = [["standard", "Standard"], ["cb", "Color-safe"]];
export const PALETTE_DEFAULT = "standard";
const KEY = "ft:dots";
const known = (p) => PALETTES.some(([k]) => k === p);
export function storedPalette() {
  try { const p = window.localStorage.getItem(KEY); return known(p) ? p : PALETTE_DEFAULT; } catch (e) { return PALETTE_DEFAULT; }
}
export function applyPalette(p, save = true) {
  const name = known(p) ? p : PALETTE_DEFAULT;
  if (name === "cb") document.documentElement.dataset.dots = "cb";
  else delete document.documentElement.dataset.dots;
  if (save) try { name === PALETTE_DEFAULT ? window.localStorage.removeItem(KEY) : window.localStorage.setItem(KEY, name); } catch (e) { /* storage unavailable */ }
  return name;
}
