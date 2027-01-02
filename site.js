/* Ubọk N̄wed specimen site — interactions. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var FAM = {
    serif: '"Ubọk N̄wed", Georgia, "Times New Roman", serif',
    sans: '"Ubọk N̄wed Sans", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif',
    mono: '"Ubọk N̄wed Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'
  };
  var STYLES = window.UBOKNWED_STYLES || [];
  var FEATURES = window.UBOKNWED_FEATURES || [];
  var CARDS = window.UBOKNWED_INUSE || [];
  var GG = window.UBOKNWED_GLYPHS || [];
  var className = { serif: 'serif', sans: 'sans', mono: 'mono' };

  function styleEl(el, s) {
    el.style.fontFamily = FAM[s.fam];
    el.style.fontWeight = s.weight;
    el.style.fontStyle = s.italic ? 'italic' : 'normal';
  }

  /* ---------------- theme + nav ---------------- */
  var themeBtn = $('#themeBtn');
  try { if (localStorage.getItem('uboknwed-theme') === 'light') document.body.classList.add('light'); } catch (e) {}
  themeBtn.addEventListener('click', function () {
    var light = document.body.classList.toggle('light');
    try { localStorage.setItem('uboknwed-theme', light ? 'light' : 'dark'); } catch (e) {}
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', light ? '#ffffff' : '#000000');
  });

  var nav = $('#nav'), navMenu = $('#navMenu'), burger = $('#burgerBtn');
  function onScroll() { nav.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  burger.addEventListener('click', function () {
    var open = navMenu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  navMenu.addEventListener('click', function (e) {
    if (e.target.closest('a')) { navMenu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closePicker(); navMenu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }
  });

  /* ---------------- shared style picker ---------------- */
  var picker = $('#picker'), pickerCb = null;
  function openPicker(anchor, heading, items, current, cb) {
    picker.innerHTML = '';
    var h = document.createElement('div'); h.className = 'ph'; h.textContent = heading; picker.appendChild(h);
    items.forEach(function (it, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.setAttribute('role', 'option');
      if (i === current) b.className = 'sel';
      var l = document.createElement('span'); l.textContent = it.label; b.appendChild(l);
      if (it.meta != null) { var m = document.createElement('span'); m.textContent = it.meta; b.appendChild(m); }
      b.addEventListener('click', function () { closePicker(); cb(i); });
      picker.appendChild(b);
    });
    picker.classList.add('open');
    anchor.setAttribute('aria-expanded', 'true');
    var r = anchor.getBoundingClientRect(), pr = picker.getBoundingClientRect();
    var left = Math.min(Math.max(8, r.left), window.innerWidth - pr.width - 10);
    var top = r.bottom + 4;
    if (top + pr.height > window.innerHeight - 10) top = Math.max(8, r.top - pr.height - 4);
    picker.style.left = left + 'px'; picker.style.top = top + 'px';
    pickerCb = { anchor: anchor, cb: cb };
  }
  function closePicker() {
    if (!picker.classList.contains('open')) return;
    picker.classList.remove('open');
    if (pickerCb && pickerCb.anchor) pickerCb.anchor.setAttribute('aria-expanded', 'false');
    pickerCb = null;
  }
  document.addEventListener('pointerdown', function (e) {
    if (!picker.classList.contains('open')) return;
    if (picker.contains(e.target)) return;
    if (e.target.closest('.te-pick, #giStyle, #otSelect')) return;
    closePicker();
  }, true);
  window.addEventListener('resize', closePicker);

  /* ---------------- information section ---------------- */
  $$('.acc-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var item = btn.parentElement;
      var open = item.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  var contBtn = $('#continueBtn'), intro = $('#intro');
  contBtn.addEventListener('click', function () {
    var open = intro.classList.toggle('open');
    contBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    contBtn.innerHTML = (open ? 'Show less' : 'Continue reading') + ' <i>' + (open ? '↑' : '→') + '</i>';
  });

  /* ---------------- styles list ---------------- */
  var stylesList = $('#stylesList');
  STYLES.forEach(function (s) {
    var a = document.createElement('a');
    a.href = '#spc-' + s.slug;
    a.title = s.name + ' ' + s.weight;
    var t = document.createElement('span');
    t.textContent = s.name;
    styleEl(t, s);
    var sup = document.createElement('sup');
    sup.textContent = s.weight;
    a.appendChild(t); a.appendChild(sup);
    stylesList.appendChild(a);
  });

  /* ---------------- specimens ---------------- */
  var editors = [];
  var specMount = $('#specimensList');

  function buildEditor(styleIdx, kind, textInit) {
    var s = STYLES[styleIdx];
    var ed = { styleIdx: styleIdx, kind: kind, dirty: false };
    var root = document.createElement('div');
    root.className = 'te';
    if (kind === 'display') root.id = 'spc-' + s.slug;

    var hud = document.createElement('div');
    hud.className = 'te-hud';

    var pick = document.createElement('button');
    pick.type = 'button'; pick.className = 'loz btnlike name te-pick';
    pick.setAttribute('aria-haspopup', 'listbox'); pick.setAttribute('aria-expanded', 'false');
    pick.setAttribute('aria-label', 'Choose a style');
    var nm = document.createElement('span'); nm.className = 'nm'; nm.textContent = s.name;
    pick.appendChild(nm);
    var caret = document.createElement('span'); caret.style.fontSize = '8px'; caret.textContent = '▼'; pick.appendChild(caret);
    hud.appendChild(pick);
    ed.nameBtn = pick; ed.nameEl = nm;

    var tag = document.createElement('span'); tag.className = 'loz tag'; tag.textContent = 'wt ' + s.weight; hud.appendChild(tag);
    ed.tagEl = tag;

    function makeSlider(label, min, max, step, value, fmt) {
      var wrap = document.createElement('label'); wrap.className = 'sl';
      var txt = document.createTextNode(label + ' '); wrap.appendChild(txt);
      var inp = document.createElement('input');
      inp.type = 'range'; inp.min = min; inp.max = max; inp.step = step; inp.value = value;
      inp.setAttribute('aria-label', label);
      wrap.appendChild(inp);
      var out = document.createElement('b'); wrap.appendChild(out);
      out.textContent = fmt(value);
      hud.appendChild(wrap);
      return { input: inp, out: out, fmt: fmt };
    }
    ed.size = makeSlider('size', kind === 'display' ? 20 : 18, kind === 'display' ? 560 : 180, 1, kind === 'display' ? 200 : 60, function (v) { return v + 'px'; });
    ed.track = makeSlider('tracking', -60, 140, 1, 0, function (v) { return (v / 1000).toFixed(3); });

    var hint = document.createElement('span'); hint.className = 'te-hint'; hint.textContent = 'Click the text to edit'; hud.appendChild(hint);
    root.appendChild(hud);

    var text = document.createElement('div');
    text.className = 'te-text ' + (kind === 'display' ? 'display' : 'para');
    text.setAttribute('contenteditable', 'true'); text.spellcheck = false;
    text.setAttribute('role', 'textbox'); text.setAttribute('aria-multiline', kind === 'display' ? 'false' : 'true');
    text.setAttribute('aria-label', kind === 'display' ? 'Display specimen text — editable' : 'Paragraph specimen text — editable');
    text.textContent = textInit;
    root.appendChild(text);

    ed.root = root; ed.text = text;
    styleEl(text, s);

    ed.size.input.addEventListener('input', function () {
      var v = +this.value;
      text.style.fontSize = v + 'px';
      ed.size.out.textContent = v + 'px';
      ed.dirty = true;
    });
    ed.track.input.addEventListener('input', function () {
      var v = +this.value;
      text.style.letterSpacing = (v / 1000) + 'em';
      ed.track.out.textContent = (v / 1000).toFixed(3);
    });
    pick.addEventListener('click', function (e) {
      e.stopPropagation();
      openPicker(pick, 'Choose a style', STYLES.map(function (st) { return { label: st.name, meta: st.weight }; }), ed.styleIdx, function (i) {
        ed.styleIdx = i; var ns = STYLES[i];
        styleEl(ed.text, ns);
        ed.nameEl.textContent = ns.name;
        ed.tagEl.textContent = 'wt ' + ns.weight;
        if (ed.kind === 'display' && !ed.dirty) fitEditor(ed);
        else if (ed.kind === 'display') { /* keep user size */ }
      });
    });
    if (kind === 'display') {
      text.addEventListener('keydown', function (e) { if (e.key === 'Enter') e.preventDefault(); });
      text.addEventListener('input', function () { if (!ed.dirty) fitEditor(ed); });
    }
    editors.push(ed);
    return root;
  }

  function fitEditor(ed) {
    var el = ed.text, max = ed.root.clientWidth || el.parentElement.clientWidth;
    if (!max) return;
    el.style.fontSize = '100px';
    var lo = 14, hi = 560;
    for (var i = 0; i < 16; i++) {
      var mid = (lo + hi) / 2;
      el.style.fontSize = mid + 'px';
      if (el.scrollWidth > max + 0.5) hi = mid; else lo = mid;
    }
    var px = Math.max(14, Math.floor(lo * 10) / 10);
    el.style.fontSize = px + 'px';
    ed.size.input.value = Math.round(px);
    ed.size.out.textContent = Math.round(px) + 'px';
  }

  STYLES.forEach(function (s, i) {
    specMount.appendChild(buildEditor(i, 'display', s.word));
    specMount.appendChild(buildEditor(i, 'para', s.para));
  });

  // long-form voices
  var multiText = 'Ubọk N̄wed began with a headline: one line, set large enough to hold a room. The serif does that work with firm stems, fine hairlines and long, quiet serifs. Around it, Ubọk N̄wed Sans keeps the page legible at reading size, and Ubọk N̄wed Mono keeps figures in their columns. Set a page in one family or all three — the proportions are shared, so the rhythm holds. The family is released under the MIT License for print, web, product and broadcast, with static styles for every role.';
  var multiStyles = [4, 6, 7, 2];
  var multiMount = $('#multiList');
  multiStyles.forEach(function (idx) {
    var s = STYLES[idx];
    var wrap = document.createElement('div'); wrap.className = 'multi';
    var hud = document.createElement('div'); hud.className = 'te-hud';
    [{ t: s.name, c: 'loz name' }, { t: String(s.weight), c: 'loz tag' }, { t: '15px', c: 'loz tag' }, { t: '0.000', c: 'loz tag' }].forEach(function (o) {
      var sp = document.createElement('span'); sp.className = o.c; sp.textContent = o.t; hud.appendChild(sp);
    });
    var body = document.createElement('div'); body.className = 'te-text small'; body.textContent = multiText;
    styleEl(body, s);
    wrap.appendChild(hud); wrap.appendChild(body);
    multiMount.appendChild(wrap);
  });

  function refreshFlexible() {
    editors.forEach(function (ed) {
      if (ed.kind === 'display' && !ed.dirty) fitEditor(ed);
      else if (ed.kind === 'para' && !ed.dirty) {
        var px = Math.round(parseFloat(getComputedStyle(ed.text).fontSize));
        ed.size.input.value = Math.min(+ed.size.input.max, Math.max(+ed.size.input.min, px));
        ed.size.out.textContent = px + 'px';
      }
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(refreshFlexible); else window.addEventListener('load', refreshFlexible);
  window.addEventListener('load', function () { setTimeout(refreshFlexible, 60); });
  var rzTimer;
  window.addEventListener('resize', function () { clearTimeout(rzTimer); rzTimer = setTimeout(refreshFlexible, 140); });

  /* ---------------- OpenType feature browser ---------------- */
  var otIdx = 0, otOn = true;
  var otSelect = $('#otSelect'), otSwitch = $('#otSwitch');
  function renderOT() {
    var f = FEATURES[otIdx]; if (!f) return;
    $('#otSelectLabel').textContent = f.label;
    $('#otTag').textContent = f.tag;
    $('#otDesc').textContent = f.desc;
    var ex = $('#otExample');
    ex.innerHTML = f.example;
    ex.classList.toggle('on', otOn);
    ex.style.fontFeatureSettings = otOn ? '"' + f.tag + '" 1' : 'normal';
    otSwitch.classList.toggle('on', otOn);
    $('#otState').textContent = otOn ? 'On' : 'Off';
    $('#otCss').textContent = 'font-feature-settings: "' + f.tag + '" 1;';
    var wall = $('#otGlyphwall'); wall.innerHTML = '';
    (f.glyphs || []).forEach(function (g) {
      var sp = document.createElement('span'); sp.textContent = g;
      if (otOn) { sp.className = 'hl'; sp.style.fontFeatureSettings = '"' + f.tag + '" 1'; }
      wall.appendChild(sp);
    });
  }
  otSelect.addEventListener('click', function (e) {
    e.stopPropagation();
    openPicker(otSelect, 'Choose a feature', FEATURES.map(function (f) { return { label: f.label, meta: f.tag }; }), otIdx, function (i) { otIdx = i; renderOT(); });
  });
  otSwitch.addEventListener('click', function (e) { e.preventDefault(); otOn = !otOn; renderOT(); });
  $$('.ot-tab').forEach(function (tab) {
    tab.addEventListener('click', function () {
      $$('.ot-tab').forEach(function (t) { t.classList.toggle('active', t === tab); t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); });
      $$('.ot-panel').forEach(function (p) { p.classList.toggle('active', p.getAttribute('data-panel') === tab.getAttribute('data-tab')); });
    });
  });
  renderOT();

  /* ---------------- glyph inspector ---------------- */
  var giText = $('#giText'), giCode = $('#giCode'), giChar = $('#giChar'), giName = $('#giName'),
      giAdv = $('#giAdv'), giList = $('#giList'), giStyle = $('#giStyle'), giStyleLabel = $('#giStyleLabel'),
      giStage = $('#giStage'), giOutline = $('#giOutline'), guides = $('#giGuides');
  var gStyleIdx = 0, gSel = { c: 'A', n: 'A', cat: 'Uppercase' };
  (function buildGuides() {
    var up = 340 / 1000, base = 512;
    var rows = [['Ascender', 1080], ['Cap height', 700], ['X-height', 496], ['Baseline', 0], ['Descender', -230]];
    var html = '';
    rows.forEach(function (r) {
      var y = base - r[1] * up, ty = r[1] >= 0 ? y - 6 : y + 14;
      html += '<line class="mline' + (r[1] === 0 ? ' base' : '') + '" x1="56" x2="784" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '"></line>' +
              '<text class="mlab" x="60" y="' + ty.toFixed(1) + '">' + r[0] + '</text>' +
              '<text class="mval" x="780" y="' + ty.toFixed(1) + '" text-anchor="end">' + r[1] + '</text>';
    });
    guides.innerHTML = html;
  })();

  (function buildGlyphList() {
    if (!GG.length) return;
    GG.forEach(function (group) {
      var h = document.createElement('div'); h.className = 'gi-cat'; h.textContent = group.cat; giList.appendChild(h);
      var grid = document.createElement('div'); grid.className = 'gi-grid';
      group.items.forEach(function (it) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'gi-cell'; b.textContent = it[0]; b.title = it[1];
        b.dataset.c = it[0]; b.dataset.n = it[1]; b.dataset.cat = group.cat;
        grid.appendChild(b);
      });
      giList.appendChild(grid);
    });
  })();

  var measure = document.createElement('canvas').getContext('2d');
  function advanceUnits(ch, idx) {
    var s = STYLES[idx];
    try { measure.font = (s.italic ? 'italic ' : '') + s.weight + ' 1000px ' + FAM[s.fam]; } catch (e) {}
    return Math.round(measure.measureText(ch).width);
  }
  function applyGlyphStyle() {
    var s = STYLES[gStyleIdx];
    styleEl(giText, s);
    giList.style.fontFamily = FAM[s.fam];
    giList.style.fontWeight = s.weight;
    giList.style.fontStyle = s.italic ? 'italic' : 'normal';
    giStyleLabel.textContent = s.name;
    giAdv.textContent = 'Advance ' + advanceUnits(gSel.c, gStyleIdx) + ' / 1000 em';
  }
  function updateGlyph() {
    giText.textContent = gSel.c;
    giCode.textContent = 'U+' + gSel.c.codePointAt(0).toString(16).toUpperCase().padStart(4, '0');
    giChar.textContent = gSel.c;
    giName.textContent = gSel.n + ' · ' + gSel.cat.toLowerCase();
    var s = STYLES[gStyleIdx];
    giText.style.fontStyle = s.italic ? 'italic' : 'normal';
    giAdv.textContent = 'Advance ' + advanceUnits(gSel.c, gStyleIdx) + ' / 1000 em';
    $$('.gi-cell.sel', giList).forEach(function (c) { c.classList.remove('sel'); });
    $$('.gi-cell', giList).forEach(function (c) { if (c.dataset.c === gSel.c && c.dataset.n === gSel.n) c.classList.add('sel'); });
  }
  giList.addEventListener('click', function (e) {
    var b = e.target.closest('.gi-cell'); if (!b) return;
    gSel = { c: b.dataset.c, n: b.dataset.n, cat: b.dataset.cat };
    updateGlyph();
  });
  giStyle.addEventListener('click', function (e) {
    e.stopPropagation();
    openPicker(giStyle, 'Choose a style', STYLES.map(function (s) { return { label: s.name, meta: s.weight }; }), gStyleIdx, function (i) {
      gStyleIdx = i; applyGlyphStyle(); updateGlyph();
    });
  });
  giOutline.addEventListener('click', function (e) {
    e.preventDefault();
    giOutline.classList.toggle('on');
    giStage.classList.toggle('outline');
  });
  if (GG.length) { applyGlyphStyle(); updateGlyph(); }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (GG.length) updateGlyph(); });

  /* ---------------- in use ---------------- */
  (function buildInUse() {
    var mount = $('#inuse'); if (!mount) return;
    CARDS.forEach(function (c) {
      var art = document.createElement('article');
      art.className = 'iu' + (c.wide ? ' wide' : '') + (c.hidden ? ' hidden-card' : '');
      var a = document.createElement('a'); a.href = '#specimens'; a.setAttribute('aria-label', c.title + ' — set in ' + c.fams);
      var cover = document.createElement('div'); cover.className = 'iu-cover';
      cover.style.aspectRatio = c.ratio; cover.style.background = c.bg; cover.style.color = c.fg;
      cover.innerHTML = c.art;
      var cap = document.createElement('div'); cap.className = 'iu-cap';
      var b = document.createElement('b'); b.textContent = c.title; cap.appendChild(b);
      var cnt = document.createElement('span'); cnt.className = 'cnt'; cnt.textContent = c.count; cap.appendChild(cnt);
      var fam = document.createElement('span'); fam.className = 'fam'; fam.textContent = c.fams; cap.appendChild(fam);
      a.appendChild(cover); a.appendChild(cap); art.appendChild(a); mount.appendChild(art);
    });
    var more = document.createElement('div'); more.className = 'iu-more'; more.id = 'iuMore';
    var btn = document.createElement('button'); btn.type = 'button';
    btn.innerHTML = 'See more Ubọk N̄wed in use <span>→</span>';
    btn.addEventListener('click', function () {
      $$('.hidden-card', mount).forEach(function (el) { el.classList.remove('hidden-card'); });
      more.remove();
    });
    more.appendChild(btn); mount.appendChild(more);
  })();

  /* ---------------- footer ---------------- */
  $$('[data-spc]').forEach(function (a) { a.href = '#spc-' + a.getAttribute('data-spc'); });
  var subForm = $('#subForm'), subMsg = $('#subMsg');
  subForm.addEventListener('submit', function (e) {
    e.preventDefault();
    var val = $('#subEmail').value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) { subMsg.textContent = 'Enter a valid email address.'; return; }
    subMsg.textContent = 'Thank you — updates about Ubọk N̄wed will go to ' + val + '.';
    subForm.querySelector('button').disabled = true;
    $('#subEmail').disabled = true;
  });
  var d = new Date();
  var months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var hh = d.getHours(); var ap = hh >= 12 ? 'pm' : 'am'; hh = hh % 12 || 12; var mm = ('0' + d.getMinutes()).slice(-2);
  var bt = $('#buildTime');
  if (bt) bt.textContent = 'Site build ' + d.getDate() + ' ' + months[d.getMonth()] + ' ' + d.getFullYear() + ' at ' + hh + ':' + mm + ap;

  // expose for debugging
  window.UbokNwed = { editors: editors, fit: refreshFlexible, closePicker: closePicker };
})();
