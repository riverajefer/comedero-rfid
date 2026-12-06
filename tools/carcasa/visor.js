// Visor 3D del despiece de la carcasa. Necesita three.js (r149, build UMD) cargado antes.
// montarVisor(contenedor, piezas, grupos)
function montarVisor(root, P, GRUPOS) {
  const $ = s => root.querySelector(s);
  const cv = $('.v3d-canvas'), info = $('.v3d-info'), rng = $('.v3d-exp');
  if (!window.THREE) { info.textContent = 'No se pudo cargar three.js: revisa la conexión a internet.'; return; }
  const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(35, 1, 5, 6000);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8070, 0.95));
  const dl = new THREE.DirectionalLight(0xffffff, 0.75); dl.position.set(300, 600, 450); scene.add(dl);
  const grid = new THREE.GridHelper(700, 14, 0x9a948a, 0xc9c3b8); grid.position.y = -0.5; grid.material.transparent = true; grid.material.opacity = 0.45; scene.add(grid);
  const CX = 140, CY = 180;  // centro de la base en planta
  const M = (y0) => new THREE.Matrix4().set(1, 0, 0, -CX, 0, 0, 1, y0, 0, -1, 0, CY, 0, 0, 0, 1);
  const V = (x, y, z) => new THREE.Vector3(x - CX, z, CY - y);
  const meshes = [];
  function geo(p) {
    const g = p.geo; let G, pos = new THREE.Vector3();
    if (p.tipo === 'caja') { G = new THREE.BoxGeometry(g.dx, g.dz, g.dy); pos = V(g.x + g.dx / 2, g.y + g.dy / 2, g.z + g.dz / 2); }
    else if (p.tipo === 'tapa_agujero') {
      const sh = new THREE.Shape(); sh.moveTo(g.x, g.y); sh.lineTo(g.x + g.dx, g.y); sh.lineTo(g.x + g.dx, g.y + g.dy); sh.lineTo(g.x, g.y + g.dy); sh.lineTo(g.x, g.y);
      const h = new THREE.Path(); h.absarc(g.cx, g.cy, g.r, 0, Math.PI * 2, true); sh.holes.push(h);
      if (g.pas) { const [px, py, pw, ph] = g.pas; const h2 = new THREE.Path(); h2.moveTo(px, py); h2.lineTo(px, py + ph); h2.lineTo(px + pw, py + ph); h2.lineTo(px + pw, py); h2.lineTo(px, py); sh.holes.push(h2); }
      G = new THREE.ExtrudeGeometry(sh, { depth: g.dz, bevelEnabled: false, curveSegments: 48 }); G.applyMatrix4(M(g.z));
    }
    else if (p.tipo === 'pared_ranura') {
      const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(g.dx, 0); sh.lineTo(g.dx, g.dz); sh.lineTo(0, g.dz); sh.lineTo(0, 0);
      const hx = g.hx - g.x, h = new THREE.Path(); h.moveTo(hx, g.hz); h.lineTo(hx, g.hz + g.hh); h.lineTo(hx + g.hw, g.hz + g.hh); h.lineTo(hx + g.hw, g.hz); h.lineTo(hx, g.hz); sh.holes.push(h);
      G = new THREE.ExtrudeGeometry(sh, { depth: g.dy, bevelEnabled: false });
      G.applyMatrix4(new THREE.Matrix4().set(1, 0, 0, g.x - CX, 0, 1, 0, g.z, 0, 0, -1, CY - g.y, 0, 0, 0, 1));
    }
    else if (p.tipo === 'cil') { G = new THREE.CylinderGeometry(g.r, g.r, g.h, 64); pos = V(g.cx, g.cy, g.z + g.h / 2); }
    else if (p.tipo === 'plato') { G = new THREE.CylinderGeometry(g.r, g.r * 0.72, g.h, 64, 1, false); pos = V(g.cx, g.cy, g.z + g.h / 2); }
    else if (p.tipo === 'cilx') { G = new THREE.CylinderGeometry(g.r, g.r, g.x1 - g.x0, 48); G.rotateZ(Math.PI / 2); pos = V((g.x0 + g.x1) / 2, g.cy, g.cz); }
    else if (p.tipo === 'tolva') {
      const c = [[g.w0, g.d0, g.z0], [g.w1, g.d1, g.z1]].map(([w, d, z]) => [V(g.cx - w / 2, g.cy - d / 2, z), V(g.cx + w / 2, g.cy - d / 2, z), V(g.cx + w / 2, g.cy + d / 2, z), V(g.cx - w / 2, g.cy + d / 2, z)]);
      const v = [], idx = [];
      for (let i = 0; i < 4; i++) { const j = (i + 1) % 4, b = v.length / 3; [c[0][i], c[0][j], c[1][j], c[1][i]].forEach(q => v.push(q.x, q.y, q.z)); idx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
      G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); G.setIndex(idx); G.computeVertexNormals();
    }
    else if (p.tipo === 'rampa') {
      const a = V(g.x0, g.y0, g.z0), b = V(g.x1, g.y1, g.z1), L = a.distanceTo(b);
      G = new THREE.BoxGeometry(g.w, g.h, L); const m = new THREE.Matrix4().lookAt(b, a, new THREE.Vector3(0, 1, 0)); G.applyMatrix4(m); pos = a.clone().add(b).multiplyScalar(0.5);
    }
    return [G, pos];
  }
  for (const p of P) {
    const [G, pos] = geo(p);
    const mat = new THREE.MeshLambertMaterial({ color: p.color, side: THREE.DoubleSide, transparent: true, opacity: 1 });
    const m = new THREE.Mesh(G, mat); m.position.copy(pos); m.userData = { p, base: pos.clone() };
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(G, 25), new THREE.LineBasicMaterial({ color: 0x3b342b, transparent: true, opacity: 0.55 }));
    m.add(e); scene.add(m); meshes.push(m);
  }
  // Grupos visibles
  const vis = {}; GRUPOS.forEach(g => vis[g] = g !== 'Tapa (fase 8)');
  const chips = $('.v3d-grupos');
  chips.innerHTML = GRUPOS.map(g => `<button type="button" class="v3d-chip" aria-pressed="${vis[g]}" data-g="${g}">${g}</button>`).join('');
  chips.addEventListener('click', e => { const b = e.target.closest('[data-g]'); if (!b) return; vis[b.dataset.g] = !vis[b.dataset.g]; b.setAttribute('aria-pressed', vis[b.dataset.g]); aplicar(); });
  let f = Number(rng.value) / 100, sel = null;
  function aplicar() {
    for (const m of meshes) {
      const { p, base } = m.userData; m.visible = vis[p.grupo];
      m.position.set(base.x + p.exp[0] * f, base.y + p.exp[2] * f, base.z - p.exp[1] * f);
      m.material.emissive && m.material.emissive.setHex(m === sel ? 0x553300 : 0x000000);
      m.material.opacity = sel && m !== sel ? 0.35 : 1;
    }
    pintar();
  }
  rng.addEventListener('input', () => { f = Number(rng.value) / 100; aplicar(); });
  // Animación armado / despiece
  let anim = null;
  root.querySelectorAll('[data-exp]').forEach(b => b.addEventListener('click', () => {
    const to = Number(b.dataset.exp), from = f, t0 = performance.now();
    cancelAnimationFrame(anim);
    const red = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    const step = t => { const k = red ? 1 : Math.min(1, (t - t0) / 900); f = from + (to - from) * (1 - Math.pow(1 - k, 3)); rng.value = Math.round(f * 100); aplicar(); if (k < 1) anim = requestAnimationFrame(step); };
    anim = requestAnimationFrame(step);
  }));
  // Cámara orbital
  let th = 0.75, ph = 1.05, rad = 1350; const tgt = new THREE.Vector3(0, 230, 0);
  function camara() { cam.position.set(tgt.x + rad * Math.sin(ph) * Math.sin(th), tgt.y + rad * Math.cos(ph), tgt.z + rad * Math.sin(ph) * Math.cos(th)); cam.lookAt(tgt); pintar(); }
  root.querySelectorAll('[data-vista]').forEach(b => b.addEventListener('click', () => {
    const v = b.dataset.vista; if (v === 'frente') { th = 0; ph = 1.35; } else if (v === 'lado') { th = Math.PI / 2; ph = 1.35; } else if (v === 'arriba') { th = 0; ph = 0.05; } else { th = 0.75; ph = 1.05; } camara();
  }));
  const pts = new Map(); let moved = false, pinch = 0;
  cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); moved = false; });
  cv.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; const [x0, y0] = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const [a, b] = [...pts.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) rad = Math.min(2600, Math.max(250, rad * pinch / d)); pinch = d; camara(); return; }
    const dx = e.clientX - x0, dy = e.clientY - y0; if (Math.abs(dx) + Math.abs(dy) > 2) moved = true;
    th -= dx * 0.008; ph = Math.min(Math.PI - 0.05, Math.max(0.05, ph - dy * 0.008)); camara();
  });
  const fin = e => { pts.delete(e.pointerId); if (pts.size < 2) pinch = 0; };
  cv.addEventListener('pointerup', e => { if (!moved && pts.size === 1) pick(e); fin(e); });
  cv.addEventListener('pointercancel', fin);
  cv.addEventListener('wheel', e => { e.preventDefault(); rad = Math.min(2600, Math.max(250, rad * (e.deltaY > 0 ? 1.1 : 0.9))); camara(); }, { passive: false });
  const ray = new THREE.Raycaster();
  function pick(e) {
    const r = cv.getBoundingClientRect(); const v = new THREE.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(v, cam); const hit = ray.intersectObjects(meshes.filter(m => m.visible), false)[0];
    sel = hit && hit.object !== sel ? hit.object : null;
    if (sel) { const p = sel.userData.p; info.innerHTML = ''; const b = document.createElement('b'); b.textContent = p.id + ' · ' + p.nombre; info.append(b, document.createTextNode(' — ' + p.medidas + (p.paso ? ' · paso ' + p.paso + ' del montaje' : ''))); }
    else info.textContent = 'Toca una pieza para ver su nombre y sus medidas.';
    aplicar();
  }
  function tam() { const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); pintar(); }
  let pend = false; function pintar() { if (pend) return; pend = true; requestAnimationFrame(() => { pend = false; renderer.render(scene, cam); }); }
  const ro = new ResizeObserver(tam); ro.observe(cv);
  camara(); aplicar(); tam();
}
