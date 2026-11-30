// Fretboard Trainer · the app: state, head and tabs.
import React, { useState, useEffect } from "../../core/react.js";
import { createRoot } from "react-dom/client";
import { THEME, storedTheme, applyTheme } from "../../core/theme.js";
import { MODE_Q } from "../../core/scales.js";
import { normSpell } from "../../core/spelling.js";
import { Btn, Tabs, useMedia, PHONE_Q } from "../../core/ui.jsx";
import { keyPatch } from "./state.js";
import { Help } from "./help.jsx";
import { ScalePage } from "./scale.jsx";
import { ChordPage } from "./chord.jsx";
import { IdentifyPage } from "./atlasidentify.jsx";
import { ModesPage } from "./modes.jsx";
import { ThemeMenu } from "./head.jsx";
import { storedHand, applyHand } from "../../core/hand.js";
import { registerOffline } from "../../core/offline.js";
import { STANDARD } from "./tunings.js";
import { rangeOf, storedNeckSize, saveNeckSize, screenView } from "./guitar.js";
import { stateToQuery, queryToState, URL_INIT, qualPatch } from "./url.js";
import { chTon } from "./chordshapes.js";
import { CH_FILTER_DEFAULT } from "./atlaschords.jsx";

// The screen at load (v0.51): the first-run Frets and Neck size.
const SCREEN = screenView(STANDARD);
// A bare address (no link state), read before the app writes its state to the URL.
const BARE = !location.search;

// The four tabs (Build A, E9 model, TC 25 Nov): one neck per working page with a list under it; Modes is the chart.
const TABS = [["scale", "Scale"], ["chord", "Chord"], ["identify", "Identify"], ["modes", "Modes"]];

function FretboardTrainer() {
  // The tuning every page draws from (tunings layer). Standard only (TC, 25 Nov: drop and other tunings are out of this
  // app), so it is not state or part of the link.
  const tuning = STANDARD;
  // Every value starts from the URL (Round 7); v0.41 links are mapped to the new tabs in url.js.
  const [page, setPage] = useState(URL_INIT.top.page);
  const [cshow, setCshow] = useState(URL_INIT.top.cshow);
  const [labelMode, setLabelMode] = useState(URL_INIT.top.labelMode);
  const [isolate, setIsolate] = useState(URL_INIT.top.isolate);
  const [ghost, setGhost] = useState(URL_INIT.top.ghost);
  const [dotColour, setDotColour] = useState(URL_INIT.top.dotColour);
  const [more, setMore] = useState(URL_INIT.top.more);
  // Frets (Build C): the part of the neck shown on Scale and Chord, in the link. Neck size: per browser, as Theme.
  // Phone fit (v0.51): a bare address opens Frets for the screen, and Neck size follows the screen until one is picked.
  const [rangeKey, setRange] = useState(() => (BARE ? SCREEN.range : URL_INIT.top.range));
  const [neckSize, setNeckSizeRaw] = useState(() => storedNeckSize() || SCREEN.size);
  const setNeckSize = (v) => { saveNeckSize(v); setNeckSizeRaw(v); };
  const range = rangeOf(tuning, rangeKey);
  const [help, setHelp] = useState(false);
  // Phone on its side (v0.52, HANDOFF §4 item 7 a): the head and bar take most of a screen under 500 px tall, so a bare address
  // scrolls the neck's block (summary line and neck) to the top once. A link, and every later visit to the tab, stay put.
  useEffect(() => {
    if (!BARE || SCREEN.kind !== "phone on its side") return undefined;
    const id = requestAnimationFrame(() => { const b = document.querySelector(".boardwrap"); if (b) b.scrollIntoView({ block: "start" }); });
    return () => cancelAnimationFrame(id);
  }, []);
  // Theme (Round 15): stored per browser, applied to <html>; the template already set it before first paint.
  const [theme, setThemeRaw] = useState(() => applyTheme(storedTheme(), false));
  const setTheme = (t) => setThemeRaw(applyTheme(t));
  // Hand (v0.52): stored per browser like Theme, applied to <html data-hand> (the template sets it before first paint).
  const [hand, setHandRaw] = useState(() => applyHand(storedHand(), false));
  const setHand = (h) => setHandRaw(applyHand(h));
  const [cfg, setCfgRaw] = useState(URL_INIT.cfg);
  // Every cfg change passes through normSpell, so a carried root letter is dropped when it no longer applies (Round 9).
  const setCfg = (f) => setCfgRaw((c) => normSpell(typeof f === "function" ? f(c) : f));
  // Chord tab, In key (the v0.41 Chords page): chosen degree, string set, inversion. Key lives in cfg.
  const [ch, setCh] = useState(URL_INIT.ch);
  // Modes tab: its own parent key, Notes / Numbers, the reverse lookup and the rows opened for details.
  const [md, setMd] = useState(URL_INIT.md);
  // The lists under the necks: the scale cards, the chord voicings and Identify's shape.
  const [at, setAt] = useState(URL_INIT.at);
  const phone = useMedia(PHONE_Q);
  // The URL follows the state: a tab change (or Chord's Show) adds a history step, so Back returns to the previous view; any
  // other change replaces the current step. Back and Forward restore the state the step held (Round 7).
  const view = page + (page === "chord" ? ":" + cshow : "");
  const lastView = React.useRef(view);
  useEffect(() => {
    const st = { top: { page, cshow, labelMode, isolate, ghost, dotColour, more, range: rangeKey }, cfg, ch, md, at };
    const url = location.pathname + stateToQuery(st) + location.hash;
    const push = lastView.current !== view;
    lastView.current = view;
    if (url === location.pathname + location.search + location.hash && !push) return;
    try { history[push ? "pushState" : "replaceState"](null, "", url); } catch (e) { /* a sandboxed frame: the URL stays */ }
  }, [page, cshow, labelMode, isolate, ghost, dotColour, more, rangeKey, cfg, ch, md, at]);
  useEffect(() => {
    const onPop = () => {
      const st = queryToState(location.search);
      lastView.current = st.top.page + (st.top.page === "chord" ? ":" + st.top.cshow : "");
      setPage(st.top.page); setCshow(st.top.cshow); setLabelMode(st.top.labelMode); setIsolate(st.top.isolate); setGhost(st.top.ghost); setDotColour(st.top.dotColour); setMore(st.top.more); setRange(st.top.range);
      setCfgRaw(st.cfg); setCh(st.ch); setMd(st.md); setAt(st.at); setHelp(false);
    };
    window.addEventListener("popstate", onPop);
    return () => window.removeEventListener("popstate", onPop);
  }, []);
  // Copy link: the share sheet on a touch device that has one, else the clipboard; the button reads "Copied" for 2 s.
  const [copied, setCopied] = useState("");
  const copyLink = async () => {
    const url = location.href;
    const done = (t) => { setCopied(t); setTimeout(() => setCopied(""), 2000); };
    if (navigator.share && window.matchMedia("(pointer: coarse)").matches) {
      try { await navigator.share({ title: "Fretboard Trainer", url }); } catch (e) { /* dismissed */ }
      return;
    }
    try { await navigator.clipboard.writeText(url); done("Copied"); return; } catch (e) { /* fall back below */ }
    const ta = document.createElement("textarea");
    ta.value = url; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    let ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    done(ok ? "Copied" : "Not copied");
  };
  // NNS labels (TC, 26 Nov) exist on Chord → In key only; every other neck reads a stored NNS as Degrees / Intervals, and the
  // setting comes back when In key is opened again.
  const lm = labelMode === "nns" && !(page === "chord" && cshow === "inkey") ? "degree" : labelMode;
  const globals = { labelMode: lm, isolate, ghost, dotColour, more, setLabelMode, setIsolate, setGhost, setDotColour, setMore, range, setRange, neckSize, setNeckSize, hand };
  // Key and Major / Minor (state.js keyPatch): a carried root letter goes with another key (Round 9); the Chord tab's chord
  // follows the key only when it is picked from the key (In key degrees).
  // Build B: a chosen path belongs to its key and scale, and takes Position's place, so a Key, Major / Minor, Scale or Mode
  // change, or a Position, drops it (and its step).
  const dropPath = () => setAt((a) => (a.pid || a.pstep ? { ...a, pid: null, pstep: 0 } : a));
  const up = (p) => {
    if ((p.pos !== undefined && p.pos !== null) || ["keyRoot", "keyMode", "scope", "mode"].some((k) => p[k] !== undefined && p[k] !== cfg[k])) dropPath();
    setCfg((c) => ({ ...c, ...p, ...(p.keyRoot !== undefined && p.keyRoot !== c.keyRoot && p.keySpell === undefined ? { keySpell: null } : {}) }));
  };
  const go = (pg, cv) => { setHelp(false); setPage(pg); if (cv) setCshow(cv); };

  // Examples (Help): trainer state only, Strings included; Labels, View and Other notes stay (UX-15, decision 13 = a).
  const applyPreset = (p) => {
    dropPath();
    if (p === "interlock") {
      setCfg((c) => ({ ...c, scope: "pentatonic", pos: "all", strGroup: null, focus: [] }));
      setIsolate(false); go("scale");
    } else if (p === "chordtones") {
      setCfg((c) => ({ ...c, scope: "scale", pos: null, strGroup: null, focus: [] }));
      setIsolate(true); go("scale");
    } else if (p === "dom7") {
      setCfg((c) => ({ ...c, arpMode: "quality", arp: "dom7", tonality: "major", keyMode: "major", root: c.keyRoot, pos: null, strGroup: null, focus: [10] }));
      setIsolate(false); go("chord", "all");
    } else if (p === "walk") {
      setCfg((c) => ({ ...c, arpMode: "diatonic", diaLabel: "key", arp: "triad", tonality: c.keyMode, root: c.keyRoot, pos: null, strGroup: null, focus: [] }));
      setIsolate(false); go("chord", "all");
    }
  };
  // A Modes row link lands on the Scale tab in the state that Key (the mode root), then Scale, then Mode would give there
  // (Round 6). Filters, Labels and Other notes stay, as they do for those choices.
  const showMode = (r, mk, letter) => {
    dropPath();
    setCfg((c) => {
      let n = keyPatch(c, { keyRoot: r }, c.keyMode);
      n = { ...n, scope: "scale" };
      const q = MODE_Q(mk);
      n = q === n.keyMode ? { ...n, mode: mk } : keyPatch({ ...n, mode: mk }, { keyMode: q }, q);
      // The row's own root letter (G♭, A♭, C♭, D♯, A♯) goes with it (Round 9); normSpell keeps it only where it is a tie or better.
      return { ...n, keySpell: letter };
    });
    go("scale");
  };
  // All positions of a chord, from a voicing card or an Identify card (Round 14 call 5, TC 19 Nov): the Chord tab on
  // All positions with the card's root and quality, and the card's CAGED window as Position where one window holds the whole
  // shape (else no Position). Strings, Focus and Notes: Chord tones are cleared.
  const openChord = (card) => {
    dropPath();
    setCfg((c) => ({ ...c, arpMode: "quality", ...qualPatch(card.q, chTon(card.q)), root: card.root, pos: card.pos, strGroup: null, focus: [] }));
    setIsolate(false);
    go("chord", "all");
  };
  // Identify's link to every voicing of its chord: Chord → Voicing on that chord, every type, the filters cleared.
  const toVoicings = (root, q) => {
    setCfg((c) => ({ ...c, arpMode: "quality", ...qualPatch(q, chTon(q)), root }));
    setAt((a) => ({ ...a, ...CH_FILTER_DEFAULT, clit: null }));
    go("chord", "voicing");
  };

  return (
    <div className="w-full" style={{ background: THEME.bg, color: THEME.text }}>
      <div className="p-4">
      {/* The head (Build A, streamline items 2 and 10, mock-up call 7): title, the four tabs, Theme (with Hand, v0.52), Copy link
          and Help. Tuning and Clear are out. On a phone: title, Theme, Copy link and Help on one row, the tabs on the next. */}
      <header className="head">
        <h1 className="text-xl font-bold text-body" style={{ margin: 0, whiteSpace: "nowrap" }}>Fretboard Trainer</h1>
        <div className="hbtns">
          <ThemeMenu theme={theme} setTheme={setTheme} hand={hand} setHand={setHand} phone={phone} />
          <Btn onClick={copyLink} aria-live="polite" className="btn copyl text-sm transition-colors">{copied || "Copy link"}</Btn>
          <Btn onClick={() => setHelp((h) => !h)} aria-pressed={help} className="btn text-sm transition-colors">Help</Btn>
        </div>
      </header>
      {/* The tabs (v0.50, TC 29 Nov): a tab bar of their own under the head, so they read as places, not as settings. */}
      <nav aria-label="Tabs"><Tabs label="Tabs" items={TABS} value={help ? null : page} onChange={(k) => go(k)} /></nav>

      {help ? <Help onExample={applyPreset} />
        : page === "scale" ? <ScalePage tuning={tuning} cfg={cfg} update={up} globals={globals} at={at} setAt={setAt} />
        : page === "chord" ? <ChordPage tuning={tuning} cfg={cfg} update={up} globals={globals} cshow={cshow} setCshow={setCshow} ch={ch} setCh={setCh} at={at} setAt={setAt} onAll={openChord} />
        : page === "identify" ? <IdentifyPage tuning={tuning} at={at} setAt={setAt} labelMode={lm} setLabelMode={setLabelMode} onOpen={openChord} toVoicings={toVoicings} range={range} hand={hand} />
        : <ModesPage md={md} setMd={setMd} onNeck={showMode} />}
      </div>
    </div>
  );
}

createRoot(document.getElementById("root")).render(<FretboardTrainer />);
// Installable and offline (v0.53): the service worker caches the page, manifest and icons on the first visit.
registerOffline();
