// Free in-browser audio tools: vocal remover (center-channel cancellation) and trimmer. Files never leave the device.
(function () {
  var AC = window.AudioContext || window.webkitAudioContext;
  var ctx = null;
  function ac() { if (!ctx) ctx = new AC(); if (ctx.state === 'suspended') ctx.resume(); return ctx; }
  function data(root) { var s = root.querySelector('.tool-data'); return s ? JSON.parse(s.textContent) : {}; }
  function fmt(t) { var m = Math.floor(t / 60), s = t - m * 60; return m + ':' + (s < 10 ? '0' : '') + s.toFixed(1); }
  function decode(file) {
    return file.arrayBuffer().then(function (buf) {
      return new Promise(function (res, rej) { ac().decodeAudioData(buf, res, rej); });
    });
  }
  function css(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
  function drawWave(cv, buf, sel) {
    var g = cv.getContext('2d'), W = cv.width, H = cv.height, d = buf.getChannelData(0), d2 = buf.numberOfChannels > 1 ? buf.getChannelData(1) : d;
    var step = Math.max(1, Math.floor(d.length / W)), mid = H / 2;
    g.clearRect(0, 0, W, H);
    if (sel) { g.fillStyle = 'rgba(127,220,201,.12)'; g.fillRect(sel[0] * W, 0, (sel[1] - sel[0]) * W, H); }
    for (var x = 0; x < W; x++) {
      var mn = 1, mx = -1, i0 = x * step;
      for (var i = i0; i < i0 + step && i < d.length; i += 4) { var v = (d[i] + d2[i]) / 2; if (v < mn) mn = v; if (v > mx) mx = v; }
      var inSel = !sel || (x / W >= sel[0] && x / W <= sel[1]);
      g.fillStyle = inSel ? (x / W < 0.5 ? '#8b8dff' : '#4fd1c5') : '#3a3f4f';
      g.fillRect(x, mid + mn * mid * 0.95, 1, Math.max(1, (mx - mn) * mid * 0.95));
    }
    if (sel) { g.fillStyle = '#eef0f6'; g.fillRect(Math.round(sel[0] * W), 0, 2, H); g.fillRect(Math.round(sel[1] * W) - 2, 0, 2, H); }
  }
  function wav(buf) { // 16-bit PCM WAV
    var ch = buf.numberOfChannels, sr = buf.sampleRate, n = buf.length, bytes = n * ch * 2;
    var ab = new ArrayBuffer(44 + bytes), v = new DataView(ab), o = 0;
    function s(str) { for (var i = 0; i < str.length; i++) v.setUint8(o++, str.charCodeAt(i)); }
    s('RIFF'); v.setUint32(o, 36 + bytes, true); o += 4; s('WAVEfmt '); v.setUint32(o, 16, true); o += 4;
    v.setUint16(o, 1, true); o += 2; v.setUint16(o, ch, true); o += 2; v.setUint32(o, sr, true); o += 4;
    v.setUint32(o, sr * ch * 2, true); o += 4; v.setUint16(o, ch * 2, true); o += 2; v.setUint16(o, 16, true); o += 2;
    s('data'); v.setUint32(o, bytes, true); o += 4;
    var chans = []; for (var c = 0; c < ch; c++) chans.push(buf.getChannelData(c));
    for (var i = 0; i < n; i++) for (c = 0; c < ch; c++) { var x = Math.max(-1, Math.min(1, chans[c][i])); v.setInt16(o, x < 0 ? x * 0x8000 : x * 0x7fff, true); o += 2; }
    return new Blob([ab], { type: 'audio/wav' });
  }
  function download(blob, name) {
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  }
  function peak(buf) { var p = 0; for (var c = 0; c < buf.numberOfChannels; c++) { var d = buf.getChannelData(c); for (var i = 0; i < d.length; i++) { var a = Math.abs(d[i]); if (a > p) p = a; } } return p; }
  function gain(buf, k) { for (var c = 0; c < buf.numberOfChannels; c++) { var d = buf.getChannelData(c); for (var i = 0; i < d.length; i++) d[i] *= k; } }
  function player(btn, label) {
    var src = null, stopLabel = '■';
    return {
      play: function (buf, from, dur) {
        this.stop();
        src = ac().createBufferSource(); src.buffer = buf; src.connect(ac().destination);
        src.onended = function () { src = null; btn.textContent = label; };
        src.start(0, from || 0, dur); btn.textContent = stopLabel + ' ' + label;
      },
      stop: function () { if (src) { src.onended = null; try { src.stop(); } catch (e) {} src = null; } btn.textContent = label; },
      playing: function () { return !!src; }
    };
  }
  // filter a mono signal through a Biquad in an OfflineAudioContext
  function filtered(signal, sr, type, freq) {
    var O = window.OfflineAudioContext || window.webkitOfflineAudioContext, oc = new O(1, signal.length, sr);
    var b = oc.createBuffer(1, signal.length, sr); b.getChannelData(0).set(signal);
    var s = oc.createBufferSource(); s.buffer = b;
    var f1 = oc.createBiquadFilter(), f2 = oc.createBiquadFilter(); f1.type = f2.type = type; f1.frequency.value = f2.frequency.value = freq;
    s.connect(f1); f1.connect(f2); f2.connect(oc.destination); s.start();
    return oc.startRendering().then(function (r) { return r.getChannelData(0); });
  }

  // ---------- vocal remover ----------
  var vr = document.querySelector('[data-vocal]');
  if (vr) {
    var V = data(vr), vcv = vr.querySelector('[data-canvas]'), vempty = vr.querySelector('[data-empty]'), vmsg = vr.querySelector('[data-msg]'), vmeta = vr.querySelector('[data-meta]');
    var mode = vr.querySelector('[data-mode]'), bass = vr.querySelector('[data-bass]');
    var bPlay = vr.querySelector('[data-play]'), bAB = vr.querySelector('[data-ab]'), bDl = vr.querySelector('[data-dl]');
    var pOut = player(bPlay, bPlay.textContent), pOrig = player(bAB, bAB.textContent);
    var orig = null, out = null, name = 'audio', busy = false;
    var buttons = function (on) { bPlay.disabled = bAB.disabled = bDl.disabled = !on; };
    function process() {
      if (!orig || busy) return;
      busy = true; buttons(false); pOut.stop(); pOrig.stop(); vmsg.textContent = V.working;
      var L = orig.getChannelData(0), Rr = orig.getChannelData(1), n = orig.length, sr = orig.sampleRate;
      var mid = new Float32Array(n), side = new Float32Array(n);
      for (var i = 0; i < n; i++) { mid[i] = (L[i] + Rr[i]) / 2; side[i] = (L[i] - Rr[i]) / 2; }
      var f = +bass.value, m = mode.value;
      var job = m === 'center' ? filtered(mid, sr, 'highpass', Math.max(f, 80)).then(function (hp) { return [hp, hp]; })
        : (f > 0 ? filtered(mid, sr, 'lowpass', f) : Promise.resolve(null)).then(function (lp) {
          var a = new Float32Array(n), b = new Float32Array(n);
          for (var i = 0; i < n; i++) { var lo = lp ? lp[i] : 0; a[i] = b[i] = side[i] + lo; }
          return [a, b];
        });
      job.then(function (ch) {
        out = ac().createBuffer(2, n, sr); out.getChannelData(0).set(ch[0]); out.getChannelData(1).set(ch[1]);
        var p = peak(out); if (p > 0) gain(out, 0.89 / p);
        drawWave(vcv, out); vmsg.textContent = V.ready; busy = false; buttons(true);
      }).catch(function () { vmsg.textContent = V.error; busy = false; });
    }
    vr.querySelector('[data-file]').addEventListener('change', function (e) {
      var file = e.target.files[0]; if (!file) return;
      name = (file.name || 'audio').replace(/\.[^.]+$/, ''); pOut.stop(); pOrig.stop(); buttons(false); vmsg.textContent = V.working;
      decode(file).then(function (b) {
        orig = b; vempty.hidden = true; drawWave(vcv, b);
        vmeta.innerHTML = '<span><b>' + fmt(b.duration) + '</b></span><span>' + b.numberOfChannels + ' ch</span><span>' + b.sampleRate + ' Hz</span>';
        var mono = b.numberOfChannels < 2;
        if (!mono) { var L = b.getChannelData(0), R = b.getChannelData(1), diff = 0, tot = 0; for (var i = 0; i < L.length; i += 50) { diff += Math.abs(L[i] - R[i]); tot += Math.abs(L[i]) + Math.abs(R[i]); } mono = tot === 0 || diff / tot < 0.002; }
        if (mono) { orig = null; vmsg.textContent = V.mono; return; }
        process();
      }).catch(function () { vmsg.textContent = V.error; });
    });
    mode.addEventListener('change', process); bass.addEventListener('change', process);
    bPlay.addEventListener('click', function () { pOrig.stop(); if (pOut.playing()) pOut.stop(); else if (out) pOut.play(out); });
    bAB.addEventListener('click', function () { pOut.stop(); if (pOrig.playing()) pOrig.stop(); else if (orig) pOrig.play(orig); });
    bDl.addEventListener('click', function () { if (out) download(wav(out), name + (mode.value === 'center' ? '-center' : '-karaoke') + '.wav'); });
  }

  // ---------- trimmer ----------
  var tr = document.querySelector('[data-trim]');
  if (tr) {
    var Tt = data(tr), tcv = tr.querySelector('[data-canvas]'), tempty = tr.querySelector('[data-empty]'), tmsg = tr.querySelector('[data-msg]'), tmeta = tr.querySelector('[data-meta]');
    var st = tr.querySelector('[data-start]'), en = tr.querySelector('[data-end]'), stv = tr.querySelector('[data-start-v]'), env = tr.querySelector('[data-end-v]');
    var fin = tr.querySelector('[data-fin]'), fout = tr.querySelector('[data-fout]'), norm = tr.querySelector('[data-norm]');
    var tPlay = tr.querySelector('[data-play]'), tDl = tr.querySelector('[data-dl]'), tp = player(tPlay, tPlay.textContent);
    var buf = null, tname = 'audio';
    function sel() { var a = +st.value / 1000, b = +en.value / 1000; return a < b ? [a, b] : [b, a]; }
    function upd() {
      if (!buf) return;
      var s = sel(); stv.textContent = fmt(s[0] * buf.duration); env.textContent = fmt(s[1] * buf.duration);
      drawWave(tcv, buf, s);
      tmeta.innerHTML = '<span>' + Tt.selection + ': <b>' + fmt((s[1] - s[0]) * buf.duration) + '</b></span><span>' + buf.numberOfChannels + ' ch</span><span>' + buf.sampleRate + ' Hz</span>';
    }
    function render() {
      var s = sel(), sr = buf.sampleRate, a = Math.floor(s[0] * buf.length), b = Math.max(a + 1, Math.floor(s[1] * buf.length)), n = b - a;
      var o = ac().createBuffer(buf.numberOfChannels, n, sr), fi = Math.min(n, Math.floor(+fin.value * sr)), fo = Math.min(n, Math.floor(+fout.value * sr));
      for (var c = 0; c < buf.numberOfChannels; c++) {
        var d = o.getChannelData(c); d.set(buf.getChannelData(c).subarray(a, b));
        for (var i = 0; i < fi; i++) d[i] *= i / fi;
        for (i = 0; i < fo; i++) d[n - 1 - i] *= i / fo;
      }
      var target = +norm.value;
      if (target) { var p = peak(o); if (p > 0) gain(o, Math.pow(10, target / 20) / p); }
      return o;
    }
    tr.querySelector('[data-file]').addEventListener('change', function (e) {
      var file = e.target.files[0]; if (!file) return;
      tname = (file.name || 'audio').replace(/\.[^.]+$/, ''); tp.stop(); tmsg.textContent = Tt.working; tPlay.disabled = tDl.disabled = true;
      decode(file).then(function (b) {
        buf = b; tempty.hidden = true; tmsg.textContent = ''; st.disabled = en.disabled = false; st.value = 0; en.value = 1000;
        tPlay.disabled = tDl.disabled = false; upd();
      }).catch(function () { tmsg.textContent = Tt.error; });
    });
    [st, en].forEach(function (el) { el.addEventListener('input', function () { tp.stop(); upd(); }); });
    tcv.addEventListener('click', function (e) {
      if (!buf) return;
      var r = tcv.getBoundingClientRect(), x = Math.round((e.clientX - r.left) / r.width * 1000), s = sel();
      if (Math.abs(x - s[0] * 1000) < Math.abs(x - s[1] * 1000)) st.value = x; else en.value = x;
      tp.stop(); upd();
    });
    tPlay.addEventListener('click', function () { if (tp.playing()) tp.stop(); else if (buf) tp.play(render()); });
    tDl.addEventListener('click', function () { if (buf) download(wav(render()), tname + '-trimmed.wav'); });
  }
})();
