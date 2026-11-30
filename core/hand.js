// Shared core · handedness (v0.52, BACKLOG §1 item 2, review §6.2). Left-handed mirrors the fret axis of every neck: the nut
// on the right, frets rising to the left; strings keep their rows and numbers. Stored per browser, not in the link, as Theme,
// and applied to <html data-hand>; design.css mirrors every element with the .neck class (a neck's scroll box).
export const HANDS = [["right", "Right-handed", "nut on the left"], ["left", "Left-handed", "nut on the right"]];
export const HAND_DEFAULT = "right";
const KEY = "ft:hand";
const known = (h) => HANDS.some(([k]) => k === h);
export function storedHand() {
  try { const h = window.localStorage.getItem(KEY); return known(h) ? h : HAND_DEFAULT; } catch (e) { return HAND_DEFAULT; }
}
export function applyHand(h, save = true) {
  const name = known(h) ? h : HAND_DEFAULT;
  document.documentElement.dataset.hand = name;
  if (save) try { window.localStorage.setItem(KEY, name); } catch (e) { /* storage unavailable */ }
  return name;
}
// A neck's scroll box runs right to left when mirrored (its scrollLeft is then 0 at the nut and negative up the neck).
export const isMirrored = (el) => !!el && window.getComputedStyle(el).direction === "rtl";
