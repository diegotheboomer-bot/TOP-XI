// Demo switcher: a round button at the bottom right that opens Menu / Sem fotos / Analytics / Mapa.
// Shown only when a page is opened from the demo (?demo in the link, remembered for the browser tab).
(() => {
  const ROOT = new URL("../", document.currentScript.src.replace(/switch\.js.*$/, "")).href; // .../TOP-XI/
  let on = /[?&]demo\b/.test(location.search);
  try { if (on) sessionStorage.setItem("demo", "1"); else on = sessionStorage.getItem("demo") === "1"; } catch (e) {}
  if (!on) return;
  const VIEWS = [
    ["menu", "Menu", ROOT + "demo/menu/?demo", '<path d="M4 6h16M4 12h16M4 18h10"/>'],
    ["plain", "Sem fotos", ROOT + "templates/16-cafe/?demo&name=" + encodeURIComponent("Brasa & Bruma"), '<path d="M5 5h14v14H5z"/><path d="M8 9h8M8 13h8M8 17h5"/>'],
    ["stats", "Analytics", ROOT + "analytics/?demo&name=" + encodeURIComponent("Brasa & Bruma"), '<path d="M5 20V11M12 20V4M19 20v-6"/>'],
    ["map", "Mapa", ROOT + "tracker/?demo", '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'],
  ];
  const here = location.pathname.includes("/templates/") ? "plain" : location.pathname.includes("/analytics/") ? "stats" : location.pathname.includes("/tracker/") ? "map" : "menu";
  const css = `.dsw{position:fixed;z-index:9999;right:max(16px,env(safe-area-inset-right));bottom:calc(18px + env(safe-area-inset-bottom));display:flex;flex-direction:column;align-items:flex-end;gap:8px;font:600 14px Inter,system-ui,sans-serif;-webkit-tap-highlight-color:transparent;touch-action:manipulation;user-select:none;-webkit-user-select:none}
.dsw *{box-sizing:border-box;touch-action:manipulation}
.dsw>button{width:52px;height:52px;display:grid;place-items:center;border:0;border-radius:50%;background:rgba(12,16,14,.85);color:#fff;cursor:pointer;box-shadow:0 0 0 1px rgba(255,255,255,.14),0 12px 30px -8px rgba(0,0,0,.6);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.dsw svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.dsw>button svg{transition:transform .2s}.dsw.open>button svg{transform:rotate(45deg)}
.dsw nav{display:flex;flex-direction:column;align-items:flex-end;gap:8px;pointer-events:none}
.dsw a{display:flex;align-items:center;gap:8px;height:44px;padding:0 16px;border-radius:999px;background:rgba(12,16,14,.9);color:#fff;text-decoration:none;box-shadow:0 0 0 1px rgba(255,255,255,.14),0 10px 24px -8px rgba(0,0,0,.6);opacity:0;transform:translateY(8px);transition:opacity .16s,transform .16s}
.dsw a svg{width:17px;height:17px}.dsw a.cur{background:#2ecf7a;color:#04140b}
.dsw.open nav{pointer-events:auto}.dsw.open a{opacity:1;transform:none}`;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  const box = document.createElement("div"); box.className = "dsw";
  box.innerHTML = `<nav>${VIEWS.map(([k, l, h, i]) => `<a href="${h}" class="${k === here ? "cur" : ""}"><svg viewBox="0 0 24 24">${i}</svg>${l}</a>`).join("")}</nav>
    <button aria-label="Mudar de vista"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button>`;
  document.body.appendChild(box);
  const btn = box.querySelector("button");
  btn.addEventListener("click", (e) => { e.stopPropagation(); box.classList.toggle("open"); });
  document.addEventListener("click", (e) => { if (!box.contains(e.target)) box.classList.remove("open"); });
})();
