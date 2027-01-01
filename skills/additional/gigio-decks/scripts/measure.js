() => {
  // Measures every page as Chromium lays it out: label collisions, bounds, contrast, text boxes, hues and loaded fonts.
  const LARGE = 24, LARGE_RATIO = 3.0, TEXT_RATIO = 4.5;   // WCAG 2.1 AA, with 24 px as the start of large text
  const SMALLEST = 12.45;                                  // slidekit.MIN, less rounding
  const BOX = [60, 24];                                    // a rectangle at least this large that holds text is a text box

  const srgb = h => { const m = /^#([0-9a-f]{6})$/i.exec(h || ''); return m && [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16) / 255); };
  const lin = c => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4;
  const luminance = h => { const [r, g, b] = srgb(h).map(lin); return .2126 * r + .7152 * g + .0722 * b; };
  const ratio = (a, b) => { const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x); return (hi + .05) / (lo + .05); };
  const chroma = h => {                                    // [chroma, hue angle] in OKLCH
    const [r, g, b] = srgb(h).map(lin);
    const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
    const A = 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, B = .0259040371 * l + .7827717662 * m - .808675766 * s;
    return [Math.hypot(A, B), (Math.atan2(B, A) * 180 / Math.PI + 360) % 360];
  };

  const out = [];
  for (const sec of document.querySelectorAll('section')) {
    const o = sec.getBoundingClientRect(), svg = sec.querySelector('svg'), T = [];
    const els = [...sec.querySelectorAll('svg > *')], texts = els.filter(e => e.localName === 'text');
    for (const t of texts) {
      const r = t.getBoundingClientRect(), z = +t.getAttribute('font-size'), y = +t.getAttribute('y');
      const b = t.dataset.b ? t.dataset.b.split(',').map(Number) : null;
      T.push({s: t.textContent, x0: r.left - o.left + .6, x1: r.right - o.left - .6, y0: y - .80 * z, y1: y + .13 * z, z, b, k: els.indexOf(t), fill: t.getAttribute('fill')});
    }
    const point = (x, y) => { const p = svg.createSVGPoint(); p.x = x; p.y = y; return p; };
    const solid = els.map((m, i) => ['rect', 'path', 'circle'].includes(m.localName) && m.getAttribute('fill') !== 'none' ? {i, m, q: m.getBBox()} : null).filter(Boolean);
    const holds = (e, x, y) => x >= e.q.x && x <= e.q.x + e.q.width && y >= e.q.y && y <= e.q.y + e.q.height && e.m.isPointInFill(point(x, y));

    // Text against text, against the page, its declared container and the minimum size.
    const overlaps = [], outside = [], box = [], small = [];
    T.forEach((a, i) => {
      if (a.z < SMALLEST) small.push([a.s, a.z]);
      if (a.x0 < 10 || a.x1 > 1270 || a.y0 < 4 || a.y1 > 714) outside.push([a.s, a.x0, a.x1, a.y0, a.y1]);
      if (a.b && (a.x0 < a.b[0] - 1 || a.x1 > a.b[0] + a.b[2] + 1 || a.y0 < a.b[1] - 1 || a.y1 > a.b[1] + a.b[3] + 1)) box.push([a.s, a.x0, a.x1, a.y0, a.y1, a.b]);
      for (let j = i + 1; j < T.length; j++) {
        const c = T[j], w = Math.min(a.x1, c.x1) - Math.max(a.x0, c.x0), h = Math.min(a.y1, c.y1) - Math.max(a.y0, c.y0);
        if (w > 1 && h > -1.5) overlaps.push([a.s, c.s, +w.toFixed(1), +h.toFixed(1)]);   // lines that nearly touch read as one
      }
    });

    // Strokes crossing or touching a label: sample connectors, lines and outlines, unless a filled rectangle between the two masks them.
    const strokes = [];
    els.forEach((e, k) => {
      if (!['line', 'path', 'rect'].includes(e.localName) || !e.getAttribute('stroke') || e.dataset.grid) return;
      const length = e.getTotalLength(); if (length < 18) return;
      const g = e.getBBox(), near = T.filter(t => g.x < t.x1 && g.x + g.width > t.x0 && g.y < t.y1 && g.y + g.height > t.y0);
      if (!near.length) return;
      const seen = new Set();
      for (let d = 0; d <= length; d += 2) {
        const p = e.getPointAtLength(d);
        for (const t of near) {
          if (seen.has(t) || !(p.x > t.x0 - 1 && p.x < t.x1 + 1 && p.y > t.y0 && p.y < t.y1)) continue;
          const masked = solid.some(f => f.m.localName === 'rect' && f.i >= Math.min(k, t.k) && f.i < Math.max(k, t.k) && holds(f, p.x, p.y));
          if (!masked) { seen.add(t); strokes.push([t.s, Math.round(p.x), Math.round(p.y), e.localName]); }
        }
      }
    });

    // The plate under a label may interrupt a grid line, but not a data line, a data point or the outline of a node or zone.
    const hidden = [];
    els.forEach((e, k) => {
      if (e.dataset.r !== 'plate') return;
      const q = e.getBBox(), within = (x, y) => x > q.x && x < q.x + q.width && y > q.y && y < q.y + q.height;
      for (const u of els.slice(1, k)) {
        const r = u.getBBox();
        if (r.x > q.x + q.width || r.x + r.width < q.x || r.y > q.y + q.height || r.y + r.height < q.y) continue;
        let cut = false;
        if (u.localName === 'circle') cut = within(r.x + r.width / 2, r.y + r.height / 2);
        else if (u.dataset.r === 'data' || (['node', 'zone'].includes(u.dataset.r) && u.getAttribute('stroke'))) {
          for (let d = 0, end = u.getTotalLength(); d <= end && !cut; d += 2) { const p = u.getPointAtLength(d); cut = within(p.x, p.y); }
        }
        if (cut) { hidden.push([els[k + 1].textContent, u.dataset.r || u.localName, Math.round(q.x), Math.round(q.y)]); break; }
      }
    });

    // Shapes that run off the page, and shapes drawn over a label.
    const offpage = els.filter(e => e.localName !== 'text').map(e => [e.localName, e.getBBox()])
      .filter(([, b]) => b.x < -1 || b.y < -1 || b.x + b.width > o.width + 1 || b.y + b.height > o.height + 1)
      .map(([name, b]) => [name, Math.round(b.x), Math.round(b.y), Math.round(b.x + b.width), Math.round(b.y + b.height)]);
    const covered = [];
    for (const t of T) {
      for (const f of solid) {
        if (f.i <= t.k || f.q.x > t.x1 || f.q.x + f.q.width < t.x0 || f.q.y > t.y1 || f.q.y + f.q.height < t.y0) continue;
        let hit = 0;
        for (let i = 1; i < 20; i++) for (const fy of [.25, .5, .75]) if (f.m.isPointInFill(point(t.x0 + (t.x1 - t.x0) * i / 20, t.y0 + (t.y1 - t.y0) * fy))) hit++;
        if (hit) { covered.push([t.s, f.m.localName, Math.round(f.q.x), Math.round(f.q.y), hit]); break; }
      }
    }

    // Contrast of each label with what is really drawn under it, at the worst of nine points along the line.
    const contrast = [];
    for (const t of T) {
      const under = solid.filter(f => f.i < t.k && f.q.x < t.x1 && f.q.x + f.q.width > t.x0 && f.q.y < t.y1 && f.q.y + f.q.height > t.y0).reverse();
      let worst = 99, ground = '';
      for (let i = 0; i < 9; i++) {
        const x = t.x0 + (t.x1 - t.x0) * (i + .5) / 9, y = (t.y0 + t.y1) / 2;
        const f = under.find(u => holds(u, x, y));
        if (!f) continue;
        const fill = f.m.getAttribute('fill'), now = srgb(fill) && srgb(t.fill) ? ratio(t.fill, fill) : 99;
        if (now < worst) { worst = now; ground = fill; }
      }
      if (worst < (t.z >= LARGE ? LARGE_RATIO : TEXT_RATIO)) contrast.push([t.s, +worst.toFixed(2), t.fill, ground]);
    }

    // Rectangles that hold text, and the number of hue families on the page. Bars, zones and plates are marked data-r and do not count.
    const boxes = solidOrOutlined(els).filter(r => r.width >= BOX[0] && r.height >= BOX[1] && T.some(t => { const x = (t.x0 + t.x1) / 2, y = (t.y0 + t.y1) / 2; return x > r.x && x < r.x + r.width && y > r.y && y < r.y + r.height; })).length;
    const hues = [];
    for (const e of els) for (const key of ['fill', 'stroke']) {
      const c = e.getAttribute(key);
      if (!srgb(c)) continue;
      const [strength, angle] = chroma(c);
      if (strength < .06) continue;
      if (!hues.some(h => Math.min(Math.abs(h.angle - angle), 360 - Math.abs(h.angle - angle)) < 32)) hues.push({angle, c});
    }

    out.push({n: +sec.dataset.n, covered, offpage, minpx: Math.min(...T.map(t => t.z)), overlaps, outside, box, small, strokes, hidden, contrast, boxes, hues: hues.map(h => h.c), text: T.map(t => t.s)});
  }

  function solidOrOutlined(els) {
    return els.slice(1).filter(e => e.localName === 'rect' && !['mark', 'zone', 'plate'].includes(e.dataset.r)).map(e => e.getBBox());
  }

  return {slides: out, fonts: [...document.fonts].map(f => [f.family, f.weight, f.status])};
}
