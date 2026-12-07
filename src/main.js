import { GardenScene } from "./GardenScene.js";
import { t, apply } from "./i18n.js";
apply();

const data = window.GARDEN, config = window.GARDEN_CONFIG || {};
const fail = (why) => { document.body.classList.add("no-gl"); document.querySelector("#nogl p").textContent = why; };

function hasWebGL() {
  try { const c = document.createElement("canvas"); return !!(c.getContext("webgl2") || c.getContext("webgl")); } catch { return false; }
}

if (!data) fail(t("nogl.data"));
else if (!hasWebGL()) fail(t("nogl.webgl"));
else {
  try {
    const garden = new GardenScene({ canvas: document.querySelector("#gl"), data, config });
    garden.start();
    document.body.classList.add("ready");
    window.__garden = garden;                       // handy for debugging in the console
  } catch (err) { console.error(err); fail(t("nogl.err") + err.message); }
}
