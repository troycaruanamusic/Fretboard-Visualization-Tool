// Shared core · service worker (v0.53, BACKLOG §1 item 3). The build writes it to dist/<app>/sw.js with three constants above
// this file: PREFIX (the app's cache names), CACHE (this build: version and a hash of every file it caches) and FILES (the
// app's files, relative to the worker; "./" is the page).
// Cache first: every file is cached on install, so after one visit the app opens and runs with no network. A new build has a
// new CACHE, so the browser installs its worker in the background; the worker takes over at once and drops the old cache. An
// open page keeps the files it loaded (the page is one file); the next open runs the new build.
const SCOPE = new URL("./", self.location).pathname;
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE)
    .then((c) => c.addAll(FILES.map((f) => new Request(f, { cache: "reload" }))))
    .then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k.startsWith(PREFIX) && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== self.location.origin) return;
  // The page, with or without link state (?…): the cached page, which reads the state from the address itself.
  if (req.mode === "navigate" && (url.pathname === SCOPE || url.pathname === SCOPE + "index.html")) {
    e.respondWith(caches.open(CACHE).then((c) => c.match("./")).then((r) => r || fetch(req)));
    return;
  }
  e.respondWith(caches.open(CACHE).then((c) => c.match(req, { ignoreSearch: true })).then((r) => r || fetch(req)));
});
