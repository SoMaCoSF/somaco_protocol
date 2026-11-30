#!/usr/bin/env python3
"""Build estate-explorer.html from the Vercel census table.

Source of truth (only source): ~/workspace/estate-presentation/vercel-census.md
Parses the full 192-project table, classifies each custom domain into a
family by suffix rule, embeds the result as JSON in a single self-contained
HTML file. No network, no CDN, no external assets in the output.
"""
import json
import re
from collections import Counter
from pathlib import Path

CENSUS = Path('/home/hatch/workspace/estate-presentation/vercel-census.md')
OUT = Path(__file__).with_name('estate-explorer.html')


def domain_family(d: str) -> str:
    dd = d[2:] if d.startswith('*.') else d
    if dd.endswith('somacosf.com'):
        return 'somacosf'
    if dd.endswith('says.com'):
        return 'says'
    return 'other'


def parse():
    src = CENSUS.read_text()
    tbl = src.split('## Full project table')[1].split('## Notes')[0]
    rows = []
    for line in tbl.splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) != 3 or cells[0] in ('Project', '') or set(cells[0]) <= set('-: '):
            continue
        name, domcell, statecell = cells
        domains = [] if domcell == '*(vercel.app only)*' else [d.strip() for d in domcell.split(',')]
        if 'NO PRODUCTION DEPLOYMENT' in statecell:
            state, date = 'NONE', None
        else:
            m = re.match(r'(READY|ERROR|BLOCKED) · (\d{4}-\d{2}-\d{2})', statecell)
            state, date = m.group(1), m.group(2)
        rows.append({
            'n': name,
            's': state,
            'd': date,
            'doms': [{'h': h, 'f': domain_family(h)} for h in domains],
        })
    return rows


HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>THE ESTATE EXPLORER · SoMaCo</title>
<style>
  :root{
    --bg:#0b0e0d; --surface:#141815; --surface2:#181d19; --line:#232a24;
    --text:#d8dcd2; --muted:#9aa294; --faint:#6b7263;
    --gold:#C9A227; --emerald:#3f9e6b; --emerald-dim:#2e7d5f;
    --rust:#c04a32; --burnt:#c07a2e;
    --mono:ui-monospace,'SF Mono',Menlo,Consolas,monospace;
    --sans:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);line-height:1.5}
  .wrap{max-width:1560px;margin:0 auto;padding:28px 22px 40px}
  header h1{font-family:var(--mono);font-size:15px;letter-spacing:.22em;color:var(--text);margin:0 0 6px}
  header h1 .gold{color:var(--gold)}
  .gloss{color:var(--muted);font-size:14.5px;max-width:900px;margin:0 0 4px}
  .gloss b{color:var(--text);font-weight:600}
  .counts{font-family:var(--mono);font-size:12.5px;letter-spacing:.06em;color:var(--muted);
    border:1px solid var(--line);background:var(--surface);border-radius:10px;
    padding:12px 16px;margin:18px 0 14px;display:flex;flex-wrap:wrap;gap:6px 22px}
  .counts .k{color:var(--faint)}
  .counts .v{color:var(--text)}
  .counts .v.ready{color:var(--emerald)} .counts .v.error{color:var(--rust)}
  .counts .v.blocked{color:var(--burnt)} .counts .v.gold{color:var(--gold)}
  .controls{display:flex;flex-wrap:wrap;gap:14px 26px;align-items:flex-end;margin:0 0 8px}
  .ctl label{display:block;font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;color:var(--faint);margin:0 0 6px}
  #q{background:var(--surface);border:1px solid var(--line);border-radius:8px;color:var(--text);
    font-family:var(--mono);font-size:13.5px;padding:9px 12px;width:300px;max-width:78vw}
  #q:focus{outline:2px solid var(--gold);outline-offset:1px}
  .chips{display:flex;flex-wrap:wrap;gap:6px}
  .chip{font-family:var(--mono);font-size:11.5px;letter-spacing:.05em;color:var(--muted);
    background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:7px 13px;cursor:pointer}
  .chip:hover{color:var(--text);border-color:var(--faint)}
  .chip:focus-visible{outline:2px solid var(--gold);outline-offset:1px}
  .chip[aria-pressed="true"]{color:#0b0e0d;background:var(--gold);border-color:var(--gold);font-weight:700}
  .chip .n{opacity:.75}
  .note{color:var(--faint);font-size:12.5px;margin:2px 0 14px}
  .layout{display:grid;grid-template-columns:1fr;gap:18px}
  @media (min-width:1120px){ .layout{grid-template-columns:minmax(0,1fr) 340px} }
  .field{display:grid;grid-template-columns:repeat(auto-fill,minmax(108px,1fr));gap:7px;align-content:start}
  .cellwrap{clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);background:#262e27;padding:2px}
  .cellwrap:focus-within{background:var(--gold)}
  .cellwrap.sel{background:var(--gold)}
  .cell{clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);
    width:100%;aspect-ratio:1.18;border:0;cursor:pointer;padding:10px 14px;
    display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;
    font-family:var(--mono);text-align:center;color:var(--text)}
  .cell:focus{outline:none}
  .cell .nm{font-size:10.5px;line-height:1.25;word-break:break-all;max-height:2.6em;overflow:hidden}
  .cell .st{font-size:8.5px;letter-spacing:.12em;color:var(--faint)}
  .cell .dt{width:7px;height:7px;border-radius:50%;background:var(--emerald)}
  .cell[data-s="READY"]{background:#131c15}
  .cell[data-s="READY"] .st{color:var(--emerald)}
  .cell[data-s="ERROR"]{background:#221210}
  .cell[data-s="ERROR"] .dt{background:var(--rust)} .cell[data-s="ERROR"] .st{color:var(--rust)}
  .cell[data-s="BLOCKED"]{background:#20180e}
  .cell[data-s="BLOCKED"] .dt{background:var(--burnt)} .cell[data-s="BLOCKED"] .st{color:var(--burnt)}
  .cell[data-s="NONE"]{background:repeating-linear-gradient(45deg,#10130f 0 6px,#0d100c 6px 12px)}
  .cell[data-s="NONE"] .dt{background:transparent;border:1px solid var(--faint)}
  .cell[data-s="NONE"] .nm{color:var(--muted)}
  .empty{grid-column:1/-1;color:var(--muted);font-family:var(--mono);font-size:13px;
    border:1px dashed var(--line);border-radius:10px;padding:22px;text-align:center}
  aside.panel{border:1px solid var(--line);background:var(--surface);border-radius:12px;padding:18px 18px 14px;align-self:start}
  @media (min-width:1120px){ aside.panel{position:sticky;top:18px} }
  .panel h2{font-family:var(--mono);font-size:17px;margin:0 0 2px;word-break:break-all}
  .panel .hint{color:var(--faint);font-size:13px}
  .panel .row{font-family:var(--mono);font-size:12px;color:var(--muted);margin:8px 0 0}
  .panel .row .k{color:var(--faint);letter-spacing:.1em;font-size:10.5px;display:block;margin-bottom:2px}
  .stchip{display:inline-block;font-family:var(--mono);font-size:11px;letter-spacing:.1em;
    border:1px solid var(--line);border-radius:999px;padding:3px 10px;color:var(--emerald)}
  .stchip.ERROR{color:var(--rust)} .stchip.BLOCKED{color:var(--burnt)} .stchip.NONE{color:var(--muted)}
  .doms{list-style:none;margin:6px 0 0;padding:0}
  .doms li{font-family:var(--mono);font-size:12px;padding:6px 0;border-bottom:1px solid var(--line);
    display:flex;justify-content:space-between;gap:10px;word-break:break-all}
  .doms li:last-child{border-bottom:0}
  .ftag{flex:none;font-size:9.5px;letter-spacing:.1em;color:var(--faint);border:1px solid var(--line);
    border-radius:4px;padding:1px 6px;height:fit-content}
  .ftag.somacosf{color:var(--emerald)} .ftag.says{color:#7fa8c9}
  footer{margin-top:26px;border-top:1px solid var(--line);padding-top:14px;color:var(--faint);
    font-family:var(--mono);font-size:11px;letter-spacing:.04em;line-height:1.7}
  @media (prefers-reduced-motion: reduce){ *{transition:none!important} }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>THE ESTATE EXPLORER <span class="gold">· SOMACO</span></h1>
    <p class="gloss"><b>The breadth of the estate, as a field you can touch.</b>
    Every project the Vercel census counted is one cell below. Filter by domain family,
    filter by production state, search by name, open a cell to see its domains.
    The counts above the field are computed from the field itself, so this page
    cannot claim more than its own data holds. The broken edges are part of the
    breadth: ERROR and BLOCKED cells wear the owed register and filter on their own.</p>
  </header>

  <div class="counts" id="counts" aria-live="polite"></div>

  <div class="controls">
    <div class="ctl">
      <label for="q">SEARCH · NAME OR DOMAIN</label>
      <input id="q" type="search" autocomplete="off" placeholder="try: spoc, hex, says, pay">
    </div>
    <div class="ctl">
      <label id="famlabel">DOMAIN FAMILY</label>
      <div class="chips" role="group" aria-labelledby="famlabel" id="famchips"></div>
    </div>
    <div class="ctl">
      <label id="stlabel">PRODUCTION STATE</label>
      <div class="chips" role="group" aria-labelledby="stlabel" id="stchips"></div>
    </div>
  </div>
  <p class="note">A project whose domains span two families appears under both. Tab to a cell, Enter opens it, Esc clears the selection.</p>

  <div class="layout">
    <div class="field" id="field"></div>
    <aside class="panel" id="panel" aria-live="polite"></aside>
  </div>

  <footer>
    SOURCE · Vercel census 2026-11-29 (~/workspace/estate-presentation/vercel-census.md), table parsed whole, nothing fetched live.<br>
    DOMAIN FAMILY · suffix rule: somacosf.com is somacosf, *says.com is says, everything else custom is other, no custom domain is vercel.app-only.<br>
    BUILT · somaco_protocol/interactives/estate-explorer · one file, no CDN, no external assets.
  </footer>
</div>

<script type="application/json" id="data">__DATA__</script>
<script>
(function(){
  var DATA = JSON.parse(document.getElementById('data').textContent);
  var FAMS = ['ALL','somacosf','says','other','vercel'];
  var FAMLABEL = {ALL:'ALL', somacosf:'SOMACOSF', says:'SAYS', other:'OTHER', vercel:'VERCEL.APP ONLY'};
  var STS = ['ALL','READY','ERROR','BLOCKED','NONE'];
  var STLABEL = {ALL:'ALL', READY:'READY', ERROR:'ERROR', BLOCKED:'BLOCKED', NONE:'NO PRODUCTION'};
  var state = {q:'', fam:'ALL', st:'ALL', sel:null};

  function famsOf(p){ var s={}; p.doms.forEach(function(d){ s[d.f]=1; }); return Object.keys(s); }
  function match(p){
    if (state.st !== 'ALL' && p.s !== state.st) return false;
    if (state.fam === 'vercel' && p.doms.length !== 0) return false;
    if (state.fam !== 'ALL' && state.fam !== 'vercel' && famsOf(p).indexOf(state.fam) === -1) return false;
    if (state.q){
      var q = state.q.toLowerCase(), hay = p.n.toLowerCase();
      var hit = hay.indexOf(q) !== -1 || p.doms.some(function(d){ return d.h.toLowerCase().indexOf(q) !== -1; });
      if (!hit) return false;
    }
    return true;
  }

  var field = document.getElementById('field');
  var cells = DATA.map(function(p, i){
    var w = document.createElement('div'); w.className = 'cellwrap';
    var b = document.createElement('button'); b.className = 'cell'; b.dataset.s = p.s;
    b.setAttribute('aria-label', p.n + ', ' + (p.s === 'NONE' ? 'no production deployment' : p.s + ', ' + p.d));
    b.innerHTML = '<span class="dt"></span><span class="nm"></span><span class="st"></span>';
    b.querySelector('.nm').textContent = p.n;
    b.querySelector('.st').textContent = p.s === 'NONE' ? 'NO PROD' : p.s;
    b.addEventListener('click', function(){ select(i, true); });
    w.appendChild(b); field.appendChild(w);
    return w;
  });
  var empty = document.createElement('div'); empty.className = 'empty';
  empty.textContent = 'No cells match. Loosen a filter.'; empty.style.display = 'none';
  field.appendChild(empty);

  function chipRow(el, values, labels, key){
    values.forEach(function(v){
      var c = document.createElement('button'); c.className = 'chip'; c.dataset.v = v;
      c.setAttribute('aria-pressed', state[key] === v ? 'true' : 'false');
      var n = v === 'ALL' ? DATA.length
        : key === 'fam' ? DATA.filter(function(p){ return v === 'vercel' ? p.doms.length === 0 : famsOf(p).indexOf(v) !== -1; }).length
        : DATA.filter(function(p){ return p.s === v; }).length;
      c.innerHTML = labels[v] + ' <span class="n">' + n + '</span>';
      c.addEventListener('click', function(){ state[key] = v; syncHash(); render(); });
      el.appendChild(c);
    });
  }
  chipRow(document.getElementById('famchips'), FAMS, FAMLABEL, 'fam');
  chipRow(document.getElementById('stchips'), STS, STLABEL, 'st');

  function paintChips(){
    document.querySelectorAll('#famchips .chip').forEach(function(c){ c.setAttribute('aria-pressed', c.dataset.v === state.fam ? 'true' : 'false'); });
    document.querySelectorAll('#stchips .chip').forEach(function(c){ c.setAttribute('aria-pressed', c.dataset.v === state.st ? 'true' : 'false'); });
  }

  function render(){
    var vis = 0, tally = {READY:0, ERROR:0, BLOCKED:0, NONE:0}, doms = 0;
    DATA.forEach(function(p, i){
      var m = match(p);
      cells[i].style.display = m ? '' : 'none';
      if (m){ vis++; tally[p.s]++; doms += p.doms.length; }
    });
    empty.style.display = vis ? 'none' : '';
    document.getElementById('counts').innerHTML =
      '<span><span class="k">SHOWING</span> <span class="v gold">' + vis + '</span> <span class="k">/ ' + DATA.length + ' PROJECTS</span></span>' +
      '<span><span class="k">READY</span> <span class="v ready">' + tally.READY + '</span></span>' +
      '<span><span class="k">ERROR</span> <span class="v error">' + tally.ERROR + '</span></span>' +
      '<span><span class="k">BLOCKED</span> <span class="v blocked">' + tally.BLOCKED + '</span></span>' +
      '<span><span class="k">NO PRODUCTION</span> <span class="v">' + tally.NONE + '</span></span>' +
      '<span><span class="k">CUSTOM DOMAINS IN VIEW</span> <span class="v">' + doms + '</span></span>';
    paintChips();
  }

  var panel = document.getElementById('panel');
  function select(i, focusPanel){
    state.sel = i;
    cells.forEach(function(w, j){ w.classList.toggle('sel', j === i); });
    var p = DATA[i];
    var fams = famsOf(p);
    var html = '<h2>' + p.n + '</h2>' +
      '<p class="row"><span class="k">LATEST PRODUCTION</span>' +
      '<span class="stchip ' + p.s + '">' + (p.s === 'NONE' ? 'NO PRODUCTION DEPLOYMENT' : p.s + ' · ' + p.d) + '</span></p>' +
      '<p class="row"><span class="k">DOMAIN FAMILY</span>' +
      (p.doms.length ? fams.join(' · ') : 'vercel.app only') + '</p>' +
      '<p class="row"><span class="k">CUSTOM DOMAINS · ' + p.doms.length + '</span></p>';
    if (p.doms.length){
      html += '<ul class="doms">' + p.doms.map(function(d){
        return '<li><span>' + d.h + '</span><span class="ftag ' + d.f + '">' + d.f.toUpperCase() + '</span></li>';
      }).join('') + '</ul>';
    } else {
      html += '<p class="hint">No custom domains. This project lives on its *.vercel.app address only.</p>';
    }
    panel.innerHTML = html;
  }
  function clearSel(){
    state.sel = null;
    cells.forEach(function(w){ w.classList.remove('sel'); });
    panel.innerHTML = '<h2>Open a cell</h2><p class="hint">Select any hex in the field to read its domains and its latest production state. ' +
      DATA.length + ' projects, ' + DATA.reduce(function(a,p){ return a + p.doms.length; }, 0) + ' custom domains, counted from the census table itself.</p>';
  }

  var q = document.getElementById('q');
  q.addEventListener('input', function(){ state.q = q.value.trim(); syncHash(); render(); });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') clearSel(); });

  function syncHash(){
    var parts = [];
    if (state.fam !== 'ALL') parts.push('fam=' + state.fam);
    if (state.st !== 'ALL') parts.push('st=' + state.st);
    if (state.q) parts.push('q=' + encodeURIComponent(state.q));
    history.replaceState(null, '', parts.length ? '#' + parts.join('&') : location.pathname + location.search);
  }
  (function fromHash(){
    var h = location.hash.replace(/^#/, '');
    h.split('&').forEach(function(kv){
      var p = kv.split('='), k = p[0], v = decodeURIComponent(p[1] || '');
      if (k === 'fam' && FAMS.indexOf(v) !== -1) state.fam = v;
      if (k === 'st' && STS.indexOf(v) !== -1) state.st = v;
      if (k === 'q'){ state.q = v; q.value = v; }
    });
  })();

  clearSel();
  render();
})();
</script>
</body>
</html>
"""


def main():
    rows = parse()
    states = Counter(r['s'] for r in rows)
    total_doms = sum(len(r['doms']) for r in rows)
    fams = Counter(d['f'] for r in rows for d in r['doms'])
    print(f'rows={len(rows)} domains={total_doms} families={dict(fams)} states={dict(states)}')
    html = HTML.replace('__DATA__', json.dumps(rows, separators=(',', ':')))
    OUT.write_text(html)
    print(f'wrote {OUT} ({OUT.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
