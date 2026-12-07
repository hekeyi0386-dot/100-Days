/* English / 中文. English is what the HTML says; the dictionary below holds both, so one button can switch the whole garden.
 * Static text carries data-i18n="key" (text), data-i18n-html (markup), data-i18n-title (tooltip) or data-i18n-aria (label).
 * Text made by the scripts asks for t("key", { vars }). English is the default; the choice is remembered in this browser (its own small key; it is
 * not part of the garden's progress, so Reset Garden leaves it alone). */
const KEY = "keyis-garden:lang";

const D = {
  en: {
    "title.name": "Keyi's Garden", "title.sub": "100 days of frames",
    "home": "Home", "home.tip": "Back to the beginning, keeping the flowers you have woken",
    "reset": "Reset Garden", "reset.tip": "Start the whole garden again",
    "confirm.q": "Restart the garden?", "confirm.p": "Your current garden progress will be reset.", "cancel": "Cancel",
    "hint.title": "How to explore", "hint.idle": "Still here? A gentle reminder", "hint.x": "Dismiss",
    "coach": "To turn your view, click and drag left or right.",
    "views.aria": "Camera view",
    "view.walk": "Ground View", "view.walk.tip": "Walk through the garden at flower height (1)",
    "view.overview": "Bird’s-Eye View", "view.overview.tip": "Move through the garden from above (2)",
    "view.top": "Overview", "view.top.tip": "See all 100 days at once (3)",
    "timeline.aria": "The 100 days", "garden.aria": "Garden",
    "canvas.aria": "A 3D garden of 100 flowers, one for each day",
    "back": "Back to the garden", "prev": "Previous", "next": "Next", "prev.aria": "Previous day", "next.aria": "Next day",
    "day": "Day {n}", "day.walk": "Walk to day {n}", "all.days": "All {n} <i>days</i>",
    "awake": "{n} of {m} flowers awake", "tag.soon": "Still to come", "sketch.alt": "Sketch for day {n}",
    "lang.label": "中文", "lang.aria": "Switch to Chinese",
    "intro.kicker": "Keyi's Garden",
    "intro.h1": "You are a butterfly,<br><em>entering my garden.</em>",
    "intro.l1": "Every flower holds one frame from one of my days.",
    "intro.l2": "Drift slowly. Rest on the ones that call to you,<br>and wherever you land, the garden wakes in colour.",
    "intro.go": "Fly into the Garden", "intro.alt": "Not comfortable with butterflies?",
    "intro.dust": "You can drift through the garden as a tiny speck of dust instead.", "intro.dust.go": "Explore as Dust",
    "g.mouse": "Mouse / Trackpad", "g.keys": "Keyboard", "g.touch": "Touch",
    "h.around": "Drag to move around the garden", "h.zoom": "Scroll to zoom", "h.click": "Click to wake the flowers",
    "h.k.around": "move around the garden",
    "h.turn": "Drag left/right to turn", "h.height": "Drag up/down to raise or lower your view", "h.fb": "Scroll to move front/back",
    "h.k.fb": "move front/back", "h.k.turn": "turn left/right",
    "h.t.around": "Drag to move around the garden", "h.t.pinch": "Pinch to zoom", "h.t.tap": "Tap a flower to wake it",
    "h.t.turn": "Drag left/right to turn", "h.t.fb": "Swipe up/down to move front/back",
    "nogl.data": "The garden's data could not be loaded.",
    "nogl.webgl": "This browser cannot draw the 3D garden (WebGL is off). Try Chrome, Safari or Firefox.",
    "nogl.err": "Something went wrong while growing the garden: ",
  },
  zh: {
    "title.name": "Keyi 的花园", "title.sub": "一百天的画面",
    "home": "首页", "home.tip": "回到开头，已唤醒的花会保留",
    "reset": "重置花园", "reset.tip": "让整个花园重新开始",
    "confirm.q": "重新开始花园？", "confirm.p": "你目前的花园进度将被清除。", "cancel": "取消",
    "hint.title": "如何探索", "hint.idle": "还在吗？一点小提示", "hint.x": "关闭",
    "coach": "想转动视角，请按住并左右拖动。",
    "views.aria": "视角",
    "view.walk": "地面视角", "view.walk.tip": "以花的高度，在花园里漫步（1）",
    "view.overview": "鸟瞰视角", "view.overview.tip": "从高处穿行花园（2）",
    "view.top": "总览", "view.top.tip": "一眼看到全部 100 天（3）",
    "timeline.aria": "一百天", "garden.aria": "花园",
    "canvas.aria": "一座 3D 花园，一百朵花，每天一朵",
    "back": "回到花园", "prev": "上一天", "next": "下一天", "prev.aria": "上一天", "next.aria": "下一天",
    "day": "第 {n} 天", "day.walk": "走到第 {n} 天", "all.days": "一百<i>天</i>",
    "awake": "已唤醒 {n} / {m} 朵花", "tag.soon": "尚未到来", "sketch.alt": "第 {n} 天的素描",
    "lang.label": "English", "lang.aria": "切换为英文",
    "intro.kicker": "Keyi 的花园",
    "intro.h1": "你是一只蝴蝶，<br><em>飞进了我的花园。</em>",
    "intro.l1": "每一朵花里，都装着我某一天的一个画面。",
    "intro.l2": "慢慢地飘，停在呼唤你的那几朵上，<br>你落下的地方，花园便会苏醒成彩色。",
    "intro.go": "探索花园", "intro.alt": "不想当蝴蝶？",
    "intro.dust": "你也可以化作一粒微尘，在花园里飘游。", "intro.dust.go": "化作微尘",
    "g.mouse": "鼠标 / 触控板", "g.keys": "键盘", "g.touch": "触屏",
    "h.around": "拖动，在花园里四处移动", "h.zoom": "滚动缩放", "h.click": "点击，唤醒花朵",
    "h.k.around": "在花园里移动",
    "h.turn": "左右拖动，转动视角", "h.height": "上下拖动，升高或降低视角", "h.fb": "滚动，前进或后退",
    "h.k.fb": "前进 / 后退", "h.k.turn": "向左 / 向右转",
    "h.t.around": "拖动，在花园里四处移动", "h.t.pinch": "双指捏合缩放", "h.t.tap": "轻点花朵，唤醒它",
    "h.t.turn": "左右拖动，转动视角", "h.t.fb": "上下滑动，前进或后退",
    "nogl.data": "花园的数据没能加载。",
    "nogl.webgl": "这个浏览器画不出 3D 花园（WebGL 已关闭）。请换用 Chrome、Safari 或 Firefox。",
    "nogl.err": "花园生长时出了点问题：",
  },
};

let lang = "en";
try { const s = localStorage.getItem(KEY); lang = s === "zh" ? "zh" : "en"; }   /* English unless the visitor has chosen 中文 */ catch { /* private mode: English */ }
const listeners = [];

export const getLang = () => lang;
export const isZh = () => lang === "zh";
export function t(key, vars) {
  let s = (D[lang] && D[lang][key]) ?? D.en[key] ?? key;
  if (vars) for (const k in vars) s = s.replaceAll("{" + k + "}", vars[k]);
  return s;
}
export const onLang = (fn) => listeners.push(fn);

export function apply(root = document) {
  document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
  document.body.classList.toggle("lang-zh", lang === "zh");
  root.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
  root.querySelectorAll("[data-i18n-html]").forEach((el) => { el.innerHTML = t(el.dataset.i18nHtml); });
  root.querySelectorAll("[data-i18n-title]").forEach((el) => { el.title = t(el.dataset.i18nTitle); });
  root.querySelectorAll("[data-i18n-aria]").forEach((el) => { el.setAttribute("aria-label", t(el.dataset.i18nAria)); });
  document.title = t("title.name");
}

export function setLang(l) {
  if (l !== "en" && l !== "zh") return;
  lang = l;
  try { localStorage.setItem(KEY, l); } catch { /* not remembered */ }
  apply(); listeners.forEach((fn) => fn(l));
}
export const toggleLang = () => setLang(lang === "zh" ? "en" : "zh");

/* the dates: "August 25, 2026" / "2026年8月25日" */
export function formatDate(d) {
  return d.toLocaleDateString(lang === "zh" ? "zh-CN" : "en-US", { month: "long", day: "numeric", year: "numeric" });
}

/* the two-part "how to move" text (also used by the first page) */
export function controlsHtml(view, coarse = false) {
  const ln = (...p) => `<span class="ln">${p.join(" ")}</span>`;
  const grp = (name, ...lines) => `<span class="grp"><em>${t(name)}</em><span class="grp-t">${lines.join("")}</span></span>`;
  const A = (k) => `<b>${k}</b>`;
  if (view === "top") return coarse
    ? grp("g.touch", ln(t("h.t.around")), ln(t("h.t.pinch")), ln(t("h.t.tap")))
    : grp("g.mouse", ln(t("h.around")), ln(t("h.zoom")), ln(t("h.click"))) + grp("g.keys", ln(A("&uarr; &darr; &larr; &rarr;"), t("h.k.around")), ln(t("h.zoom")));
  return coarse
    ? grp("g.touch", ln(t("h.t.turn")), ln(t("h.t.fb")), ln(t("h.t.tap")))
    : grp("g.mouse", ln(t("h.turn")), ln(t("h.height")), ln(t("h.fb")), ln(t("h.click"))) + grp("g.keys", ln(A("&uarr; &darr;"), t("h.k.fb")), ln(A("&larr; &rarr;"), t("h.k.turn")));
}
export function introGuideHtml() {
  return `<span class="g-desk">${controlsHtml("top")}</span><span class="g-touch">${controlsHtml("top", true)}</span>`;
}
