/* apple-kinetic engine: builds the whole reel from CONTENT (content.json) as one paused GSAP timeline.
   Scene types: build, follow, small, starwipe, line, ctasmall. All y values are "band" y (ref 1080x1350 space);
   stage y = band y + bandTop. Tweens/sets only (no callbacks), registered after fonts load. */
(function () {
  function loadJSON(p) { var x = new XMLHttpRequest(); x.open('GET', p, false); x.send(); return JSON.parse(x.responseText); }
  var C = window.CONTENT || loadJSON('content.json');
  var stage = document.getElementById('stage');
  if (C.duration) stage.setAttribute('data-duration', String(C.duration));
  var OFF = C.bandTop == null ? 285 : C.bandTop;
  var FAM = C.fontFamily || "'Inter', sans-serif";
  var F = 1 / 30;
  var tl = gsap.timeline({ paused: true });
  var BASE = 0.9; // baseline / font-size, measured after fonts load
  var svgNS = 'http://www.w3.org/2000/svg';
  var defs, filterCount = 0;

  function el(tag, css, parent, cls) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (css) for (var k in css) e.style[k] = css[k];
    (parent || stage).appendChild(e);
    return e;
  }
  function W(w) { return typeof w === 'string' ? { t: w } : w; }
  // "I'm *looking for* my key." -> [{t:"I'm"},{t:"looking",accent:true},{t:"for",accent:true},...]
  function parseWords(words) {
    if (typeof words !== 'string') return words;
    var acc = false;
    return words.trim().split(/\s+/).map(function (tok) {
      var st = tok.charAt(0) === '*', en = tok.length > 1 && tok.charAt(tok.length - 1) === '*';
      var t = tok.replace(/^\*/, '').replace(/\*$/, '');
      var a = acc || st;
      if (st && !en) acc = true;
      if (en) acc = false;
      return a ? { t: t, accent: true } : { t: t };
    });
  }
  function autoTimes(s, n, gap) {
    if (s.times) return s.times;
    var out = []; for (var i = 0; i < n; i++) out.push(+(s.start + (s.firstDelay || 0) + i * (s.interval || gap)).toFixed(3)); return out;
  }
  function makeLine(words, fs, opt, parent) {
    opt = opt || {};
    var line = el('div', {
      position: 'absolute', left: '0px', top: '0px', whiteSpace: 'pre', lineHeight: '1',
      fontFamily: FAM, fontWeight: String(opt.weight || 500), fontStyle: opt.italic ? 'italic' : 'normal',
      fontSize: fs + 'px', letterSpacing: (opt.tracking == null ? (C.tracking == null ? -0.06 : C.tracking) : opt.tracking) + 'em',
      fontOpticalSizing: 'auto', color: opt.color || '#000'
    }, parent);
    if (opt.maxWidth) { // wrapped, centred block (readable small lines)
      line.style.whiteSpace = 'normal'; line.style.width = opt.maxWidth + 'px'; line.style.textAlign = 'center';
      line.style.lineHeight = String(opt.lineHeight || 1.12);
    }
    var spans = [];
    parseWords(words).map(W).forEach(function (w, i) {
      if (i) line.appendChild(document.createTextNode(' '));
      var s = el('span', { display: 'inline-block', willChange: 'transform,filter,opacity' }, line);
      s.textContent = w.t;
      if (/^[“«"]/.test(w.t)) s.style.marginLeft = (C.quoteGap == null ? 0.18 : C.quoteGap) + 'em'; // SF curly quotes sit wide
      s._w = w;
      spans.push(s);
    });
    return { line: line, spans: spans };
  }
  function topFor(by, fs) { return by + OFF - BASE * fs; }
  function motionBlurFilter() {
    var id = 'mb' + (filterCount++);
    var f = document.createElementNS(svgNS, 'filter');
    f.setAttribute('id', id); f.setAttribute('x', '-20%'); f.setAttribute('y', '-20%');
    f.setAttribute('width', '140%'); f.setAttribute('height', '140%');
    var g = document.createElementNS(svgNS, 'feGaussianBlur');
    g.setAttribute('stdDeviation', '0 0');
    f.appendChild(g); defs.appendChild(f);
    return { id: id, node: g };
  }
  function gradientSpans(spans, lineW, stops) {
    var g = 'linear-gradient(90deg,' + stops.join(',') + ')';
    spans.forEach(function (s) {
      s.style.backgroundImage = g;
      s.style.backgroundSize = lineW + 'px 100%';
      s.style.backgroundRepeat = 'no-repeat';
      s.style.backgroundPosition = (-s.offsetLeft) + 'px 0px';
      s.style.webkitBackgroundClip = 'text'; s.style.backgroundClip = 'text';
      s.style.color = 'transparent';
      s.style.paddingBottom = '0.12em'; s.style.marginBottom = '-0.12em';
    });
  }
  function show(e, a, b) { gsap.set(e, { autoAlpha: 0 }); tl.set(e, { autoAlpha: 1 }, a); if (b != null) tl.set(e, { autoAlpha: 0 }, b); }

  // ---------------- backgrounds ----------------
  function bgLayer(theme) {
    var d = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    if (theme === 'dark') {
      var st = C.dark.stops.map(function (s) { return s[1] + ' ' + (s[0] + OFF) + 'px'; });
      d.style.background = 'linear-gradient(180deg,' + C.dark.stops[0][1] + ' 0px,' + st.join(',') + ',' +
        C.dark.stops[C.dark.stops.length - 1][1] + ' 1920px)';
    } else d.style.background = C.light || '#FFFFFF';
    return d;
  }

  // ---------------- scene: build (E1) ----------------
  function sceneBuild(s) {
    var outer = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    var inner = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }, outer);
    var L = makeLine(s.words, s.size, { color: s.color }, inner);
    var lw = L.line.offsetWidth;
    var left = s.cx - lw / 2, top = topFor(s.baseline, s.size);
    L.line.style.left = left + 'px'; L.line.style.top = top + 'px';
    L.line.style.textShadow = s.shadow || 'none';
    var s0 = L.spans[0];
    var ox = left + s0.offsetLeft + s0.offsetWidth / 2, oy = top + BASE * s.size - 0.36 * s.size;
    inner.style.transformOrigin = ox + 'px ' + oy + 'px';
    outer.style.transformOrigin = (left + lw / 2) + 'px ' + oy + 'px';
    show(outer, s.start, s.end);
    tl.fromTo(inner, { scale: s.zoomFrom }, { scale: 1, duration: s.zoomDur, ease: s.zoomEase || 'power3.out' }, s.start);
    var pal = s.flicker || [];
    L.spans.forEach(function (sp, i) {
      var t = s.start + (s.firstAt == null ? F : s.firstAt) + i * s.interval;
      var f = pal[i % Math.max(pal.length, 1)] || ['#646EE0', '#3D1A55', '#45290E', '#08703F'];
      gsap.set(sp, { opacity: 0 });
      tl.set(sp, { opacity: 0.6, color: f[0], filter: 'blur(2px)' }, t);
      tl.set(sp, { opacity: 1, color: f[1], filter: 'blur(0px)' }, t + F);
      tl.set(sp, { color: f[2] }, t + 2 * F);
      tl.set(sp, { color: f[3] }, t + 3 * F);
      tl.set(sp, { color: s.color }, t + 4 * F);
    });
    if (s.exit) {
      tl.to(outer, { x: s.exit.dx, scale: s.exit.scale, duration: s.end - s.exit.at, ease: 'power2.in' }, s.exit.at);
      tl.to(outer, { filter: 'blur(' + s.exit.blur + 'px)', opacity: 0, duration: s.exit.fade, ease: 'power1.in' }, s.end - s.exit.fade);
    }
  }

  // ---------------- scene: follow (big line, camera follows newest word) ----------------
  function sceneFollow(s) {
    var wrap = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    var cam = el('div', { position: 'absolute', left: '0', top: '0' }, wrap);
    var mb = motionBlurFilter();
    wrap.style.filter = 'url(#' + mb.id + ')'; // on the fixed 1080x1920 wrapper (a huge cam box breaks the filter)
    var L = makeLine(s.words, s.size, { color: s.settle || '#000' }, cam);
    s.times = autoTimes(s, L.spans.length, 0.167);
    L.line.style.top = topFor(s.baseline, s.size) + 'px';
    if (s.shadow) L.line.style.textShadow = s.shadow;
    var lw = L.line.offsetWidth;
    if (s.gradient) gradientSpans(L.spans, lw, s.gradient);
    show(wrap, s.start, s.end);
    // camera keyframes
    var pos = L.spans.map(function (sp) { return { l: sp.offsetLeft, r: sp.offsetLeft + sp.offsetWidth }; });
    var n = L.spans.length, keys;
    if (s.camera) { // measured keys: [time, wordIndex, screen x of that word's left edge]
      keys = s.camera.map(function (k) { return { t: k[0], x: k[2] - pos[k[1]].l }; });
      keys.push({ t: s.cameraEnd[0], x: s.cameraEnd[1] - pos[n - 1].r });
    } else { // rule: newest word's left edge is pushed to leftX by the next word's arrival; last word's right edge settles at rightX
      var x = s.startX - pos[0].l, gap = n > 1 ? s.times[1] - s.times[0] : 0.17;
      keys = [{ t: s.times[0], x: x }];
      for (var i = 1; i < n; i++) {
        var tt = i + 1 < n ? s.times[i + 1] : s.times[i] + gap;
        x = Math.min(x, s.leftX - pos[i].l);
        keys.push({ t: tt, x: x });
      }
      keys.push({ t: s.times[n - 1] + (s.settleDur || 0.5), x: Math.min(x, s.rightX - pos[n - 1].r) });
    }
    gsap.set(cam, { x: keys[0].x });
    var segV = [], bl = [0];
    for (var k = 1; k < keys.length; k++) segV.push(Math.abs(keys[k].x - keys[k - 1].x) / Math.max(keys[k].t - keys[k - 1].t, F));
    for (k = 1; k < keys.length - 1; k++) bl.push(Math.min(s.maxBlur || 34, (segV[k - 1] + segV[k]) / 2 / (s.blurDiv || 110)));
    bl.push(0);
    for (k = 1; k < keys.length; k++) {
      var a = keys[k - 1], b = keys[k], d = Math.max(b.t - a.t, F);
      var isLast = (k === keys.length - 1);
      tl.fromTo(cam, { x: a.x }, { x: b.x, duration: d, ease: isLast ? (s.lastEase || 'power3.out') : (s.ease || 'none'), immediateRender: false }, a.t);
      tl.fromTo(mb.node, { attr: { stdDeviation: bl[k - 1].toFixed(1) + ' 0' } },
        { attr: { stdDeviation: bl[k].toFixed(1) + ' 0' }, duration: d, ease: isLast ? 'power2.out' : 'none', immediateRender: false }, a.t);
    }
    // word entries
    var exitT = s.exit ? s.exit.at : s.end;
    L.spans.forEach(function (sp, i) {
      var t = s.times[i];
      gsap.set(sp, { opacity: 0 });
      if (s.gradient) {
        tl.fromTo(sp, { opacity: 0, y: s.size * 0.12, filter: 'brightness(0.55) saturate(1.8) blur(12px)' },
          { opacity: 1, y: 0, filter: 'brightness(0.75) saturate(1.5) blur(0px)', duration: 0.22, ease: 'power2.out' }, t);
        tl.to(sp, { filter: 'brightness(1) saturate(1) blur(0px)', duration: Math.max(0.05, Math.min(s.brightDur || 0.45, exitT - t - 0.23)), ease: 'power1.out' }, t + 0.22);
      } else {
        tl.fromTo(sp, { opacity: 0, y: s.size * 0.14, filter: 'blur(14px)', color: s.enterFrom },
          { opacity: 1, y: 0, filter: 'blur(0px)', color: s.mid, duration: s.enterDur || 0.25, ease: 'power2.out' }, t);
        tl.to(sp, { color: (sp._w.accent && s.accentSettle) || s.settle, duration: Math.max(0.05, Math.min(s.settleColorDur || 0.45, exitT - t - (s.enterDur || 0.25) - 0.01)), ease: 'power1.inOut' }, t + (s.enterDur || 0.25));
      }
    });
    if (s.exit && s.exit.type === 'glitch') {
      var fr = s.exit.frames;
      fr.forEach(function (f, j) {
        var t = s.exit.at + j * F;
        var v = {};
        if (f.c) tl.set(L.spans, { color: f.c }, t);
        v.opacity = f.o == null ? 1 : f.o;
        v.filter = 'blur(' + (f.b || 0) + 'px)';
        v.scale = f.s || 1;
        tl.set(L.line, v, t);
      });
      L.line.style.transformOrigin = '50% 60%';
    }
    if (s.exit && s.exit.type === 'cut') {
      tl.to(wrap, { y: s.exit.dy, duration: s.end - s.exit.at, ease: 'power1.in' }, s.exit.at);
    }
  }

  // ---------------- scene: small (zoomed-out line + star) ----------------
  var starEl = null;
  function starSVG(size) {
    var d = el('div', { position: 'absolute', width: size + 'px', height: size + 'px' });
    d.innerHTML = '<svg viewBox="-60 -60 120 120" width="' + size + '" height="' + size + '" style="overflow:visible;display:block">' +
      '<path transform="rotate(45)" d="M0,-50 Q7,-7 50,0 Q7,7 0,50 Q-7,7 -50,0 Q-7,-7 0,-50Z" fill="' + (C.starFill || '#A07CDC') +
      '" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round" style="filter:drop-shadow(4px 7px 5px rgba(60,30,90,.38))"/></svg>';
    return d;
  }
  function sceneSmall(s) {
    var outer = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    var wrap = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }, outer);
    var lhS = s.lineHeight || 1.12;
    var L = makeLine(s.words, s.size, { color: s.color, maxWidth: s.maxWidth, lineHeight: lhS }, wrap);
    if (s.shadow) L.line.style.textShadow = s.shadow;
    var lw = L.line.offsetWidth;
    var nL = s.maxWidth ? Math.max(1, Math.round(L.line.offsetHeight / (s.size * lhS))) : 1;
    var subs = s.sub ? [].concat(s.sub) : [];
    var subCx = s.subCx != null ? s.subCx : (s.cx != null ? s.cx : null);
    var subInfo = subs.map(function (sb) { return subLine(sb, subCx != null ? subCx : 540, outer); });
    var b0 = s.baseline;
    if (s.centerY != null) { // centre the whole block (sentence lines + sub lines) on band y centerY
      var lastB = (nL - 1) * s.size * lhS, h = 0;
      subs.forEach(function (sb, i) { lastB += sb.gap; h = lastB; lastB += (subInfo[i].n - 1) * sb.size * subInfo[i].lh; });
      lastB = Math.max(lastB, (nL - 1) * s.size * lhS);
      b0 = s.centerY - (lastB - 0.73 * s.size) / 2;
    }
    var top = s.maxWidth ? b0 + OFF - (BASE + (lhS - 1) / 2) * s.size : topFor(b0, s.size);
    L.line.style.top = top + 'px';
    var left = s.cx != null ? s.cx - lw / 2 : s.left;
    L.line.style.left = left + 'px';
    var bb = b0 + (nL - 1) * s.size * lhS;
    subs.forEach(function (sb, i) { if (sb.gap != null) { bb += sb.gap; subInfo[i].place(bb); bb += (subInfo[i].n - 1) * sb.size * subInfo[i].lh; } });
    var midY = top + (nL * s.size * lhS) / 2;
    var ox = s.originX != null ? s.originX : left + lw * (s.maxWidth ? 0.5 : 0.8);
    wrap.style.transformOrigin = ox + 'px ' + (s.maxWidth ? midY : top + BASE * s.size * 0.6) + 'px';
    outer.style.transformOrigin = (left + lw / 2) + 'px ' + midY + 'px';
    show(outer, s.start, s.end);
    var accent = L.spans.filter(function (sp) { return sp._w.accent; });
    var plain = L.spans.filter(function (sp) { return !sp._w.accent; });
    gsap.set(accent, { color: s.accent });
    (s.flicker || []).forEach(function (f, j) {
      var t = s.start + j * F;
      if (f.c) tl.set(L.spans, { color: f.c }, t);
      tl.set(L.line, { opacity: f.o == null ? 1 : f.o, filter: 'blur(' + (f.b || 0) + 'px)' }, t);
    });
    var tset = s.start + (s.flicker || []).length * F;
    tl.set(plain, { color: s.color }, tset);
    tl.set(accent, { color: s.accent }, tset);
    tl.set(L.line, { opacity: 1, filter: 'blur(0px)' }, tset);
    tl.fromTo(wrap, { scale: s.zoomFrom }, { scale: 1, duration: s.zoomDur, ease: s.zoomEase || 'power2.out' }, s.start);
    if (s.star) {
      var st = starSVG(s.star.size);
      wrap.appendChild(st);
      var lsp = L.spans[L.spans.length - 1];
      var sx = s.maxWidth ? left + lsp.offsetLeft + lsp.offsetWidth + s.star.gap : left + lw + s.star.gap;
      var sy = (s.maxWidth ? top + lsp.offsetTop + (BASE + (lhS - 1) / 2) * s.size : top + BASE * s.size) + s.star.dy;
      st.style.left = (sx - s.star.size / 2) + 'px';
      st.style.top = (sy - s.star.size / 2) + 'px';
      starEl = st;
      tl.fromTo(st, { scale: 0, rotation: -70 }, { scale: 1, rotation: 18, duration: 0.55, ease: 'back.out(2.2)' }, s.start - F);
      var r = [-12, 14, -8, 10, -6], tt = s.start + 0.55;
      for (var i = 0; tt < (s.wobbleUntil || s.end) - 0.05 && i < 12; i++) {
        var dd = Math.min(0.45, (s.wobbleUntil || s.end) - tt);
        tl.to(st, { rotation: r[i % r.length], duration: dd, ease: 'sine.inOut' }, tt);
        tt += dd;
      }
    }
    if (s.exit) {
      tl.to(outer, { x: s.exit.dx, scale: s.exit.scale || 1, duration: s.end - s.exit.at, ease: 'power2.in' }, s.exit.at);
      tl.to(outer, { filter: 'blur(' + (s.exit.blur || 6) + 'px)', opacity: 0, duration: s.exit.fade || 0.12, ease: 'power1.in' }, s.end - (s.exit.fade || 0.12));
    }
  }

  // ---------------- scene: starwipe ----------------
  function sceneStarwipe(s) {
    if (starEl) { // exponential growth s(p) = scaleTo^p (measured: x1.105 per frame), in 8 linear pieces
      var N = 8, dur = s.flash - s.start;
      for (var i = 0; i < N; i++) {
        tl.fromTo(starEl, { scale: Math.pow(s.scaleTo, i / N), rotation: (s.rotFrom || 0) + s.rotate * i / N },
          { scale: Math.pow(s.scaleTo, (i + 1) / N), rotation: (s.rotFrom || 0) + s.rotate * (i + 1) / N, duration: dur / N, ease: 'none', immediateRender: false }, s.start + i * dur / N);
      }
      tl.to(starEl, { filter: 'blur(' + s.blur + 'px)', duration: 3 * F, ease: 'power1.in' }, s.flash - 3 * F);
    }
    var dark = bgLayer('dark');
    show(dark, s.flash);
    var fl = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px', background: s.flashColor });
    gsap.set(fl, { autoAlpha: 0 });
    tl.set(fl, { autoAlpha: 1 }, s.flash);
    tl.to(fl, { autoAlpha: 0, duration: s.flashFade, ease: 'none' }, s.flash + F);
  }

  // ---------------- scene: line (small phrase, words fade in, drift, cut) ----------------
  function sceneLine(s) {
    var wrap = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    var L = makeLine(s.words, s.size, { color: s.color || '#fff' }, wrap);
    s.times = autoTimes(s, L.spans.length, 0.23);
    var lw = L.line.offsetWidth;
    L.line.style.left = (s.cx - lw / 2) + 'px';
    L.line.style.top = topFor(s.baseline, s.size) + 'px';
    if (s.gradient) gradientSpans(L.spans, lw, s.gradient);
    show(wrap, s.start, s.end);
    L.spans.forEach(function (sp, i) {
      var t = s.times[i];
      gsap.set(sp, { opacity: 0 });
      tl.fromTo(sp, { opacity: 0, y: s.size * 0.1, filter: 'brightness(0.6) saturate(1.5) blur(10px)' },
        { opacity: 1, y: 0, filter: 'brightness(0.85) saturate(1.2) blur(0px)', duration: 0.2, ease: 'power2.out' }, t);
      tl.to(sp, { filter: 'brightness(1) saturate(1) blur(0px)', duration: 0.3, ease: 'power1.out' }, t + 0.2);
    });
    if (s.drift) tl.to(wrap, { x: s.drift.dx, duration: s.drift.until - s.drift.at, ease: 'power2.in' }, s.drift.at);
  }

  function subLine(sub, cx, parent) {
    var lh = sub.lineHeight || 1.15;
    var S = makeLine(sub.words, sub.size, { weight: sub.weight || 200, italic: sub.italic !== false, tracking: sub.tracking == null ? -0.01 : sub.tracking,
      maxWidth: sub.maxWidth, lineHeight: lh }, parent);
    var sw = S.line.offsetWidth;
    S.line.style.left = (cx - sw / 2) + 'px';
    var info = { line: S.line, size: sub.size, lh: lh, n: sub.maxWidth ? Math.max(1, Math.round(S.line.offsetHeight / (sub.size * lh))) : 1,
      place: function (b) { S.line.style.top = (sub.maxWidth ? b + OFF - (BASE + (lh - 1) / 2) * sub.size : topFor(b, sub.size)) + 'px'; } };
    if (sub.baseline != null) info.place(sub.baseline);
    var lineW = sub.maxWidth ? sw : sw;
    gradientSpans(S.spans, lineW, sub.gradient);
    S.spans.forEach(function (sp, i) {
      var t = sub.start + i * sub.step;
      gsap.set(sp, { opacity: 0 });
      tl.fromTo(sp, { opacity: 0, filter: 'blur(6px)', y: 6 }, { opacity: 1, filter: 'blur(0px)', y: 0, duration: 0.35, ease: 'power2.out' }, t);
    });
    return info;
  }

  // ---------------- scene: ctasmall (final line + sub-line + sweep) ----------------
  function sceneCtaSmall(s) {
    var wrap = el('div', { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' });
    var L = makeLine(s.words, s.size, {}, wrap);
    var lw = L.line.offsetWidth;
    L.line.style.left = (s.cx - lw / 2) + 'px';
    L.line.style.top = topFor(s.baseline, s.size) + 'px';
    gradientSpans(L.spans, lw, s.gradient);
    show(wrap, s.start, s.end);
    tl.fromTo(wrap, { y: s.rise }, { y: 0, duration: s.riseDur, ease: 'power3.out' }, s.start);
    if (s.sweep) {
      var g = 'linear-gradient(90deg,rgba(0,0,0,0) 0%,' + s.sweep.color + ' 50%,rgba(0,0,0,0) 100%), linear-gradient(90deg,' + s.gradient.join(',') + ')';
      var bw = s.sweep.width;
      L.spans.forEach(function (sp) {
        var l = sp.offsetLeft;
        sp.style.backgroundImage = g;
        sp.style.backgroundSize = bw + 'px 100%, ' + lw + 'px 100%';
        sp.style.backgroundRepeat = 'no-repeat, no-repeat';
        var p0 = (-bw - l) + 'px 0px, ' + (-l) + 'px 0px', p1 = (lw - l + 40) + 'px 0px, ' + (-l) + 'px 0px';
        sp.style.backgroundPosition = p0;
        tl.fromTo(sp, { backgroundPosition: p0 }, { backgroundPosition: p1, duration: s.sweep.dur, ease: 'power1.inOut' }, s.sweep.at);
      });
    }
    if (s.sub) [].concat(s.sub).forEach(function (sb) { subLine(sb, s.cx, wrap); });
  }

  function build() {
    // baseline probe
    var p = el('div', { position: 'absolute', left: '-2000px', top: '0', lineHeight: '1', fontSize: '100px', fontFamily: FAM, fontWeight: '500', whiteSpace: 'pre' });
    p.textContent = 'Hg';
    var m = el('span', { display: 'inline-block', width: '1px', height: '0px' }, p);
    BASE = m.offsetTop / 100;
    stage.removeChild(p);
    var svg = document.createElementNS(svgNS, 'svg');
    svg.setAttribute('width', '0'); svg.setAttribute('height', '0');
    svg.style.position = 'absolute';
    defs = document.createElementNS(svgNS, 'defs'); svg.appendChild(defs); stage.appendChild(svg);
    bgLayer(C.startTheme || 'light');
    C.scenes.forEach(function (s) {
      if (s.type === 'build') sceneBuild(s);
      else if (s.type === 'follow') sceneFollow(s);
      else if (s.type === 'small') sceneSmall(s);
      else if (s.type === 'starwipe') sceneStarwipe(s);
      else if (s.type === 'line') sceneLine(s);
      else if (s.type === 'ctasmall') sceneCtaSmall(s);
      else if (s.type === 'bg') { var b = bgLayer(s.theme); show(b, s.start); }
    });
    tl.set({}, {}, C.duration);
    window.__timelines = window.__timelines || {};
    window.__timelines.main = tl;
  }

  var loads = (C.fontLoads || ['500 100px Inter', '200 italic 40px Inter']).map(function (f) {
    return document.fonts.load(f, 'AaӘәҒғҚқҢңӨөҰұҮүҺһІі');
  });
  Promise.all(loads).then(function () { return document.fonts.ready; }).then(build);
})();
