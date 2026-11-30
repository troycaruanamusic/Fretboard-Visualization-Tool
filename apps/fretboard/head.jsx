// Fretboard Trainer · the head's Settings menu (v0.57, TC 30 Nov, HANDOFF §4 items 30–31): a gear button that opens a panel of
// the settings kept in this browser and not in links: Theme, Hand, Neck size and CAGED colors. It replaces the Theme menu
// (Round 15; Hand joined it in v0.52). Frets stays in the bar, as it is in links and its windows slide with ‹ › (item 30 a).
import React, { useState, useEffect } from "../../core/react.js";
import { Btn, Seg, Track } from "../../core/ui.jsx";
import { THEMES } from "../../core/theme.js";
import { HANDS } from "../../core/hand.js";
import { PALETTES } from "../../core/dots.js";
import { NECK_SIZES } from "./guitar.js";

const Gear = () => (
  <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" style={{ display: "block", flex: "none" }}>
    <path fill="currentColor" fillRule="evenodd" d="M6.9 1h2.2l.4 1.8c.4.1.8.3 1.1.5l1.6-1 1.5 1.5-1 1.6c.2.3.4.7.5 1.1l1.8.4v2.2l-1.8.4c-.1.4-.3.8-.5 1.1l1 1.6-1.5 1.5-1.6-1c-.3.2-.7.4-1.1.5L9.1 15H6.9l-.4-1.8c-.4-.1-.8-.3-1.1-.5l-1.6 1-1.5-1.5 1-1.6c-.2-.3-.4-.7-.5-1.1L1 9.1V6.9l1.8-.4c.1-.4.3-.8.5-1.1l-1-1.6 1.5-1.5 1.6 1c.3-.2.7-.4 1.1-.5zM8 5.6a2.4 2.4 0 1 0 0 4.8 2.4 2.4 0 0 0 0-4.8z" />
  </svg>
);

// One captioned group of the panel: a radio track, its cells equal (cols) or at their own widths.
function Group({ cap, items, value, set, cols }) {
  return (
    <div className="sgrp" role="group" aria-label={cap}>
      <p className="cap" aria-hidden="true">{cap}</p>
      <Track label={cap} cols={cols}>{items.map(([k, l, aria]) => <Seg key={k} active={value === k} onClick={() => set(k)} aria-label={aria}>{l}</Seg>)}</Track>
    </div>
  );
}

// The panel stays open while settings are changed, so each change shows behind it; the gear, a tap outside or Escape closes
// it (Escape returns focus to the gear). A non-modal dialog: its groups are radio groups, not menu items.
export function SettingsMenu({ theme, setTheme, hand, setHand, neckSize, setNeckSize, palette, setPalette, phone }) {
  const [open, setOpen] = useState(false);
  const ref = React.useRef(null);
  useEffect(() => {
    if (!open) return undefined;
    const down = (e) => { if (!ref.current.contains(e.target)) setOpen(false); };
    const key = (e) => { if (e.key === "Escape") { setOpen(false); ref.current.querySelector("button").focus(); } };
    document.addEventListener("pointerdown", down);
    document.addEventListener("keydown", key);
    return () => { document.removeEventListener("pointerdown", down); document.removeEventListener("keydown", key); };
  }, [open]);
  return (
    <div ref={ref} className="tuning hset">
      <Btn onClick={() => setOpen((o) => !o)} aria-expanded={open} aria-controls="settings" aria-label="Settings" data-settings>
        <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}><Gear />{!phone && "Settings"}</span>
      </Btn>
      {open && (
        <div id="settings" role="dialog" aria-label="Settings" className="tmenu spanel">
          <Group cap="Theme" items={THEMES} value={theme} set={setTheme} cols={2} />
          <Group cap="Hand" items={HANDS.map(([k, l, note]) => [k, l, `${l}, ${note}`])} value={hand} set={setHand} cols={2} />
          <Group cap="Neck size" items={NECK_SIZES.map(([k, l]) => [k, k, l])} value={neckSize} set={setNeckSize} cols={NECK_SIZES.length} />
          <Group cap="CAGED colors" items={PALETTES} value={palette} set={setPalette} cols={2} />
          <p className="text-xs text-muted" style={{ margin: "2px 2px 0", lineHeight: 1.4, whiteSpace: "normal" }}>Kept in this browser, not in links. Color-safe: CAGED colors that stay apart with red-green or blue-yellow color-vision loss.</p>
        </div>
      )}
    </div>
  );
}
