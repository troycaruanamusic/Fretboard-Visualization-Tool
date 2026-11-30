// Fretboard Trainer · the head's Theme menu, which also holds Hand (v0.52). (Tuning left the head in Build A: Standard is the
// app's only tuning, TC 25 Nov.)
import React, { useState, useEffect } from "../../core/react.js";
import { Btn } from "../../core/ui.jsx";
import { THEMES } from "../../core/theme.js";
import { HANDS } from "../../core/hand.js";

// A head menu button with captioned radio groups below it. groups: { cap, items: { key, on, main, note, pick } }.
function HeadMenu({ label, button, btnLabel, groups, cls, caret = true }) {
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
    <div ref={ref} className={"tuning " + cls}>
      <Btn onClick={() => setOpen((o) => !o)} aria-haspopup="menu" aria-expanded={open} aria-label={btnLabel}><span style={{ display: "inline-flex", alignItems: "center" }}>{button}{caret && <span aria-hidden="true" className="text-muted" style={{ marginLeft: 6 }}>▾</span>}</span></Btn>
      {open && (
        <div role="menu" aria-label={label} className="tmenu">
          {groups.map(({ cap, items }) => (
            <div key={cap} role="group" aria-label={cap} className="tgrp">
              <p className="cap" aria-hidden="true">{cap}</p>
              {items.map(({ key, on, main, note, pick }) => (
                <button key={key} role="menuitemradio" aria-checked={on} className="titem" onClick={() => { pick(); setOpen(false); }}>
                  <span style={{ fontWeight: 700 }}>{main}</span>{note && <span className="text-muted">{note}</span>}<span aria-hidden="true" style={{ marginLeft: "auto" }}>{on ? "✓" : ""}</span>
                </button>
              ))}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

// Theme (Round 15): ChordCharts' four themes. Hand (v0.52, BACKLOG §1 item 2): Right-handed or Left-handed, kept per browser
// like Theme; in this menu so the phone head keeps one row (a button of its own wrapped it at 390 px). The button: the theme
// icon and name, and with Left-handed a neck icon with its nut on the right; the theme icon alone on a phone (the neck icon
// too would wrap the head at 390 px).
export function ThemeMenu({ theme, setTheme, hand, setHand, phone }) {
  const name = THEMES.find(([k]) => k === theme)[1];
  const [, handName] = HANDS.find(([k]) => k === hand);
  const icon = <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" style={{ display: "block", flex: "none" }}><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" strokeWidth="1.5" /><path d="M8 1.5a6.5 6.5 0 0 1 0 13z" fill="currentColor" /></svg>;
  const left = hand === "left" && !phone && <svg data-lefthand aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" style={{ display: "block", flex: "none" }}>{[4, 8, 12].map((y) => <path key={y} d={`M1.5 ${y}h11`} stroke="currentColor" strokeWidth="1.2" />)}<rect x="12.5" y="2" width="2" height="12" rx="0.5" fill="currentColor" /></svg>;
  return (
    <HeadMenu
      label="Theme and hand"
      cls="hthm"
      button={<span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>{icon}{!phone && name}{left}</span>}
      btnLabel={`Theme: ${name}. Hand: ${handName}`}
      caret={!phone}
      groups={[
        { cap: "Theme", items: THEMES.map(([k, l]) => ({ key: k, on: k === theme, main: l, pick: () => setTheme(k) })) },
        { cap: "Hand", items: HANDS.map(([k, l, note]) => ({ key: k, on: k === hand, main: l, note, pick: () => setHand(k) })) },
      ]}
    />
  );
}
