/* BUILD DASH — voxel hero (SOM-DOC-10822).
   Hand-rolled WebGL2 instanced columns, zero dependencies — the True Map
   grammar (SOM-DOC-10802): one instanced unit box per grid cell, per-instance
   offset/base/top/colour/pick-id, two-key Lambert + ambient, dark fog,
   GPU id-pass picking. Data: hero-data.bin (compose_hero.py) — the Sonoma
   country LOD0 packs composed at real lon/lat anchors, aggregated 3x3.
   Gold appears on exactly one element: the column under your pointer. */
(function () {
  "use strict";
  var cv = document.getElementById("heroCanvas");
  var veil = document.getElementById("heroVeil");
  var gloss = document.getElementById("heroGloss");
  function fail(msg) {
    var fb = document.getElementById("heroFallback");
    if (fb) fb.style.display = "block";
    if (cv) cv.style.display = "none";
    if (veil) { veil.style.display = "flex"; veil.textContent = msg; }
  }
  var gl = null;
  try { gl = cv.getContext("webgl2", { antialias: true, alpha: false }); } catch (e) { gl = null; }
  if (!gl) { fail("WebGL2 unavailable in this browser — static voxel render shown. The live map is at vox.sonomasays.com."); return; }

  var PAL = { 0: "#228b22", 1: "#6b8e23", 2: "#b8d68e", 3: "#f5deb3", 4: "#a9a9a9", 5: "#c4a882", 7: "#1e90ff", 8: "#4682b4" };
  var NAMES = { 0: "Tree cover", 1: "Shrub", 2: "Rangeland", 3: "Agriculture land", 4: "Developed space", 5: "Bareland", 7: "Water", 8: "Wet land" };
  var GOLD = [0.788, 0.635, 0.153], BUILT = [0.604, 0.541, 0.463], WATER = [0.055, 0.11, 0.17];
  function hexRgb(h) { var n = parseInt(h.slice(1), 16); return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255]; }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function mute(c) { var l = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]; return c.map(function (v) { return clamp((v + (l - v) * 0.30) * 0.94, 0, 1); }); }
  function cellColor(cls, cf, hM, gx, gy) {
    if (cf & 32) return WATER.slice();
    var c = mute(hexRgb(PAL[cls] || "#565a60"));
    if (cf & 16) c = BUILT.slice();
    else if (cf & 128) c = [c[0] * 0.92, c[1] * 1.08 + 0.02, c[2] * 0.9];
    var v = 0.9 + 0.05 * Math.sin(gx * 12.9898 + gy * 78.233) + clamp((hM - 20) / 900, 0, 0.08);
    return [clamp(c[0] * v, 0, 1), clamp(c[1] * v, 0, 1), clamp(c[2] * v, 0, 1)];
  }
  function mPersp(f, a, n, fr) { var t = 1 / Math.tan(f / 2), d = 1 / (n - fr); return new Float32Array([t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (fr + n) * d, -1, 0, 0, 2 * fr * n * d, 0]); }
  function mLook(e, c, up) {
    var zx = e[0] - c[0], zy = e[1] - c[1], zz = e[2] - c[2], l = Math.hypot(zx, zy, zz) || 1, z = [zx / l, zy / l, zz / l];
    var x = [up[1] * z[2] - up[2] * z[1], up[2] * z[0] - up[0] * z[2], up[0] * z[1] - up[1] * z[0]]; l = Math.hypot(x[0], x[1], x[2]) || 1; x = [x[0] / l, x[1] / l, x[2] / l];
    var y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]];
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0,
      -(x[0] * e[0] + x[1] * e[1] + x[2] * e[2]), -(y[0] * e[0] + y[1] * e[1] + y[2] * e[2]), -(z[0] * e[0] + z[1] * e[1] + z[2] * e[2]), 1]);
  }
  var VS = "#version 300 es\n" +
    "layout(location=0) in vec3 aPos; layout(location=1) in vec3 aNor;" +
    "layout(location=2) in vec2 aXZ; layout(location=3) in vec2 aYT; layout(location=4) in vec3 aCol;" +
    "layout(location=5) in float aId; layout(location=6) in float aBirth;" +
    "uniform mat4 uVP; uniform float uT; uniform float uPick; uniform int uPickMode;" +
    "out vec3 vNor; out vec3 vCol; out float vId; out float vFogZ;" +
    "void main(){ float ig = smoothstep(aBirth, aBirth + 0.30, uT);" +
    " float top = mix(aYT.x + 0.012, aYT.y, ig);" +
    " vec3 wp = vec3(aXZ.x + aPos.x * 0.94, mix(aYT.x, top, aPos.y), aXZ.y + aPos.z * 0.94);" +
    " vec4 cs = uVP * vec4(wp, 1.0); gl_Position = cs; vNor = aNor; vFogZ = cs.w;" +
    " vCol = (uPickMode == 0 && aId == uPick) ? vec3(0.788, 0.635, 0.153) : aCol; vId = aId; }";
  var FS = "#version 300 es\nprecision highp float;\nprecision highp int;\n" +
    "in vec3 vNor; in vec3 vCol; in float vId; in float vFogZ; uniform int uPickMode; out vec4 o;" +
    "void main(){ if (uPickMode == 1) { float id = vId + 1.0;" +
    " o = vec4(float(int(mod(id, 256.0))) / 255.0, float(int(mod(id / 256.0, 256.0))) / 255.0, float(int(mod(id / 65536.0, 256.0))) / 255.0, 1.0); return; }" +
    " vec3 n = normalize(vNor);" +
    " float d1 = max(dot(n, normalize(vec3(-0.45, 0.85, 0.35))), 0.0);" +
    " float d2 = max(dot(n, normalize(vec3(0.6, 0.25, -0.5))), 0.0);" +
    " vec3 c = vCol * (0.46 + 0.58 * d1 + 0.20 * d2);" +
    " float f = 1.0 - exp(-vFogZ * 0.00055); c = mix(c, vec3(0.031, 0.035, 0.039), clamp(f, 0.0, 1.0));" +
    " o = vec4(c, 1.0); }";
  function sh(t, s) { var h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h)); return h; }
  var prog, uVP, uT, uPick, uPickMode;
  try {
    prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error("link: " + gl.getProgramInfoLog(prog));
    gl.useProgram(prog);
    uVP = gl.getUniformLocation(prog, "uVP"); uT = gl.getUniformLocation(prog, "uT");
    uPick = gl.getUniformLocation(prog, "uPick"); uPickMode = gl.getUniformLocation(prog, "uPickMode");
  } catch (e) { fail("Shader failed (" + e.message + ") — static voxel render shown."); return; }

  // unit box: x/z in [-.5,.5], y in [0,1], 24 verts (True Map bindBox grammar)
  var bp = [], bn = [];
  var FACES = [
    [[-0.5, 0, -0.5], [0.5, 0, -0.5], [0.5, 1, -0.5], [-0.5, 1, -0.5], [0, 0, -1]],
    [[0.5, 0, -0.5], [0.5, 0, 0.5], [0.5, 1, 0.5], [0.5, 1, -0.5], [1, 0, 0]],
    [[0.5, 0, 0.5], [-0.5, 0, 0.5], [-0.5, 1, 0.5], [0.5, 1, 0.5], [0, 0, 1]],
    [[-0.5, 0, 0.5], [-0.5, 0, -0.5], [-0.5, 1, -0.5], [-0.5, 1, 0.5], [-1, 0, 0]],
    [[-0.5, 1, -0.5], [0.5, 1, -0.5], [0.5, 1, 0.5], [-0.5, 1, 0.5], [0, 1, 0]],
    [[-0.5, 0, 0.5], [0.5, 0, 0.5], [0.5, 0, -0.5], [-0.5, 0, -0.5], [0, -1, 0]]];
  var bi = [];
  FACES.forEach(function (f, k) { for (var i = 0; i < 4; i++) { bp.push(f[i][0], f[i][1], f[i][2]); bn.push(f[4][0], f[4][1], f[4][2]); } var b = k * 4; bi.push(b, b + 1, b + 2, b, b + 2, b + 3); });

  var state = { n: 0, cells: [], meta: null, az: -0.62, pol: 0.94, dist: 150, cx: -30, cz: 6, pick: -1, t0: performance.now(), drag: false, lastX: 0, lastY: 0, interacted: 0 };
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function buildMesh(cells, W, S, cLon, cLat, topMax) {
    var n = cells.length;
    var xz = new Float32Array(n * 2), yt = new Float32Array(n * 2), col = new Float32Array(n * 3),
        pk = new Float32Array(n), br = new Float32Array(n);
    var maxDim = Math.max(state.gw, state.gh);
    var hScale = maxDim * 0.16 / topMax;
    var maxR = 0;
    for (var k = 0; k < n; k++) {
      var c = cells[k];
      var x = c.gx - state.gw / 2, z = -(c.gy - state.gh / 2);
      xz[k * 2] = x; xz[k * 2 + 1] = z;
      yt[k * 2] = 0; yt[k * 2 + 1] = Math.max(c.top * hScale, 0.05);
      var cc = cellColor(c.cls, c.cf, c.top, c.gx, c.gy);
      col[k * 3] = cc[0]; col[k * 3 + 1] = cc[1]; col[k * 3 + 2] = cc[2];
      pk[k] = k;
      var r = Math.hypot(x / maxDim, z / maxDim); if (r > maxR) maxR = r;
      br[k] = r;
    }
    for (var m = 0; m < n; m++) br[m] = br[m] / (maxR || 1) * 0.85;
    var vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    function buf(data, loc, size) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, size, gl.FLOAT, false, 0, 0); if (loc >= 2) gl.vertexAttribDivisor(loc, 1); }
    buf(new Float32Array(bp), 0, 3); buf(new Float32Array(bn), 1, 3);
    buf(xz, 2, 2); buf(yt, 3, 2); buf(col, 4, 3); buf(pk, 5, 1); buf(br, 6, 1);
    var ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(bi), gl.STATIC_DRAW);
    gl.bindVertexArray(null);
    state.vao = vao; state.n = n;
    state.dist = maxDim * 1.16;
  }

  var pickFbo = null, pickTex = null;
  function sizePick() {
    if (pickTex) { gl.deleteTexture(pickTex); gl.deleteFramebuffer(pickFbo); }
    pickTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, pickTex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, cv.width, cv.height, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    var rb = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, rb);
    gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, cv.width, cv.height);
    pickFbo = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, pickFbo);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, pickTex, 0);
    gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, rb);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }
  function resize() {
    var r = cv.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, r.width < 760 ? 1.5 : 2);
    cv.width = Math.max(2, Math.round(r.width * dpr)); cv.height = Math.max(2, Math.round(r.height * dpr));
    sizePick();
  }
  function vp() {
    var asp = cv.width / cv.height;
    var dist = state.dist * (asp < 1.15 ? Math.min(1.15 / asp, 1.8) : 1);
    var ex = state.cx + Math.sin(state.az) * Math.cos(state.pol) * dist;
    var ey = Math.sin(state.pol) * dist;
    var ez = state.cz + Math.cos(state.az) * Math.cos(state.pol) * dist;
    return mMul(mPersp(0.72, asp, 0.5, 900), mLook([ex, ey, ez], [state.cx, 0, state.cz], [0, 1, 0]));
  }
  function mMul(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) { var s = 0; for (var k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; }
  function draw(pickMode) {
    gl.uniformMatrix4fv(uVP, false, vp());
    gl.uniform1f(uT, reduced ? 2.0 : Math.min((performance.now() - state.t0) / 1600, 2.0));
    gl.uniform1f(uPick, state.pick); gl.uniform1i(uPickMode, pickMode);
    gl.bindVertexArray(state.vao);
    gl.drawElementsInstanced(gl.TRIANGLES, 36, gl.UNSIGNED_SHORT, 0, state.n);
    gl.bindVertexArray(null);
  }
  var heroVisible = true, lastDraw = 0;
  if (window.IntersectionObserver) new IntersectionObserver(function (en) { heroVisible = en[0].isIntersecting; }, { rootMargin: "80px" }).observe(cv);
  function frame(now) {
    if (!state.vao) return;
    if (!heroVisible) { requestAnimationFrame(frame); return; }
    if (now - lastDraw < 30) { requestAnimationFrame(frame); return; }
    lastDraw = now;
    gl.viewport(0, 0, cv.width, cv.height);
    gl.clearColor(0.031, 0.035, 0.039, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    if (!reduced && !state.drag && performance.now() - state.interacted > 2600) state.az += 0.00045;
    draw(0);
    requestAnimationFrame(frame);
  }
  function doPick(px, py) {
    if (!state.vao) return -1;
    var r = cv.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var x = Math.round((px - r.left) * dpr), y = Math.round(cv.height - (py - r.top) * dpr);
    gl.bindFramebuffer(gl.FRAMEBUFFER, pickFbo);
    gl.viewport(0, 0, cv.width, cv.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
    draw(1);
    var out = new Uint8Array(4);
    gl.readPixels(x, y, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, out);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    var id = out[0] + out[1] * 256 + out[2] * 65536 - 1;
    return (id >= 0 && id < state.n) ? id : -1;
  }
  var pickQueued = null;
  cv.addEventListener("pointermove", function (e) {
    if (state.drag) return;
    pickQueued = [e.clientX, e.clientY];
  });
  setInterval(function () {
    if (!pickQueued) return;
    var p = pickQueued; pickQueued = null;
    var id = doPick(p[0], p[1]);
    state.pick = id;
    if (id >= 0) showGloss(state.cells[id]); else if (gloss) gloss.style.opacity = "0";
    cv.style.cursor = id >= 0 ? "pointer" : "grab";
  }, 50);
  cv.addEventListener("pointerdown", function (e) { state.drag = true; state.lastX = e.clientX; state.lastY = e.clientY; state.interacted = performance.now(); cv.setPointerCapture(e.pointerId); });
  cv.addEventListener("pointermove", function (e) {
    if (!state.drag) return;
    state.az -= (e.clientX - state.lastX) * 0.005;
    state.pol = clamp(state.pol + (e.clientY - state.lastY) * 0.004, 0.35, 1.35);
    state.lastX = e.clientX; state.lastY = e.clientY; state.interacted = performance.now();
  });
  cv.addEventListener("pointerup", function () { state.drag = false; state.interacted = performance.now(); });
  cv.addEventListener("wheel", function (e) { e.preventDefault(); state.dist = clamp(state.dist * (1 + Math.sign(e.deltaY) * 0.09), 30, 420); state.interacted = performance.now(); }, { passive: false });
  function regionOf(lon, lat) {
    if (!state.meta) return "";
    for (var i = 0; i < state.meta.tileBounds.length; i++) {
      var b = state.meta.tileBounds[i];
      if (lon >= b[0] && lon <= b[2] && lat >= b[1] && lat <= b[3]) return state.meta.tileNames[i] + " · " + state.meta.tileRegions[i];
    }
    return "Sonoma wine country";
  }
  function showGloss(c) {
    if (!gloss) return;
    var lon = state.W + (c.gx + 0.5) * state.cLon, lat = state.S + (c.gy + 0.5) * state.cLat;
    var kind = (c.cf & 32) ? "Water — pinned at DEM" :
      (c.cf & 64) ? "Identity-bearing cell — carries a PROVISIONAL IMBUUID in registry v3" :
      (c.cf & 16) ? "Built cell — building footprint (Microsoft BF via VoxCity)" : NAMES[c.cls] || "Land";
    gloss.innerHTML = "<b>" + regionOf(lon, lat) + "</b> · " + kind +
      "<br>top " + c.top.toFixed(1) + " m · " + lat.toFixed(4) + ", " + lon.toFixed(4) +
      "<br><span class='hg-dim'>one addressed column of 1,638,840 — vox.sonomasays.com holds the full grid</span>";
    gloss.style.opacity = "1";
  }
  Promise.all([
    fetch("hero-data.bin").then(function (r) { return r.arrayBuffer(); }),
    fetch("hero-meta.json").then(function (r) { return r.json(); })
  ]).then(function (res) {
    var buf = res[0]; state.meta = res[1];
    var dv = new DataView(buf);
    var n = dv.getUint32(0, true);
    state.W = dv.getFloat32(4, true); state.S = dv.getFloat32(8, true);
    state.cLon = dv.getFloat32(12, true); state.cLat = dv.getFloat32(16, true);
    var topMax = dv.getFloat32(20, true);
    var cells = [], p = 24, maxG = 0, maxH = 0;
    for (var k = 0; k < n; k++) {
      var gx = dv.getUint16(p, true), gy = dv.getUint16(p + 2, true), hq = dv.getUint8(p + 4), cf = dv.getUint8(p + 5); p += 6;
      cells.push({ gx: gx, gy: gy, top: hq / 255 * topMax, cls: cf & 15, cf: cf });
      if (gx > maxG) maxG = gx; if (gy > maxH) maxH = gy;
    }
    state.gw = maxG + 1; state.gh = maxH + 1; state.cells = cells;
    resize(); buildMesh(cells, state.W, state.S, state.cLon, state.cLat, topMax);
    if (veil) veil.style.display = "none";
    var cnt = document.getElementById("heroCount");
    if (cnt) cnt.textContent = n.toLocaleString("en-US");
    requestAnimationFrame(frame);
  }).catch(function () { fail("Hero data failed to load — static voxel render shown."); });
  window.addEventListener("resize", resize);
})();
