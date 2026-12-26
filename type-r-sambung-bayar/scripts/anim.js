      const tl = gsap.timeline({ paused: true });
      // helpers: every time below is a second on the edited timeline
      const slam = (el, t) => tl.fromTo(el, { scale: 1.7, opacity: 0, rotation: -14 }, { scale: 1, opacity: 1, rotation: -7, duration: 0.2, ease: "power4.in" }, t - 0.2);
      const slide = (el, t, x = -900) => tl.fromTo(el, { x }, { x: 0, duration: 0.32, ease: "power4.out" }, t);
      const pop = (el, t) => tl.fromTo(el, { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)" }, t);
      const draw = (el, t, d = 0.25) => tl.to(el, { strokeDashoffset: 0, duration: d, ease: "power2.out", autoRound: false }, t);
      const leave = (el, t) => tl.to(el, { x: 1100, duration: 0.2, ease: "power3.in" }, t);
      const cam = (t, scale, d = 0) => (d ? tl.to("#cam", { scale, duration: d, ease: "power2.inOut" }, t) : tl.set("#cam", { scale }, t));
      const kick = (t, by = 1.1, d = 0.3) => tl.fromTo("#cam", { scale: by }, { scale: 1, duration: d, ease: "power3.out", immediateRender: false }, t);
      const shake = (t, a = 14) => tl.to("#cam", { keyframes: { x: [0, -a, a * 0.8, -a * 0.5, a * 0.3, 0], y: [0, a * 0.6, -a * 0.6, a * 0.3, 0, 0] }, duration: 0.3, ease: "none" }, t);

      // CARTOON RIG: joints rotate about fixed points in each figure's own 400x800 space
      const J = { al: "118 334", ar: "282 334", fl: "118 424", fr: "282 424", ll: "162 566", lr: "238 566", head: "200 290", top: "200 574" };
      const pose = (id, p) => Object.entries(p).forEach(([k, r]) => gsap.set(`#${id}-${k}`, { rotation: r, svgOrigin: J[k] }));
      const move = (id, k, r, t, d = 0.18, more = {}) => tl.to(`#${id}-${k}`, { rotation: r, svgOrigin: J[k], duration: d, ease: "power2.out", ...more }, t);
      const face = (id, f, t = 0) => ["smile", "shock", "sad"].forEach((n) => tl.set(`#${id}-${n}`, { opacity: n === f ? 1 : 0 }, t));
      const wag = (id, k, a, b, t, d, n) => tl.fromTo(`#${id}-${k}`, { rotation: a, svgOrigin: J[k] }, { rotation: b, svgOrigin: J[k], duration: d, yoyo: true, repeat: n, ease: "sine.inOut", immediateRender: false }, t);
      const enter = (el, t, from) => tl.fromTo(el, from, { x: 0, y: 0, scale: 1, duration: 0.34, ease: "back.out(1.5)" }, t);
      const jolt = (el, t, a = 26) => tl.to(el, { keyframes: { x: [0, -a, a * 0.8, -a * 0.5, a * 0.3, 0], y: [0, a * 0.7, -a * 0.6, a * 0.3, 0, 0], scale: [1.09, 1.09, 1.08, 1.05, 1.03, 1] }, duration: 0.34, ease: "none" }, t);
      const flash = (el, t, v = 0.95) => { tl.set(el, { opacity: v }, t); tl.to(el, { opacity: 0, duration: 0.26, ease: "power2.out" }, t + 0.03); };
      const boom = (el, t, s = 1) => tl.fromTo(el, { scale: 0, rotation: -40 }, { scale: s, rotation: 0, duration: 0.2, ease: "back.out(1.6)" }, t);
      gsap.utils.toArray(".rays").forEach((r) => { const s = r.closest("section"); tl.fromTo(r, { rotation: 0 }, { rotation: 40, duration: +s.dataset.duration, ease: "none" }, +s.dataset.start); });
      gsap.utils.toArray(".toonsc").forEach((s) => tl.fromTo("#" + s.id + " .drift", { scale: 1 }, { scale: 1 + 0.022 * Math.min(+s.dataset.duration, 3), duration: +s.dataset.duration, ease: "none" }, +s.dataset.start));
      gsap.set(["#abu-ll", "#abu-lr"], { opacity: 0 }); // behind the car; they poked out when he is thrown back
      // WIPE: a slanted edge crosses right to left. "in" reveals the scene behind it, "out" reveals the footage, which never moves or scales.
      const L = (x) => `polygon(-600px 0px, ${x + 160}px 0px, ${x - 160}px 1920px, -600px 1920px)`, R = (x) => `polygon(${x + 160}px 0px, 1800px 0px, 1800px 1920px, ${x - 160}px 1920px)`;
      [$WIPES].forEach(([id, dir, t, n]) => {
        const p = dir === "in" ? R : L, w = { duration: 0.34, ease: "sine.inOut" };
        const caps = gsap.utils.toArray(`.cap[data-scene="${id}"]`).filter((c) => dir === "out" && +c.dataset.start + +c.dataset.duration > t).map((c) => "#" + c.id);
        ["#" + id, ...caps].forEach((el) => tl.fromTo(el, { clipPath: p(1400) }, { clipPath: p(-320), ...w, immediateRender: dir === "in" }, t));
        tl.fromTo("#bar-" + n + " > div", { x: 1400 }, { x: -320, ...w }, t);
      });
      gsap.utils.toArray(".cap").forEach((c) => {
        const t0 = +c.dataset.start, end = t0 + +c.dataset.duration, w = [...c.querySelectorAll("span")];
        if (t0 > 0) tl.fromTo("#" + c.id + " p", { scale: 0.7 }, { scale: 1, duration: 0.16, ease: "back.out(2.4)" }, t0);
        w.forEach((s, i) => { tl.set(s, { color: "#ffd23f" }, +s.dataset.t); if (w[i + 1]) tl.set(s, { color: "#ffffff" }, +w[i + 1].dataset.t); });
      });

      // HOOK: two men bargain over a key, then BOOM on "apa pasal"
      pose("ali", { al: 28, fl: 30, ar: -58, fr: -52 }); pose("abu", { al: 58, fl: 52, ar: -28, fr: -30 }); face("ali", "smile"); face("abu", "smile");
      wag("ali", "ar", -58, -78, 0, 0.26, 7); wag("abu", "al", 58, 80, 0.12, 0.24, 7); wag("ali", "head", -5, 6, 0, 0.32, 5); wag("abu", "head", 6, -5, 0, 0.29, 6); wag("abu", "fr", -30, -80, 0.3, 0.22, 7);
      tl.fromTo("#hook-t", { scale: 1.08 }, { scale: 1, duration: 0.3, ease: "power3.out" }, 0); tl.to("#hook-t span", { y: -16, duration: 0.14, yoyo: true, repeat: 1, stagger: 0.12 }, @1.4);
      tl.fromTo("#hook-car", { scale: 0.97 }, { scale: 0.93, duration: 0.35, ease: "power3.out" }, 0); tl.set("#hook-car .lamp", { opacity: 0 }, 0);
      [0.45, 1.45].forEach((t) => tl.to("#hook-car .lamp", { keyframes: { opacity: [0, 1, 0.1, 1, 0] }, duration: 0.42, ease: "none" }, t)); tl.fromTo("#hk-sheen", { x: -320, skewX: -18 }, { x: 1200, skewX: -18, duration: 0.8, ease: "power2.inOut" }, 0.75);
      tl.to("#hook-car", { keyframes: { y: [0, -90, 0, -22, 0], scale: [0.93, 0.99, 0.95, 0.97, 0.95] }, duration: 0.5, ease: "none" }, @2.03); tl.to("#hook-car .lamp", { opacity: 0.9, duration: 0.08 }, @2.04);
      face("ali", "shock", @2.0); face("abu", "shock", @2.0); flash("#boom-f", @2.02); boom("#boom-b", @2.02); boom("#boom-r", @2.05); tl.fromTo("#boom-t", { scale: 0 }, { scale: 1, duration: 0.2, ease: "back.out(2.6)" }, @2.08);
      tl.to("#ali", { x: -190, y: 120, rotation: -20, duration: 0.3, ease: "power4.out" }, @2.03); tl.to("#abu", { x: 190, y: 120, rotation: 20, duration: 0.3, ease: "power4.out" }, @2.03);
      tl.to("#hook-t", { scale: 1.5, opacity: 0, duration: 0.12 }, @2.02); jolt("#hook .stage", @2.05, 40); tl.to("#boom-t", { scale: 1.08, duration: 0.3, ease: "none" }, @2.3);
     
      slide("#tease-c", @3.06);
      tl.fromTo(".lot", { y: -1700 }, { y: 0, duration: 0.38, ease: "bounce.out", stagger: 0.08 }, @3.97);
     

      // SEBAB 1 / SEBAB 2
      // owner under a pile of instalments
      pose("own", { al: 30, fl: 20, ar: -30, fr: -20 }); face("own", "smile"); face("own", "sad", @10.4); enter("#own", @9.3, { y: 900 }); pop("#why1 .num", @9.3);
      gsap.utils.toArray(".bill2").forEach((b, i) => tl.fromTo(b, { x: i % 2 ? 900 : -900, y: -900, rotation: i % 2 ? 160 : -160 }, { x: 0, y: 0, rotation: [-9, 8, 6, -7, 12, -11][i], duration: 0.36, ease: "power3.out" }, @10.35 + i * 0.27));
      move("own", "al", 128, @11.05, 0.25); move("own", "fl", 62, @11.05, 0.25); move("own", "ar", -128, @11.05, 0.25); move("own", "fr", -62, @11.05, 0.25); wag("own", "head", -9, 9, @11.2, 0.12, 9);
      face("own", "shock", @12.2); slam("#why1-s", @12.23); jolt("#why1 .stage", @12.23, 20);
      // buyer's papers are turned down at the counter
      pose("buy", { al: 20, fl: 20, ar: -62, fr: -34 }); pose("off", { al: 34, fl: 58, ar: -20, fr: -40 }); face("buy", "smile"); face("off", "smile"); pop("#why2 .num", @12.82); enter("#buy", @13.2, { x: -800 }); wag("buy", "head", -5, 5, @13.4, 0.25, 5);
      tl.fromTo("#dok", { x: -620, y: 260, rotation: -40, scale: 0.4 }, { x: 0, y: 0, rotation: -5, scale: 1, duration: 0.4, ease: "back.out(1.4)" }, @14.7);
      boom("#dok-x", @15.26); draw("#dok-x path", @15.3, 0.18); jolt("#why2 .stage", @15.3, 22); face("off", "sad", @15.26); face("buy", "shock", @15.3); face("buy", "sad", @16.1); wag("off", "head", -10, 10, @15.35, 0.13, 9); move("buy", "ar", -14, @16.1, 0.3); move("buy", "head", 9, @16.1, 0.3);
     

      // DEPOSIT: the bag leaves the sambung-bayar man and lands in the b@nk
      pose("jual", { al: 30, fl: 36, ar: -70, fr: -60 }); face("jual", "smile"); tl.set("#half", { skewX: -8 }, 0); enter("#jual", @18.5, { y: 900 }); pop("#tag-s", @18.72); wag("jual", "ar", -70, -96, @18.8, 0.2, 13); wag("jual", "head", -6, 6, @18.8, 0.27, 11);
      tl.fromTo("#bnk", { y: 1900 }, { y: 0, duration: 0.45, ease: "back.out(1.3)" }, @19.2); tl.fromTo("#bnk .col", { scaleY: 0, svgOrigin: "211 366" }, { scaleY: 1, svgOrigin: "211 366", duration: 0.3, stagger: 0.07, ease: "power3.out" }, @19.5); tl.fromTo("#bnk-roof", { y: -500 }, { y: 0, duration: 0.4, ease: "bounce.out" }, @19.75);
      tl.fromTo("#bag", { x: 0, y: -900 }, { x: 0, y: 0, duration: 0.42, ease: "bounce.out" }, @20.3); tl.to("#bag", { y: -70, scaleY: 1.1, duration: 0.15, yoyo: true, repeat: 3, ease: "sine.out" }, @21.52); tl.fromTo("#bag", { rotation: 0 }, { rotation: -14, duration: 0.2, immediateRender: false }, @22.4);
      tl.to("#bag", { x: 268, duration: 0.7, ease: "none" }, @22.62); tl.to("#bag", { y: -150, duration: 0.3, ease: "power2.out" }, @22.62); tl.to("#bag", { y: 560, scale: 0.35, rotation: 300, duration: 0.4, ease: "power2.in" }, @22.92); tl.set("#bag", { opacity: 0 }, @23.34);
      face("jual", "shock", @22.62); face("jual", "sad", @23.32); move("jual", "ar", -10, @23.32, 0.25); move("jual", "fr", -10, @23.32, 0.25);
      tl.fromTo("#coin-b", { scale: 0, opacity: 1 }, { scale: 1.5, opacity: 0, duration: 0.45, ease: "power2.out" }, @23.33); tl.to("#bnk", { scaleY: 0.86, scaleX: 1.1, duration: 0.09, yoyo: true, repeat: 3, transformOrigin: "50% 100%" }, @23.33); boom("#bnk-ok", @23.42); draw("#bnk-ok path", @23.5, 0.18);

      // SURAT HITAM PUTIH
     
      tl.fromTo("#paper-c", { y: 1500, rotation: 14 }, { y: 0, rotation: -4, duration: 0.42, ease: "power3.out" }, @30.5); draw("#paper-c path", @30.95, 0.5);
      pose("p1", { al: 24, fl: 20, ar: -72, fr: -40 }); pose("p2", { al: 72, fl: 40, ar: -24, fr: -20 }); ["p1", "p2"].forEach((p) => { face(p, "smile"); face(p, "shock", @32.2); face(p, "sad", @33.25); }); enter("#p1", @30.5, { x: -700 }); enter("#p2", @30.5, { x: 700 }); wag("p1", "ar", -72, -88, @30.8, 0.18, 7); wag("p2", "al", 72, 88, @30.8, 0.18, 7);
      tl.to("#storm", { opacity: 0.86, duration: 0.4 }, @31.57); tl.fromTo("#cl1", { x: -700 }, { x: 0, duration: 0.5, ease: "power3.out" }, @31.6); tl.fromTo("#cl2", { x: 700 }, { x: 0, duration: 0.5, ease: "power3.out" }, @31.6);
      flash("#bolt-f", @32.2); tl.fromTo("#bolt", { opacity: 0, y: -160 }, { opacity: 1, y: 0, duration: 0.07 }, @32.18); tl.to("#bolt", { opacity: 0, duration: 0.2 }, @32.75); slam("#paper-s", @32.24); jolt("#paper .stage", @32.24, 34);
      ["p1", "p2"].forEach((p) => { move(p, "al", 140, @32.24, 0.16); move(p, "ar", -140, @32.24, 0.16); wag(p, "top", -3, 3, @32.6, 0.06, 28); }); flash("#bolt-f", @33.31, 0.6); jolt("#paper .stage", @33.31, 18);
     

      // LAYAK?
      slide("#check-1", @35.36); draw("#check-1 path", @36.02, 0.16); slide("#check-2", @36.48); draw("#check-2 path", @37.0, 0.16); leave(["#check-1", "#check-2"], @37.29);

      // THE CAR, THEN THE PRICE
      const wipe = (el, from, to, t, d, ease) => tl.fromTo(el, { x: from, skewX: -14 }, { x: to, skewX: -14, duration: d, ease }, t);
      const T = @37.8;
      wipe("#t-w1", -2700, 0, T, 0.24, "power3.in"); wipe("#t-w2", -2700, 0, T + 0.07, 0.24, "power3.in");
      tl.set("#t-w3", { x: 2900 }, 0);
      tl.fromTo("#t-world", { opacity: 0 }, { opacity: 1, duration: 0.01 }, T + 0.3); tl.fromTo("#t-world", { scale: 1.16 }, { scale: 1, duration: 0.7, ease: "power3.out" }, T + 0.3);
      tl.fromTo("#t-streaks i", { x: 1500 }, { x: -1300, duration: 0.5, ease: "none", stagger: { each: 0.045, repeat: 3 } }, T + 0.25);
      tl.fromTo("#t-hc", { scaleX: 1.7, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.5, ease: "power4.out", transformOrigin: "0% 50%" }, T + 0.32);
      tl.fromTo("#t-fl5 span", { y: 360, rotation: 8 }, { y: 0, rotation: 0, duration: 0.42, ease: "power4.out", stagger: 0.07 }, T + 0.34);
      tl.fromTo("#t-echo", { x: 260 }, { x: -120, duration: 2.6, ease: "none" }, T + 0.3);
      tl.fromTo("#t-car", { x: 1250, filter: "blur(22px)" }, { x: 0, filter: "blur(0px)", duration: 0.5, ease: "power4.out" }, T + 0.44); tl.to("#t-car", { x: -26, duration: 1.75, ease: "none" }, T + 0.94);
      tl.fromTo("#t-name span", { x: -900 }, { x: 0, duration: 0.36, ease: "power4.out" }, T + 0.7); tl.fromTo("#t-name em", { x: 700, opacity: 0 }, { x: 0, opacity: 1, duration: 0.34, ease: "power4.out" }, @38.62);
      tl.fromTo([".lamp"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);
      tl.to(["#t-l1", "#t-l2"], { keyframes: { opacity: [0, 1, 0.15, 1, 0.6] }, duration: 0.42, ease: "none" }, @38.72); tl.fromTo("#t-sheen", { x: -320, skewX: -18 }, { x: 1200, skewX: -18, duration: 0.7, ease: "power2.inOut" }, @38.85);
      tl.fromTo("#t-sub", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.26, ease: "power4.out" }, @39.5);
      tl.to("#t-world", { scale: 1.06, duration: 1.55, ease: "none" }, @39.45);
      
      
      gsap.utils.toArray(".bill").forEach((el, i) => tl.fromTo(el, { y: 0, rotation: i * 41, x: 0 }, { y: 2050, rotation: i * 41 + 420 + (i % 4) * 90, x: ((i % 5) - 2) * 50, duration: 1.35 + (i % 6) * 0.13, ease: "power1.in" }, @40.667 + (i % 9) * 0.045));

      // PROOF
      tl.fromTo("#cr-a", { x: -400 }, { x: 0, duration: 0.72, ease: "power1.in" }, @43.62); tl.fromTo("#cr-b", { x: 400 }, { x: 0, duration: 0.72, ease: "power1.in" }, @43.62); [["cra", "122 176", "398 176"], ["crb", "122 176", "398 176"]].forEach(([c, a, b]) => { tl.to(`#${c}-w1`, { rotation: -720, svgOrigin: a, duration: 0.72, ease: "none" }, @43.62); tl.to(`#${c}-w2`, { rotation: -720, svgOrigin: b, duration: 0.72, ease: "none" }, @43.62); });
      flash("#cr-f", @44.35); boom("#cr-r", @44.35); boom("#cr-y", @44.38); jolt("#noacc .stage", @44.35, 44); tl.to("#cr-a", { x: -30, y: -110, rotation: 22, scaleX: 0.86, duration: 0.3, ease: "power3.out" }, @44.36); tl.to("#cr-b", { x: 30, y: -110, rotation: -22, scaleX: 0.86, duration: 0.3, ease: "power3.out" }, @44.36);
      gsap.utils.toArray(".bit").forEach((b, i) => { const a = (i / 12) * Math.PI * 2 + 0.2; tl.fromTo(b, { x: 0, y: 0, opacity: 0 }, { x: Math.cos(a) * (430 + (i % 3) * 90), y: Math.sin(a) * (430 + (i % 4) * 80), rotation: 300 + i * 50, opacity: 1, duration: 0.5, ease: "power3.out" }, @44.36); });
      draw("#ban circle", @44.62, 0.1); draw("#ban path", @44.68, 0.08); slam("#noacc-s", @44.8); jolt("#noacc .stage", @44.8, 16);
      slide("#grade-c", @45.85); tl.fromTo("#grade-a", { y: 0 }, { y: -840, duration: 0.7, ease: "power3.out" }, @46.0); tl.fromTo("#grade-b", { y: 0 }, { y: -3150, duration: 0.72, ease: "power3.out" }, @46.0);
      tl.fromTo("#needle", { rotation: -135, svgOrigin: "400 400" }, { rotation: 100, svgOrigin: "400 400", duration: 0.95, ease: "power3.inOut" }, @47.6); tl.to("#needle", { rotation: 94, svgOrigin: "400 400", duration: 0.06, yoyo: true, repeat: 5 }, @48.56); tl.fromTo("#dial", { scale: 0.7 }, { scale: 1, duration: 0.4, ease: "back.out(1.6)" }, @47.36);
      slide("#odo-c", @47.42); [0, 11, 17, 20, 20].forEach((n, i) => tl.fromTo("#odo-" + i, { y: 0 }, { y: -210 * [1, 17, 10, 20, 20][i], duration: 0.72 + i * 0.05, ease: "power3.out" }, @47.7));
      tl.fromTo("#ptag", { scale: 0, rotation: -30 }, { scale: 1, rotation: -6, duration: 0.3, ease: "back.out(2)" }, @49.4); tl.fromTo("#ptag", { rotation: -6 }, { rotation: 5, duration: 0.17, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, @49.72);

      // MODS: one numbered chip per part
      kick(@50.47, 1.05, 0.6); slide("#mod1-c", @50.55); tl.fromTo("#mod1-f", { scale: 1.35, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }, @50.6);
      kick(@52.14, 1.05, 0.6); slide("#mod2-c", @52.25);
      kick(@54.2, 1.05, 0.6); slide("#mod3-c", @54.28); tl.fromTo("#mod3-f", { scale: 1.35, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }, @54.35);
      slide("#mod4-c", @57.03); leave("#mod4-c", @59.45);
     
     

      // LAMPU: dim on "malam", glow on "terang". The light follows the sill plate.
      [[@66.3, 690, 1310, 0], [@66.6, 700, 1360, 0.3], [@66.8, 620, 1332, 0.2], [@67.0, 640, 1408, 0.2], [@67.2, 520, 1540, 0.2], [@67.4, 480, 1600, 0.2]].forEach(([t, x, y, d]) =>
        d ? tl.to(["#night-d", "#night-g"], { x, y, duration: d, ease: "none" }, t - d) : tl.set(["#night-d", "#night-g"], { x, y }, t));
      tl.fromTo("#night-d", { opacity: 0 }, { opacity: 1, duration: 0.18 }, @66.44);
      tl.fromTo("#night-g", { opacity: 0 }, { opacity: 1, duration: 0.12 }, @66.8); tl.to("#night-g", { opacity: 0.65, duration: 0.14, yoyo: true, repeat: 3 }, @66.93);

      // STOCK
      pop("#stk-n", @71.1); slide("#stk-u", @71.3, 900); tl.fromTo("#stk-1", { x: -1100 }, { x: 0, duration: 0.42, ease: "power4.out" }, @70.98);
      tl.fromTo("#stk-2", { x: 1000 }, { x: 0, duration: 0.36, ease: "power4.out" }, @72.0); slam("#stock-s", @73.14); jolt("#stock .stage", @73.14, 20);

      // SIAPA CEPAT: a foot race for the key
      ["r1", "r2"].forEach((r, i) => { pose(r, { top: 9 }); face(r, "smile"); [["ll", 40, -40], ["lr", -40, 40], ["al", -30, 60], ["ar", 30, -60]].forEach(([k, a, b]) => wag(r, k, a, b, @76.24 + i * 0.05, 0.12, 11)); tl.fromTo(`#${r}-fl`, { rotation: -70, svgOrigin: J.fl }, { rotation: -70, svgOrigin: J.fl, duration: 0.01 }, 0); tl.fromTo(`#${r}-fr`, { rotation: -70, svgOrigin: J.fr }, { rotation: -70, svgOrigin: J.fr, duration: 0.01 }, 0); tl.to("#" + r, { y: -46, duration: 0.12, yoyo: true, repeat: 11, ease: "sine.out" }, @76.24 + i * 0.05); });
      tl.fromTo("#r1", { x: -420 }, { x: 300, duration: 1.4, ease: "power1.in" }, @76.24); tl.fromTo("#r2", { x: 260 }, { x: 80, duration: 1.4, ease: "none" }, @76.24); tl.fromTo("#track i", { x: 0 }, { x: -1900, duration: 1.8, ease: "none" }, @76.24); tl.fromTo("#gkey", { rotation: -14 }, { rotation: 14, duration: 0.16, yoyo: true, repeat: 8, ease: "sine.inOut" }, @76.24);
      face("r2", "sad", @77.63); face("r1", "smile", @77.63); move("r1", "ar", -112, @77.76, 0.12); boom("#win", @77.63, 0.9); tl.to("#gkey", { scale: 1.45, duration: 0.18, ease: "back.out(3)" }, @77.65); jolt("#race .stage", @77.65, 18);
     

      // PERKS
      slide("#perk-1", @78.36); draw("#perk-1 path", @78.6, 0.16); slide("#perk-2", @79.17); draw("#perk-2 path", @79.97, 0.16); slide("#perk-3", @80.29); draw("#perk-3 path", @80.99, 0.16); leave(["#perk-1", "#perk-2", "#perk-3"], @81.42);
      slide("#rozy-c", @82.11);

      // END CARD: the hand covers the lens, the card takes over
      const E = $END;
      wipe("#e-w1", -2700, 2900, E - 0.3, 0.5, "power1.inOut"); wipe("#e-w2", -2700, 2900, E - 0.22, 0.5, "power1.inOut");
      tl.fromTo(["#end-pic", "#end-shade"], { opacity: 0 }, { opacity: 1, duration: 0.01 }, E - 0.02);
      tl.fromTo("#end-pic", { scale: 1.22 }, { scale: 1.08, duration: 0.8, ease: "power3.out" }, E - 0.02); tl.to("#end-pic", { scale: 1.02, duration: 2.6, ease: "none" }, E + 0.78);
      tl.fromTo("#end-1", { y: 110 }, { y: 0, duration: 0.4, ease: "power4.out" }, E + 0.15); tl.fromTo("#end-2", { y: 150 }, { y: 0, duration: 0.42, ease: "power4.out" }, E + 0.23);
      tl.fromTo("#end-rule", { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "power4.out", transformOrigin: "0% 50%" }, E + 0.35);
      tl.fromTo("#end-3", { y: 170 }, { y: 0, duration: 0.42, ease: "power4.out" }, E + 0.43); tl.fromTo("#end-4", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, E + 0.63);
      tl.to(["#end-l1", "#end-l2"], { keyframes: { opacity: [0, 0.9, 0.1, 0.9, 0.45] }, duration: 0.45, ease: "none" }, E + 0.58); tl.fromTo("#end-sheen", { x: -320, skewX: -18 }, { x: 1100, skewX: -18, duration: 0.9, ease: "power2.inOut" }, E + 0.78);
      tl.fromTo("#end-cta", { x: -1000 }, { x: 0, duration: 0.42, ease: "power4.out" }, E + 0.93); tl.to("#end-cta", { scale: 1.05, duration: 0.26, yoyo: true, repeat: 3, ease: "sine.inOut" }, E + 1.63);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
