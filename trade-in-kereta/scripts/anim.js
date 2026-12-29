const tl = gsap.timeline({ paused: true }), $ = (q) => document.querySelector(q), $$ = (q) => gsap.utils.toArray(q);
const ENV = $ENV; // voice level, 12 per second on the edited timeline
gsap.set(".j", { svgOrigin: "0 0" }); gsap.set(".c", { svgOrigin: "540 960" }); gsap.set("#wipe", { x: 1480, skewX: -12 });
const HOME = { x: 0, y: 0, scale: 1, scaleX: 1, scaleY: 1, rotation: 0, opacity: 1 };
const rest = (from) => Object.fromEntries(Object.keys(from).map((k) => [k, HOME[k]]));
// entrances. Every time is a second on the edited timeline.
const inn = (el, t, from, d = 0.42, ease = "back.out(1.5)", more = {}) => tl.fromTo(el, from, { ...rest(from), duration: d, ease, ...more }, t);
const pop = (el, t, d = 0.36) => inn(el, t, { scale: 0 }, d, "back.out(2.4)");
const slam = (el, t) => tl.fromTo(el, { scale: 3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.17, ease: "power4.in" }, t - 0.13);
const bump = (el, t) => tl.fromTo(el, { scale: 1.32 }, { scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, t);
const drop = (el, t, h = 1500, d = 0.6) => inn(el, t, { y: -h }, d, "bounce.out");
const to = (el, t, v, d = 0.35, ease = "power2.out") => tl.to(el, { ...v, duration: d, ease }, t);
const show = (el, t, v = 1) => tl.set(el, { opacity: v }, t);
const osc = (el, t0, t1, v, d = 0.5) => { const n = Math.max(1, Math.round((t1 - t0) / d)); tl.to(el, { ...v, duration: (t1 - t0) / (n + 1), repeat: n, yoyo: true, ease: "sine.inOut" }, t0); };
const shk = (sc, t, a = 22) => tl.to(`#${sc}-sh`, { keyframes: { x: [0, -a, a * 0.8, -a * 0.5, a * 0.25, 0], y: [0, a * 0.7, -a * 0.5, a * 0.3, 0, 0] }, duration: 0.36, ease: "none" }, t);
const cam = (sc, t, x, y, scale, d = 0.6, ease = "power3.inOut") => tl.to(`#${sc}-cam`, { x: (540 - x) * scale, y: (960 - y) * scale, scale, duration: d, ease }, t);
const cam0 = (sc, x, y, scale) => gsap.set(`#${sc}-cam`, { x: (540 - x) * scale, y: (960 - y) * scale, scale });
const flash = (t, v = 0.85, d = 0.3) => { tl.set("#flash", { opacity: v }, t); tl.to("#flash", { opacity: 0, duration: d, ease: "power2.out" }, t + 0.03); };
// characters: positive arm angles lift away from the body on both sides
const SGN = { al: 1, fl: 1, ar: -1, fr: -1, ll: 1, lr: -1, head: 1, top: 1 };
const pose = (id, p) => Object.entries(p).forEach(([k, r]) => gsap.set(`#${id}-${k}`, { rotation: r * SGN[k] }));
const mv = (id, t, p, d = 0.28, ease = "back.out(1.6)") => Object.entries(p).forEach(([k, r]) => tl.to(`#${id}-${k}`, { rotation: r * SGN[k], duration: d, ease }, t));
const wag = (id, k, t0, t1, a, b, d = 0.2) => { const n = Math.max(1, Math.round((t1 - t0) / d)); tl.fromTo(`#${id}-${k}`, { rotation: a * SGN[k] }, { rotation: b * SGN[k], duration: d, repeat: n, yoyo: true, ease: "sine.inOut", immediateRender: false }, t0); };
const FACES = ["smile", "grin", "shock", "sad", "think", "angry", "talk"];
const face = (id, f, t) => FACES.forEach((n) => { if ($(`#${id}-${n}`)) tl.set(`#${id}-${n}`, { opacity: n === f ? 1 : 0 }, t); });
// the head bounces with the voice (the photo itself is not changed)
const talk = (id, t0, t1) => { face(id, "talk", t0); for (let i = Math.ceil(t0 * 12); i < t1 * 12 - 1; i++) { const v = (ENV[i] || 0) * (i % 2 ? 0.45 : 1); tl.to(`#${id}-nod`, { y: -13 * v, scaleY: 1 + 0.05 * v, scaleX: 1 - 0.02 * v, duration: 1 / 12, ease: "sine.inOut" }, i / 12); } tl.to(`#${id}-nod`, { y: 0, scaleY: 1, scaleX: 1, duration: 0.1 }, t1); };
// cars always drive in nose first
const drive = (id, t, from, d = 0.8, turns = 3, ease = "power3.out") => { const f = +$("#" + id).dataset.face || 1; tl.fromTo("#" + id, { x: -f * Math.max(1000, Math.abs(from)) }, { x: 0, duration: d, ease }, t); tl.to(`#${id}-b`, { keyframes: { y: [0, 7, -5, 0], rotation: [0, f * 1.6, -f * 0.6, 0] }, duration: 0.36 }, t + d * 0.72); };
// a short roll to a soft stop, for cars that already stand at their own side
const roll2 = (id, t, from, d) => { if (from) tl.fromTo("#" + id, { x: from }, { x: 0, duration: d, ease: "power2.out" }, t); const f = +$("#" + id).dataset.face || 1; tl.to(`#${id}-b`, { keyframes: { y: [0, 6, -3, 0], rotation: [0, f * 1.3, -f * 0.4, 0] }, duration: 0.42 }, t + d * 0.7); };
const roll = (id, t0, t1, x, turns = 3) => { tl.to("#" + id, { x, duration: t1 - t0, ease: "none" }, t0); $$(`#${id}-w1,#${id}-w2`).forEach((w) => tl.to(w, { rotation: -360 * turns, duration: t1 - t0, ease: "none" }, t0)); };
const lamp = (id, t) => tl.to(`#${id}-lamp`, { keyframes: { opacity: [0, 1, 0.1, 1, 0.75] }, duration: 0.45, ease: "none" }, t);
const rm = (n) => "RM" + Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g, ",");
const cnt = (el, t, d, a, b) => { tl.set(el, { textContent: rm(a) }, 0); for (let i = 1; i <= 12; i++) tl.set(el, { textContent: rm(i === 12 ? b : (a + (b - a) * (1 - (1 - i / 12) ** 2)) / 100 | 0 ? Math.round((a + (b - a) * (1 - (1 - i / 12) ** 2)) / 100) * 100 : 0) }, t + (d * i) / 12); };
const fall = (cls, t0, t1, d = 1.5, spin = 260) => $$("." + cls).forEach((e, i) => { const dd = d * (0.8 + ((i * 7) % 5) * 0.12), n = Math.ceil((t1 - t0) / dd); tl.fromTo(e, { y: -160, rotation: (i * 47) % 180 }, { y: 2100, rotation: ((i * 47) % 180) + (i % 2 ? spin : -spin), duration: dd, repeat: n, ease: "none" }, t0 + ((i * 0.37) % 1) * dd * 0.9); });
const stream = (cls, t0, t1, dx, dy, arc = 420, d = 0.6) => { const L = $$("." + cls), gap = (t1 - t0 - d) / Math.max(1, L.length - 1); L.forEach((e, i) => { const t = t0 + gap * i; tl.set(e, { opacity: 0 }, 0); tl.set(e, { opacity: 1 }, t); tl.to(e, { x: dx, rotation: i % 2 ? 300 : -300, duration: d, ease: "none" }, t); tl.to(e, { y: dy / 2 - arc, duration: d / 2, ease: "power2.out" }, t); tl.to(e, { y: dy, duration: d / 2, ease: "power2.in" }, t + d / 2); tl.set(e, { opacity: 0 }, t + d); }); };
const poof = (id, t) => { tl.fromTo("#" + id, { scale: 0, opacity: 1, rotation: -30 }, { scale: 1.25, rotation: 20, duration: 0.22, ease: "back.out(2)" }, t); tl.to("#" + id, { scale: 1.7, opacity: 0, duration: 0.25 }, t + 0.24); };

// SCENE CHANGES. T is the cut, on the word. One family, transforms only:
// idle motion (a2..b2) rests while a push moves both pictures, so the browser only slides two finished pictures.
// push = camera swings to the next set, both pictures locked edge to edge; zoom = fly into the old one and land in the new one; wipe = brand band, chapters only
[$SCENES].forEach(([id, a, b, tr, prev, T, a2, b2], i) => {
  const w = "#" + id + " .w", p = prev && "#" + prev + " .w", g = `#${id}-dr`;
  tl.fromTo(g, { scale: 1.0, svgOrigin: "540 900" }, { scale: 1 + Math.min(0.1, 0.022 * (b2 - a2)), svgOrigin: "540 900", duration: b2 - a2, ease: "none" }, a2);
  if ($(`#${id} [id$="-bg"]`)) tl.fromTo(`#${id} [id$="-bg"]`, { scale: 1.05, x: i % 2 ? 12 : -12 }, { scale: 1.05 - Math.min(0.045, 0.012 * (b2 - a2)), x: i % 2 ? -12 : 12, duration: b2 - a2, ease: "none" }, a2); // the set moves less than what stands in front of it
  if ($(`#${id} [id$="-cl"]`)) tl.fromTo(`#${id} [id$="-cl"]`, { x: 26 }, { x: -46, duration: b2 - a2, ease: "none" }, a2);
  if (tr[0] === "p" && p) { const k = tr === "pushu" ? "y" : "x", D = k === "y" ? 1920 : tr === "pushr" ? -1080 : 1080, t0 = T - $LEAD, d = $LEAD + $TAIL, ease = "power2.inOut", m = { duration: d, ease, immediateRender: false };
    tl.fromTo(w, { [k]: D }, { [k]: 0, duration: d, ease }, t0); tl.fromTo(p, { [k]: 0 }, { [k]: -D, ...m }, t0);
    tl.set("#streak", { rotation: k === "y" ? 90 : 0 }, t0); tl.fromTo("#streak", { opacity: 0 }, { opacity: 0.5, duration: d / 2, ease: "sine.in", immediateRender: false }, t0); tl.to("#streak", { opacity: 0, duration: d / 2, ease: "sine.out" }, t0 + d / 2); }
  if (tr === "zoom") { if (p) tl.fromTo(p, { scale: 1 }, { scale: 1.42, duration: 0.17, ease: "power2.in", immediateRender: false }, T - 0.17); tl.fromTo(`#${id}-zm`, { scale: 0.875 }, { scale: 1, duration: 0.42, ease: "power3.out" }, T - 0.02); }
  if (tr === "wipe") { tl.fromTo("#wipe", { x: 1480 }, { x: -2520, duration: 0.56, ease: "sine.inOut", immediateRender: false }, T - 0.28); tl.fromTo(`#${id}-zm`, { scale: 0.9 }, { scale: 1, duration: 0.5, ease: "power2.out" }, T); }
});
// every character breathes and blinks
[$PEOPLE].forEach(([id, a, b], k) => { osc(`#${id}-top`, a, b, { y: -7 }, 0.55); for (let t = a + 0.7 + (k % 5) * 0.23; t < b - 0.1; t += 2.3) { if ($(`#${id}-lid`)) tl.set(`#${id}-lid`, { opacity: 1 }, t), tl.set(`#${id}-lid`, { opacity: 0 }, t + 0.09); } });
// louder words push the whole picture, by as much as the voice does
[$HITS].forEach(([t, e]) => { tl.to("#world", { scale: 1 + 0.045 * e, duration: 0.08, ease: "power2.out" }, t); tl.to("#world", { scale: 1, duration: 0.26, ease: "power2.inOut" }, t + 0.09); });
// CAPTIONS: the spoken word turns yellow; loud words jump, quiet words stay small
$$(".cap").forEach((c) => {
  const s = [...c.querySelectorAll("span")]; tl.fromTo(c.firstElementChild, { scale: 0.82, y: 26 }, { scale: 1, y: 0, duration: 0.15, ease: "back.out(2)" }, +c.dataset.start);
  s.forEach((w, i) => { const t = +w.dataset.t, e = +w.dataset.e, k = 1.05 + 0.09 * Math.max(0, e), n = s[i + 1], f = { immediateRender: false };
    tl.fromTo(w, { color: "#fff", scale: 1 }, { color: "#fff200", scale: k, duration: 0.07, ease: "power2.out", ...f }, t);
    if (n) tl.fromTo(w, { color: "#fff200", scale: k }, { color: "#fff", scale: 1, duration: 0.09, ...f }, Math.max(+n.dataset.t, t + 0.07)); });
});
