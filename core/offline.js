// Shared core · offline (v0.53): registers the app's service worker (core/sw.js, built to sw.js beside the page). Only over
// HTTPS or on localhost; a page opened as a file still runs, as everything it needs is inline.
export function registerOffline(path = "sw.js") {
  if (!("serviceWorker" in navigator) || !window.isSecureContext) return;
  window.addEventListener("load", () => { navigator.serviceWorker.register(path).catch(() => { /* runs online only */ }); });
}
