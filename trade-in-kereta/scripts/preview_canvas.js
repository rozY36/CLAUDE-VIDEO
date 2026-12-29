// Preview only. Safari repaints a whole svg whenever one thing in it moves, so the preview draws the scenes on a canvas instead (the phone's graphics chip does it).
// The svg stays in the page unseen: gsap keeps writing its transforms there, and this file reads them. The final render uses the svg itself.
const paintScenes = (() => {
  const W = 1080, H = 1920, cv = document.createElement("canvas"), cx = cv.getContext("2d", { alpha: false }), TAU = Math.PI * 2;
  cv.id = "cv"; document.getElementById("world").prepend(cv); let R = 1;
  const num = (e, a, d = 0) => { const v = e.getAttribute(a); return v === null ? d : parseFloat(v); };
  const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3], m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
  const parse = (s) => { let m = null; for (const [, f, a] of s.matchAll(/(\w+)\(([^)]*)\)/g)) { const v = a.split(/[\s,]+/).filter(Boolean).map(Number); let n;
    if (f === "matrix") n = v; else if (f === "translate") n = [1, 0, 0, 1, v[0], v[1] || 0]; else if (f === "scale") n = [v[0], 0, 0, v[1] ?? v[0], 0, 0]; else { const r = v[0] * Math.PI / 180, c = Math.cos(r), q = Math.sin(r); n = [c, q, -q, c, 0, 0]; } m = m ? mul(m, n) : n; } return m; };
  // paints
  const G = {}; const stops = (g, id) => { for (const s of document.getElementById(id).children) { const c = parseInt(s.getAttribute("stop-color").slice(1).replace(/^(.)(.)(.)$/, "$1$1$2$2$3$3"), 16); g.addColorStop(num(s, "offset"), `rgba(${c >> 16},${(c >> 8) & 255},${c & 255},${num(s, "stop-opacity", 1)})`); } return g; };
  const radial = (id) => G[id] || (G[id] = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); x.fillStyle = stops(x.createRadialGradient(128, 128, 0, 128, 128, 128), id); x.fillRect(0, 0, 256, 256); return c; })());
  const probe = document.createElementNS("http://www.w3.org/2000/svg", "svg"); probe.style.cssText = "position:absolute;left:-9999px;width:10px;height:10px"; document.body.append(probe);
  const box = (e) => { const c = e.cloneNode(); c.removeAttribute("transform"); c.removeAttribute("id"); probe.append(c); const b = c.getBBox(), L = c.getTotalLength ? c.getTotalLength() : 0; c.remove(); return { x: b.x, y: b.y, w: b.width, h: b.height, L }; };
  const paint = (e, v, b) => { const id = v && (/url\(#(\w+)\)/.exec(v) || [])[1]; if (!id) return v === "none" ? null : v; const d = document.getElementById(id); if (d.tagName === "radialGradient") return { radial: id }; return stops(cx.createLinearGradient(b.x + num(d, "x1") * b.w, b.y + num(d, "y1") * b.h, b.x + num(d, "x2") * b.w, b.y + num(d, "y2") * b.h), id); };
  const rr = (x, y, w, h, r) => { const p = new Path2D(); r = Math.min(r, w / 2, h / 2); if (!r) { p.rect(x, y, w, h); return p; } p.moveTo(x + r, y); p.arcTo(x + w, y, x + w, y + h, r); p.arcTo(x + w, y + h, x, y + h, r); p.arcTo(x, y + h, x, y, r); p.arcTo(x, y, x + w, y, r); p.closePath(); return p; };
  const node = (e) => { const t = e.tagName, n = { e, t, tf: undefined, m: null, a: num(e, "opacity", 1), k: [] };
    if (t === "g" || t === "svg") { for (const c of e.children) n.k.push(node(c)); return n; }
    if (t === "image") { n.u = e.dataset.h; n.b = ["x", "y", "width", "height"].map((a) => num(e, a)); return n; }
    if (t === "text") { n.x = num(e, "x"); n.y = num(e, "y"); n.font = `900 ${num(e, "font-size")}px BC`; n.al = { middle: "center", end: "right" }[e.getAttribute("text-anchor")] || "left"; n.fill = e.getAttribute("fill"); n.stroke = paint(e, e.getAttribute("stroke")); n.sw = num(e, "stroke-width", 1); return n; }
    const b = box(e); n.fill = paint(e, e.getAttribute("fill") || "#000", b); n.stroke = paint(e, e.getAttribute("stroke"), b); n.sw = num(e, "stroke-width", 1); n.bb = b;
    if (t === "path") n.p = new Path2D(e.getAttribute("d")); if (t === "rect") n.p = rr(num(e, "x"), num(e, "y"), num(e, "width"), num(e, "height"), num(e, "rx"));
    if (t === "circle" || t === "ellipse") { n.p = new Path2D(); n.p.ellipse(num(e, "cx"), num(e, "cy"), num(e, t === "circle" ? "r" : "rx"), num(e, t === "circle" ? "r" : "ry"), 0, 0, TAU); }
    if (e.hasAttribute("stroke-dasharray")) n.dash = b.L; return n; };
  const S = [...document.querySelectorAll(".sc")].map((e) => ({ w: e.querySelector(".w"), root: node(e.querySelector("svg")), a: +e.dataset.start, b: +e.dataset.start + +e.dataset.duration, imgs: [...new Set([...e.querySelectorAll("[data-h]")].map((x) => x.dataset.h))] }));
  // pictures: small ready-to-draw copies for the scenes around the playhead only, so memory stays low
  let SRC = {}; const BM = {}, max = {}; const want = new Set();
  const load = (u) => { if (u in BM || !SRC[u]) return; BM[u] = null; const { blob, img } = SRC[u], big = /\/(bg|ray|floor)-/.test(u), k = big ? Math.min(1, R * 1.05) : 1, o = { resizeWidth: Math.round(img.naturalWidth * k), resizeHeight: Math.round(img.naturalHeight * k), resizeQuality: "high" };
    const got = (b) => { if (want.has(u)) BM[u] = b; else { b.close(); delete BM[u]; } }; if (!self.createImageBitmap) return; (k < 1 ? createImageBitmap(blob, o) : createImageBitmap(blob)).then(got, () => createImageBitmap(img).then(got, () => {})); };
  let at = -1; const near = (i) => { if (i === at) return; at = i; want.clear(); for (const s of S.slice(Math.max(0, i - 1), i + 4)) s.imgs.forEach((u) => want.add(u)); for (const u in BM) if (!want.has(u) && BM[u]) { BM[u].close(); delete BM[u]; } want.forEach(load); };
  const draw = (n, m, a) => { const e = n.e; const so = e.style.opacity; a *= so !== "" ? +so : n.a; if (a < 0.004) return; const tf = e.getAttribute("transform"); if (tf !== n.tf) { n.tf = tf; n.m = tf ? parse(tf) : null; } if (n.m) m = mul(m, n.m);
    if (n.t === "g" || n.t === "svg") { for (const c of n.k) draw(c, m, a); return; }
    if (n.t === "image") { const [x, y, w, h] = n.b, X = m[0] * (x + w / 2) + m[2] * (y + h / 2) + m[4], Y = m[1] * (x + w / 2) + m[3] * (y + h / 2) + m[5], r = Math.hypot(w, h) / 2 * Math.max(Math.hypot(m[0], m[1]), Math.hypot(m[2], m[3])); if (X + r < 0 || X - r > cv.width || Y + r < 0 || Y - r > cv.height) return;
      const s = BM[n.u] || (SRC[n.u] && SRC[n.u].img); if (!s) return; cx.globalAlpha = a; cx.setTransform(...m); cx.drawImage(s, x, y, w, h); return; }
    cx.globalAlpha = a; cx.setTransform(...m); cx.lineJoin = cx.lineCap = "round";
    if (n.t === "text") { const s = e.textContent; cx.font = n.font; cx.textAlign = n.al; if (n.stroke) { cx.lineWidth = n.sw; cx.strokeStyle = n.stroke; cx.strokeText(s, n.x, n.y); } cx.fillStyle = n.fill; cx.fillText(s, n.x, n.y); return; }
    if (n.fill) { if (n.fill.radial) cx.drawImage(radial(n.fill.radial), n.bb.x, n.bb.y, n.bb.w, n.bb.h); else { cx.fillStyle = n.fill; cx.fill(n.p); } }
    if (n.stroke && n.sw) { cx.lineWidth = n.sw; cx.strokeStyle = n.stroke; if (n.dash) { const o = parseFloat(e.style.strokeDashoffset || 100); if (o > 99.9) return; cx.setLineDash([n.dash, n.dash * 2]); cx.lineDashOffset = o / 100 * n.dash; } cx.stroke(n.p); if (n.dash) cx.setLineDash([]); } };
  const frame = (t) => { let i = 0; S.forEach((s, k) => { if (t >= s.a) i = k; }); near(i); cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.fillStyle = "#1b1318"; cx.fillRect(0, 0, cv.width, cv.height);
    for (const s of S) if (t >= s.a && t < s.b) { const g = s.w._gsap || {}, x = parseFloat(g.x) || 0, y = parseFloat(g.y) || 0, k = g.scaleX === undefined ? 1 : +g.scaleX; if (Math.abs(x) >= W || Math.abs(y) >= H) continue; // .w grows from 540,900
      const m = [R * k, 0, 0, R * k, R * (x + 540 - 540 * k), R * (y + 900 - 900 * k)]; cx.save(); cx.setTransform(...m); cx.beginPath(); cx.rect(0, 0, W, H); cx.clip(); draw(s.root, m, 1); cx.restore(); } };
  let cap = 900, css = 360, slow = 0, seen = 0;
  const size = (cssW) => { css = cssW; const w = Math.round(Math.min(Math.max(360, cssW * Math.min(3, devicePixelRatio || 1)), cap)); if (w === cv.width) return false; cv.width = w; cv.height = Math.round(w * H / W); R = w / W; return true; };
  // a device that cannot keep up gets fewer pixels, not fewer frames
  const pace = (dt) => { if (dt > 0.024) slow++; if (++seen < 40) return; if (slow > 14 && cap > 400) { cap = Math.max(400, Math.round(Math.min(cap, cv.width) * 0.75)); size(css); } slow = seen = 0; };
  return { frame, size, pace, width: () => cv.width, ready: () => [...want].every((u) => BM[u]), pics: (p) => { SRC = p; at = -1; near(0); } };
})();
