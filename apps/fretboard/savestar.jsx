// Fretboard Trainer · ☆ by the line under a neck (v0.54, Saved views). Its own file, with only core imports, as the boards
// that draw it are imported by url.js (saved.jsx reads links, so it cannot be imported by a board).
import { useContext, createContext } from "../../core/react.js";
import { Btn, useMedia, PHONE_Q } from "../../core/ui.jsx";

// The app gives the ☆ buttons the current view's link, the list, save and un-save.
export const SavedCtx = createContext(null);
const Star = ({ on }) => <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" style={{ display: "block", flex: "none" }}><path d="M8 1.4l1.9 4.2 4.6.5-3.4 3.1 1 4.5L8 11.4 3.9 13.7l1-4.5L1.5 6.1l4.6-.5z" fill={on ? "currentColor" : "none"} stroke="currentColor" strokeWidth="1.3" strokeLinejoin="round" /></svg>;

// ☆ by the line under a neck. name: that line, as the new view's name. Already saved: ★, which un-saves it (v0.57, TC 30 Nov,
// HANDOFF §4 item 17 b: a favorites toggle), with Undo at the foot of the window; Saved in the head still lists every view.
// aria-pressed is passed as the string "true" / "false" so Btn keeps its plain look (its pressed style is for setting
// toggles); the star's fill shows the state.
export function SaveStar({ name }) {
  const s = useContext(SavedCtx);
  const phone = useMedia(PHONE_Q);
  if (!s) return null;
  const id = s.idOf(s.cur);
  const body = (on, l) => <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}><Star on={on} />{!phone && l}</span>;
  return id
    ? <Btn data-star="on" aria-pressed="true" className="btn text-sm transition-colors star" onClick={() => s.unsave(id)} aria-label="Saved view" title="Saved · tap to remove from Saved">{body(true, "Saved")}</Btn>
    : <Btn data-star="off" aria-pressed="false" className="btn text-sm transition-colors star" onClick={() => s.save(name)} aria-label="Saved view" title="Save this view">{body(false, "Save")}</Btn>;
}
