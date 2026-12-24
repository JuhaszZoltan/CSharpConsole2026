// Oldaltörések: a PDF készítése előtt a böngészőben futó átalakítás (a build_pdf.js hívja).
// - A hosszú, két oldalra törhető kódblokkok (.summary: fejezetvégi összefoglaló, „Mit ír ki?”, kapott program)
//   sorait szakaszokba (span.seg) csomagolja: oldaltörés csak két szakasz közé eshet.
//   Egy szakasz egy összetartozó rész: néhány sornyi bekezdés, egy ciklus, egy elágazás, egy metódus.
// - A hosszú kimeneti minta ugyanígy szakaszokra oszlik: a csoportjai (üres sor, sorszámozott rész) között törhet.
// - A csak címkéből álló bekezdés („Működés:”) és a címsor utáni egysoros bekezdés megkapja a label-only osztályt,
//   hogy ne maradjon egyedül az oldal alján.
// A táblázatok szabályai (legalább három sor a törés mindkét oldalán) a notes.css-ben vannak.

// A kódsorokból szakaszhatárokat számol. Eredmény: [kezdet, vég) párok, amelyek hézag nélkül lefedik a sorokat.
// A határokat a behúzás adja: az azonos behúzású sorok egy szint utasításai, a mélyebben álló sorok a blokk belseje.
function segmentCode(lines, options) {
  const opt = options || {};
  const KEEP_PAR = opt.par || 14;      // ennél nem hosszabb bekezdés (üres sorok közötti rész) egyben marad
  const KEEP_BLOCK = opt.block || 30;  // ennél nem hosszabb blokk (fej, kapcsos zárójelek, belső) egyben marad
  const RUN = opt.run || 6;            // egysoros utasítások hosszú sorozata ekkora darabokban törhet
  const MIN = opt.min || 3;            // ennél rövidebb szakasz nem marad magában
  const n = lines.length;
  const text = lines.map(l => l.trim());
  const indent = lines.map((l, i) => text[i] === '' ? -1 : l.length - l.trimStart().length);
  const blank = i => indent[i] === -1;

  // Folytatósor: az előző sorral egy utasítást alkot, bár ugyanolyan mélyen áll.
  const continues = (i, from) => {
    const t = text[i];
    if (/^[{}\])]/.test(t) || t === '[' || t === '(') return true;
    if (/^(else|catch|finally)\b/.test(t)) return true;
    if (/^(\.|\?|:|\|\||&&|=>|\+ )/.test(t)) return true;
    if (/^while\s*\(.*\);$/.test(t)) {                 // a do–while záró sora
      let k = i - 1;
      while (k >= from && blank(k)) k--;
      if (k >= from && text[k].startsWith('}') && indent[k] === indent[i]) return true;
    }
    return false;
  };
  // Vezetősor: megjegyzés vagy attribútum, amely a következő utasításhoz tartozik.
  const leads = i => /^\/\//.test(text[i]) || /^\[[^\]]*\]$/.test(text[i]);
  // Típus (osztály, struktúra, interfész, rekord, felsorolás, névtér) feje: a típus a tagjai között törhet,
  // ezért nála a bekezdés határa számít; a ciklus, az elágazás és a metódus a blokk határáig marad egyben.
  const typeHead = /^((public|internal|private|protected|static|abstract|sealed|partial|readonly|file)\s+)*(class|struct|interface|record|enum|namespace)\b/;
  const limitOf = (a, b) => {
    for (let i = a; i < b; i++) {
      if (blank(i) || leads(i)) continue;
      return typeHead.test(text[i]) ? KEEP_PAR : KEEP_BLOCK;
    }
    return KEEP_BLOCK;
  };
  // a tartalom vége: a záró üres sorok nélkül
  const contentEnd = (a, b) => { let e = b; while (e > a && blank(e - 1)) e--; return e; };
  const size = (a, b) => contentEnd(a, b) - a;

  // Az [a, b) rész egységei az alapbehúzás szintjén: [kezdet, vég) párok, a záró üres sorok az egység végén.
  const unitsOf = (a, b) => {
    let base = Infinity;
    for (let i = a; i < b; i++) if (!blank(i) && indent[i] < base) base = indent[i];
    const starts = [];
    for (let i = a; i < b; i++) {
      if (blank(i) || indent[i] !== base || continues(i, a)) continue;
      // a vezetősor után közvetlenül (üres sor nélkül) kezdődő egység a vezetősorral együtt egy egység
      const prev = starts.length ? starts[starts.length - 1] : -1;
      if (prev !== -1) {
        let onlyLeads = true;
        for (let k = prev; k < i; k++) if (blank(k) || !leads(k) || indent[k] !== base) { onlyLeads = false; break; }
        if (onlyLeads) continue;
      }
      starts.push(i);
    }
    if (starts.length === 0 || starts[0] !== a) starts.unshift(a);
    const uniq = [...new Set(starts)];
    return { base, units: uniq.map((s, k) => [s, k + 1 < uniq.length ? uniq[k + 1] : b]) };
  };

  // Egy hosszú egység felbontása: a fej az első, a záró sor az utolsó belső szakaszhoz tapad.
  const splitUnit = (a, b, base) => {
    if (size(a, b) <= limitOf(a, b)) return [[a, b]];
    const out = [];
    let i = a;
    while (i < b) {
      let j = i;
      while (j < b && !blank(j) && indent[j] === base) j++;       // szerkezeti sorok: fej, {, else
      let k = j;
      while (k < b && (blank(k) || indent[k] !== base)) k++;      // a belső
      if (k === j) {                                              // nincs belső: a sorok az előző szakaszhoz mennek
        if (out.length) out[out.length - 1][1] = j; else out.push([i, j]);
        i = j;
        continue;
      }
      let c = k;
      while (c < b && !blank(c) && indent[c] === base && /^[}\])]/.test(text[c])) c++;   // záró sor(ok)
      while (c < b && blank(c)) c++;
      const inner = contentEnd(j, k) > j ? split(j, k) : [[j, k]];
      inner[0][0] = i;
      inner[inner.length - 1][1] = c;
      out.push(...inner);
      i = c;
    }
    return out;
  };

  // Az [a, b) rész szakaszai.
  function split(a, b) {
    const { base, units } = unitsOf(a, b);
    // bekezdések: az üres sorral záruló egység bekezdést zár
    const paragraphs = [];
    let current = [];
    for (const u of units) {
      current.push(u);
      if (blank(u[1] - 1)) { paragraphs.push(current); current = []; }
    }
    if (current.length) paragraphs.push(current);
    const out = [];
    for (const par of paragraphs) {
      const pa = par[0][0], pb = par[par.length - 1][1];
      if (size(pa, pb) <= KEEP_PAR) { out.push([pa, pb]); continue; }
      if (par.length === 1) { out.push(...splitUnit(pa, pb, base)); continue; }
      // csoportok: egysoros utasítások sorozata, illetve egy-egy blokk
      const groups = [];
      for (const u of par) {
        const single = size(u[0], u[1]) === 1;
        const last = groups[groups.length - 1];
        if (single && last && last.run) last.range[1] = u[1];
        else groups.push({ run: single, range: [u[0], u[1]] });
      }
      // a blokk előtti rövid sorozat (például a gyűjtőváltozó a ciklus előtt) a blokkhoz tartozik,
      // a blokk utáni egy-két sor is
      for (let g = 0; g < groups.length; g++) {
        const cur = groups[g], next = groups[g + 1];
        if (cur.run && next && !next.run && size(...cur.range) <= 3
            && size(cur.range[0], next.range[1]) <= KEEP_BLOCK) {
          next.range[0] = cur.range[0]; next.lead = size(...cur.range);
          groups.splice(g, 1); g--;
        }
      }
      for (let g = 1; g < groups.length; g++) {
        const cur = groups[g], prev = groups[g - 1];
        if (cur.run && !prev.run && size(...cur.range) <= 2 && size(prev.range[0], cur.range[1]) <= KEEP_BLOCK + 2) {
          prev.range[1] = cur.range[1];
          groups.splice(g, 1); g--;
        }
      }
      for (const g of groups) {
        const [ga, gb] = g.range;
        if (g.run) {
          if (size(ga, gb) <= KEEP_PAR) { out.push([ga, gb]); continue; }
          for (let s = ga; s < gb; s += RUN) out.push([s, Math.min(s + RUN, gb)]);
        } else if (size(ga, gb) <= limitOf(ga + (g.lead || 0), gb)) {
          out.push([ga, gb]);
        } else {
          // a blokk elé tapasztott sorok az első szakaszához kerülnek
          const lead = g.lead || 0;
          const parts = splitUnit(ga + lead, gb, base);
          parts[0][0] = ga;
          out.push(...parts);
        }
      }
    }
    return out;
  }

  if (n === 0) return [];
  let segs = split(0, n);
  // a túl rövid szakasz a szomszédjához kerül: bekezdésen belül az előzőhöz, különben a következőhöz
  for (let k = 0; k < segs.length && segs.length > 1; k++) {
    const [a, b] = segs[k];
    if (size(a, b) >= MIN) continue;
    const prevOk = k > 0 && !blank(segs[k - 1][1] - 1);
    if (prevOk || k === segs.length - 1) { segs[k - 1][1] = b; segs.splice(k, 1); k -= 2; if (k < -1) k = -1; }
    else { segs[k + 1][0] = a; segs.splice(k, 1); k--; }
  }
  return segs;
}

// A hosszú kimeneti minta szakaszhatárai: üres sor után, sorszámmal kezdődő sornál („2. Színpadok:”),
// illetve a csoport címsoránál (behúzás nélküli, kettőspontra végződő sor).
// Eredmény: a szakaszok kezdősorai (a 0 nélkül); üres, ha a minta egyben marad.
function outputBounds(lines, options) {
  const opt = options || {};
  const LONG = opt.long || 20, MIN = opt.min || 4;
  if (lines.length < LONG) return [];
  const starts = [0];
  for (let i = 1; i < lines.length; i++) {
    if (lines[i].trim() === '') continue;
    const heading = /^\S.*:$/.test(lines[i]) && !/^\S.*:$/.test(lines[i - 1]);   // behúzás nélküli, kettőspontra végződő sor
    if (lines[i - 1].trim() === '' || /^\d+\. \S/.test(lines[i]) || heading) starts.push(i);
  }
  // a túl rövid szakasz az előzőhöz kerül (az első a következőhöz)
  const kept = [0];
  for (let k = 1; k < starts.length; k++) {
    const end = k + 1 < starts.length ? starts[k + 1] : lines.length;
    if (starts[k] - kept[kept.length - 1] < MIN) continue;           // az előző még rövid: nem kezdünk újat
    if (end - starts[k] < MIN && k + 1 === starts.length) continue;  // az utolsó túl rövid lenne
    kept.push(starts[k]);
  }
  return kept.slice(1);
}

// A böngészőben fut. A segment és a bounds paraméter a fenti két függvény.
function applyPageBreaks(segment, bounds) {
  const report = { codeBlocks: 0, segments: 0, outputs: 0, heightChanged: [], labels: 0 };
  // Egy sor magassága a blokkban. A sorok távolsága a pre betűméretéből adódik; a szakasz saját blokk,
  // ezért képpontban megkapja ugyanezt, különben a szakaszolt blokk sűrűbb lenne a többinél.
  const pitchOf = (pre, lineCount) => {
    const cs = getComputedStyle(pre);
    return (pre.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom)) / lineCount;
  };
  // 1. szakaszok a törhető kódblokkokban
  for (const pre of document.querySelectorAll('.summary pre.sourceCode')) {
    if (pre.closest('li, blockquote, table')) continue;            // ezek maguk sem törnek
    const code = pre.querySelector(':scope > code');
    if (!code) continue;
    const lineSpans = [...code.children].filter(s => /^cb\d+-\d+$/.test(s.id));
    if (lineSpans.length < 2 || lineSpans.length !== code.children.length) continue;
    const segs = segment(lineSpans.map(s => s.textContent));
    report.codeBlocks++;
    if (segs.length < 2) { pre.classList.add('whole'); continue; }
    const before = pre.getBoundingClientRect().height;
    const pitch = pitchOf(pre, lineSpans.length);
    const wrappers = segs.map(() => {
      const w = document.createElement('span');
      w.className = 'seg';
      if (pitch > 0) w.style.lineHeight = pitch + 'px';
      return w;
    });
    let line = -1, seg = 0;
    for (const node of [...code.childNodes]) {
      if (node.nodeType === 1 && /^cb\d+-\d+$/.test(node.id)) {
        line++;
        while (seg + 1 < segs.length && line >= segs[seg][1]) seg++;
      }
      wrappers[seg].append(node);
    }
    code.append(...wrappers);
    pre.classList.add('segmented');
    report.segments += segs.length;
    const after = pre.getBoundingClientRect().height;
    if (Math.abs(after - before) > 1) report.heightChanged.push([pre.parentElement.id || '?', before, after]);
  }
  // 2. hosszú kimeneti minta: a csoportjai között törhet
  for (const pre of document.querySelectorAll('pre:not(.sourceCode):not(.task-output)')) {
    if (pre.closest('li, blockquote, table')) continue;
    const code = pre.querySelector(':scope > code');
    if (!code) continue;
    const lines = code.textContent.replace(/\n$/, '').split('\n');
    const cut = bounds(lines);
    if (!cut.length) continue;
    const before = pre.getBoundingClientRect().height;
    const pitch = pitchOf(pre, lines.length);
    // a határok szövegbeli helye
    const offsets = [];
    let at = 0;
    lines.forEach((l, i) => { if (cut.includes(i)) offsets.push(at); at += l.length + 1; });
    // a kód közvetlen gyerekeinek szétvágása a határoknál; ami egy színes rész belsejébe esne, kimarad
    const groups = [[]];
    let pos = 0;
    for (let node of [...code.childNodes]) {
      let len = node.textContent.length;
      while (offsets.length && offsets[0] < pos + len) {
        const off = offsets[0] - pos;
        if (off === 0) { groups.push([]); offsets.shift(); continue; }
        if (node.nodeType !== 3) { offsets.shift(); continue; }
        const rest = node.splitText(off);
        groups[groups.length - 1].push(node);
        groups.push([]);
        pos += off; node = rest; len = node.textContent.length;
        offsets.shift();
      }
      groups[groups.length - 1].push(node);
      pos += len;
    }
    const filled = groups.filter(g => g.length);
    if (filled.length < 2) continue;
    for (const g of filled) {
      const w = document.createElement('span');
      w.className = 'seg';
      if (pitch > 0) w.style.lineHeight = pitch + 'px';
      w.append(...g);
      code.append(w);
    }
    pre.classList.add('segmented');
    report.outputs++;
    const after = pre.getBoundingClientRect().height;
    if (Math.abs(after - before) > 1) report.heightChanged.push(['kimenet: ' + lines[0].slice(0, 30), before, after]);
  }
  // 3. a címsor utáni egysoros bekezdés a következő blokkal marad
  for (const h of document.querySelectorAll('h2, h3')) {
    const p = h.nextElementSibling;
    if (!p || p.tagName !== 'P' || !p.nextElementSibling) continue;
    const lh = parseFloat(getComputedStyle(p).lineHeight) || 0;
    if (lh && p.getBoundingClientRect().height < lh * 1.6) p.classList.add('label-only');
  }
  // 4. címkesor: csak egy félkövér, kettőspontra végződő szövegből álló bekezdés
  for (const p of document.querySelectorAll('p')) {
    const s = p.firstElementChild;
    if (p.children.length === 1 && s.tagName === 'STRONG' && p.textContent.trim() === s.textContent.trim()
        && /:$/.test(p.textContent.trim())) {
      p.classList.add('label-only');
      report.labels++;
    }
  }
  return report;
}

// használat a build_pdf.js-ben: await run(page)
async function run(page) {
  return page.evaluate(`(${applyPageBreaks})(${segmentCode}, ${outputBounds})`);
}

module.exports = { segmentCode, outputBounds, applyPageBreaks, run };
