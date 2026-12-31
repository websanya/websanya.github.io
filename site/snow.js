(function () {
  "use strict";

  // Falling snow that settles on the project slabs. The rules and numbers follow the snow of LampaX Lite
  // (SnowModel.java): a flake that crosses a slab's top edge turns into grains, and the cap deepens as it fills.
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var month = new Date().getMonth();
  if (month > 1 && month < 11) return; // December to February only, by the visitor's clock

  var FRAME = 30; // ms: about 30 frames a second is enough for motion this slow
  var root = document.documentElement;
  var sky = document.createElement("canvas");
  var ctx = sky.getContext("2d");
  var caps = [];
  var flakes = [];
  var sprites = {};
  var width, height, dpr, ui, last = 0;

  function rand(lo, hi) { return lo + Math.random() * (hi - lo); }

  function dot(c, x, y, d) {
    c.beginPath();
    c.arc(x + d / 2, y + d / 2, d * 0.3875, 0, Math.PI * 2);
    c.fill();
  }

  // Six spokes with side branches, in three line weights.
  function sprite(kind, color) {
    var key = kind + color;
    if (sprites[key]) return sprites[key];
    var el = document.createElement("canvas");
    el.width = el.height = 64;
    var c = el.getContext("2d");
    c.strokeStyle = color;
    c.lineCap = "round";
    c.lineWidth = 2.2 + kind * 0.8;
    c.translate(32, 32);
    for (var i = 0; i < 6; i++) {
      c.beginPath();
      c.moveTo(0, 0);
      c.lineTo(22, 0);
      c.moveTo(16, -3.5);
      c.lineTo(12, 0);
      c.lineTo(16, 3.5);
      c.stroke();
      c.rotate(Math.PI / 3);
    }
    return (sprites[key] = el);
  }

  function reset(f, fresh) {
    f.kind = Math.random() < 0.72 ? 1 + Math.floor(Math.random() * 3) : 0;
    f.size = 2 * (f.kind ? rand(2.7, 6.6) : rand(1, 2.7));
    f.x = rand(0, width);
    f.y = fresh ? rand(-height, 0) : rand(-height / 2, -14);
    f.vx = rand(-0.3, 0.3);
    f.vy = f.kind ? rand(0.22, 1.05) : rand(0.55, 1.55);
    f.alpha = rand(0.35, 0.95);
    return f;
  }

  // One grain of a cap. share is how many LampaX posters wide the slab is, so wide slabs fill as evenly as narrow ones.
  function grain(cap, x, alpha) {
    if (cap.count >= 400 * cap.share) return;
    var depth = (2 + cap.count / cap.share / 18) * ui;
    cap.count++;
    cap.ctx.globalAlpha = alpha;
    dot(cap.ctx, x, rand(0, depth), 2 * rand(2.2, 6.2) * ui);
  }

  // Sizes a cap to its slab; after a resize the same amount of snow is laid out again.
  function fit(cap, w) {
    var count = cap.count;
    cap.width = w;
    cap.share = Math.max(1, w / ui / 200);
    cap.count = 0;
    cap.el.width = Math.round(w * dpr);
    cap.el.height = Math.round(46 * ui * dpr);
    cap.el.style.height = 46 * ui + "px";
    cap.ctx.scale(dpr, dpr);
    cap.ctx.fillStyle = "#fff";
    for (var i = 0; i < count; i++) grain(cap, rand(0, w), rand(0.5, 0.9));
  }

  function resize() {
    var before = width;
    width = root.clientWidth;
    height = window.innerHeight;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    ui = Math.max(0.7, Math.min(1, width / 1440));
    sky.width = Math.round(width * dpr);
    sky.height = Math.round(height * dpr);
    var target = Math.round(Math.max(70, Math.min(200, width * height / 8000)));
    while (flakes.length < target) flakes.push(reset({}, true));
    flakes.length = target;
    if (before !== width) flakes.forEach(function (f) { f.x = rand(0, width); });
    last = 0; // sizing the canvas cleared it: draw the next frame at once
  }

  function land(f, px, py, tops) {
    for (var i = 0; i < tops.length; i++) {
      var t = tops[i];
      if (f.y < t.y || py >= t.y + 3) continue;
      var x = py < t.y ? px + (f.x - px) * (t.y - py) / (f.y - py) : f.x;
      if (x < t.left + 10 || x > t.left + t.cap.width - 10) continue;
      var wide = Math.min(2, t.cap.share);
      var n = Math.round(7 * wide);
      for (var g = 0; g < n; g++) {
        grain(t.cap, x - t.left + (g ? rand(-12, 12) * wide : 0), Math.min(g ? 0.75 : 0.9, f.alpha + 0.15));
      }
      return true;
    }
    return false;
  }

  function frame(now) {
    requestAnimationFrame(frame);
    var dt = now - last;
    if (dt < FRAME) return;
    last = now;
    dt = Math.min(dt, 100); // back from a hidden tab: go on from where it was
    var k = dt / 16.67;
    var color = root.getAttribute("data-theme") === "light" ? "#6f8aa6" : "#fff"; // white is lost on the light page

    var tops = [];
    caps.forEach(function (cap) {
      var r = cap.slab.getBoundingClientRect();
      if (r.top < 0 || r.top > height) return;
      var w = cap.slab.offsetWidth; // not r.width, which the press effect scales
      if (cap.width !== w) fit(cap, w);
      tops.push({ cap: cap, left: r.left, y: r.top + 2 });
    });

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);
    ctx.fillStyle = color;
    flakes.forEach(function (f, i) {
      var px = f.x, py = f.y;
      f.y += f.vy * k;
      f.x += f.vx * k + Math.sin((f.y + i) * 0.01) * 0.006 * dt;
      if (f.y > height + 12 || (f.y > 0 && land(f, px, py, tops))) reset(f);
      if (f.x < -12) f.x = width + 12;
      else if (f.x > width + 12) f.x = -12;
      if (f.y < -f.size) return;
      ctx.globalAlpha = f.alpha;
      if (f.kind) ctx.drawImage(sprite(f.kind, color), f.x, f.y, f.size, f.size);
      else dot(ctx, f.x, f.y, f.size);
    });
  }

  sky.className = "snow";
  sky.setAttribute("aria-hidden", "true");
  document.body.appendChild(sky);
  document.querySelectorAll(".slab").forEach(function (slab) {
    var el = document.createElement("canvas");
    el.className = "snow-cap";
    el.setAttribute("aria-hidden", "true");
    slab.appendChild(el);
    caps.push({ slab: slab, el: el, ctx: el.getContext("2d"), width: 0, share: 1, count: 0 });
  });
  resize();
  window.addEventListener("resize", resize);
  requestAnimationFrame(frame);
})();
