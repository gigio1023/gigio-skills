() => {
  // Ink-tight text boxes per slide: overlap, slide bounds, declared containers, minimum size, loaded fonts.
  const out = [];
  for (const sec of document.querySelectorAll('section')) {
    const o = sec.getBoundingClientRect(), T = [];
    for (const t of sec.querySelectorAll('text')) {
      const r = t.getBoundingClientRect(), z = +t.getAttribute('font-size'), y = +t.getAttribute('y');
      const b = t.dataset.b ? t.dataset.b.split(',').map(Number) : null;
      T.push({s: t.textContent, x0: r.left - o.left + .6, x1: r.right - o.left - .6, y0: y - .80 * z, y1: y + .13 * z, z, b});
    }
    const hits = [], out_ = [], box = [], small = [];
    T.forEach((a, i) => {
      if (a.z < 15.34) small.push([a.s, a.z]);
      if (a.x0 < 10 || a.x1 > 1270 || a.y0 < 4 || a.y1 > 714) out_.push([a.s, a.x0, a.x1, a.y0, a.y1]);
      if (a.b && (a.x0 < a.b[0] - 1 || a.x1 > a.b[0] + a.b[2] + 1 || a.y0 < a.b[1] - 1 || a.y1 > a.b[1] + a.b[3] + 1)) box.push([a.s, a.x0, a.x1, a.y0, a.y1, a.b]);
      for (let j = i + 1; j < T.length; j++) {
        const c = T[j], w = Math.min(a.x1, c.x1) - Math.max(a.x0, c.x0), h = Math.min(a.y1, c.y1) - Math.max(a.y0, c.y0);
        if (w > 1 && h > 1.5) hits.push([a.s, c.s, +w.toFixed(1), +h.toFixed(1)]);
      }
    });
    // Strokes crossing a label: sample connector paths and lines drawn before the text without a masking rect in between.
    const els = [...sec.querySelectorAll('svg > *')], strokes = [];
    const texts = [...sec.querySelectorAll('text')];
    els.forEach((e, k) => {
      if (!['line', 'path'].includes(e.localName) || !e.getAttribute('stroke') || e.dataset.grid) return;
      if (+(e.getAttribute('stroke-width') || 1) < 1.4 && e.localName === 'path') return;
      const L = e.getTotalLength(); if (L < 18) return;
      const g = e.getBBox(), near = T.map((t, ti) => ti).filter(ti => g.x < T[ti].x1 && g.x + g.width > T[ti].x0 && g.y < T[ti].y1 && g.y + g.height > T[ti].y0);
      if (!near.length) return;
      const seen = new Set();
      for (let d = 0; d <= L; d += 2) {
        const p = e.getPointAtLength(d);
        near.forEach(ti => {
          const t = T[ti];
          if (seen.has(ti) || !(p.x > t.x0 + 1 && p.x < t.x1 - 1 && p.y > t.y0 + 1.5 && p.y < t.y1 - 1.5)) return;
          const ki = els.indexOf(texts[ti]);
          const masked = els.slice(Math.min(k, ki), Math.max(k, ki)).some(m => m.localName === 'rect' && m.getAttribute('fill') !== 'none' && (() => { const b = m.getBBox(); return p.x >= b.x && p.x <= b.x + b.width && p.y >= b.y && p.y <= b.y + b.height; })());
          if (!masked) { seen.add(ti); strokes.push([t.s, Math.round(p.x), Math.round(p.y), e.localName]); }
        });
      }
    });
    // Shapes that run off the page. Text has its own check above.
    const offpage = els.filter(e => e.localName !== 'text').map(e => [e.localName, e.getBBox()])
      .filter(([, b]) => b.x < -1 || b.y < -1 || b.x + b.width > o.width + 1 || b.y + b.height > o.height + 1)
      .map(([name, b]) => [name, Math.round(b.x), Math.round(b.y), Math.round(b.x + b.width), Math.round(b.y + b.height)]);
    const covered = [], svg = sec.querySelector('svg');
    const solid = els.map((m, i) => ['rect', 'path', 'circle'].includes(m.localName) && m.getAttribute('fill') !== 'none' ? [i, m, m.getBBox()] : null).filter(Boolean);
    texts.forEach((t, ti) => {
      const ki = els.indexOf(t), b = T[ti];
      for (const [i0, m, q] of solid) {
        if (i0 <= ki || q.x > b.x1 || q.x + q.width < b.x0 || q.y > b.y1 || q.y + q.height < b.y0) continue;
        let hit = 0;
        for (let i = 1; i < 20; i++) for (const fy of [.25, .5, .75]) {
          const p = svg.createSVGPoint(); p.x = b.x0 + (b.x1 - b.x0) * i / 20; p.y = b.y0 + (b.y1 - b.y0) * fy;
          if (m.isPointInFill(p)) hit++;
        }
        if (hit) { covered.push([b.s, m.localName, Math.round(q.x), Math.round(q.y), hit]); break; }
      }
    });
    out.push({n: +sec.dataset.n, covered, offpage, texts: T.length, minpx: Math.min(...T.map(t => t.z)), overlaps: hits, outside: out_, box, small, strokes, text: T.map(t => t.s), xy: T.map(t => [Math.round((t.x0 + t.x1) / 2), Math.round((t.y0 + t.y1) / 2)])});
  }
  return {slides: out, fonts: [...document.fonts].map(f => [f.family, f.weight, f.status])};
}
