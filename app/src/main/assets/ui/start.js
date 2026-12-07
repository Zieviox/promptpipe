"use strict";
/* global Iske, preact */
// The page while the app starts, and the one when it can't (R8: never a blank page). An Iske
// layout drawn before any plugin loads, with the app's own copy of Iske (ui/vendor, pinned like
// the screen plugin's; the screen plugin's copy draws everything after). Its box is a child of
// #app, so the screen's first draw clears it. NOT TESTED, up for refinement.
(() => {
  const LAYOUTS = {
    starting: "# Starting -- hd\n## Starting… T -- ac",
    failed:
      "# Could not start\n## @REASON T\n## Retry b_prim @retry | Open in safe mode b @safe",
  };
  // PP's default look (runtime-screen/screen.style): accent, UI scale 70, the filled button.
  const STYLE = "main dark\n%primary #f0a068 #8d4e1e\nscale 70\n\n# prim\nbackground %primary\ncolor %on-primary\nalign center";
  const RUN = {
    retry: () => location.assign("/"),
    safe: () => location.assign("/?safe=1"),
  };

  const box_put = () => {
    const app = document.getElementById("app");
    app.textContent = "";
    const box = app.appendChild(document.createElement("div"));
    Object.assign(box.style, { position: "fixed", inset: "0" });
    const root = box.attachShadow({ mode: "open" });
    const full = ".phone.full{width:100%;height:100%;border:0;border-radius:0;margin:0}";
    root.innerHTML = `<style>${Iske.css}\n${full}</style><div class="phone full"></div>`;
    return root.querySelector(".phone");
  };

  // name: "starting" or "failed" (with the reason).
  globalThis.app_page_open = (name, reason = "") => {
    const app = Iske.createApp({ layout: LAYOUTS[name], style: STYLE });
    Iske.mount(box_put(), {
      preact,
      app,
      store: { state: Iske.initState(app), data: { REASON: reason } },
      env: { dark: matchMedia("(prefers-color-scheme: dark)").matches },
      onEffect: (e) => e.type === "run" && RUN[e.fn] && RUN[e.fn](),
    });
  };
  globalThis.app_page_open("starting");
})();
