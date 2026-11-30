// Shared core · React, bundled from npm (v0.53; until v0.52 the page loaded React from a CDN as a global). JSX compiles at build
// time with the automatic runtime, so only files that use React.useRef or React.Fragment import React itself.
import React from "react";
export default React;
export const { useState, useMemo, useEffect, useContext, createContext } = React;
