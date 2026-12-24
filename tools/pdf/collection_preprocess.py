"""A feladatgyűjtemény .md-jét PDF-hez készíti elő (build_collection.sh hívja).
- <!-- pdf-svg-begin: útvonal --> ... <!-- pdf-svg-end -->  → az egész régió helyett a megadott SVG-kép
  (a .md-ben szöveges drótváz marad, a PDF-ben ábra lesz)
- <!-- pdf-only ... -->  → a megjegyzés tartalma csak a PDF-ben jelenik meg
- <!-- pdf-page-break -->  → új oldal a PDF-ben (a .md-ben nem látszik)
- <!-- pdf-breakable -->  → a blokk (hosszú táblázat vagy doboz) oldalak között törhet; dobozban a cím utáni sorba kerül
- <!-- pdf-code-breakable -->  → a blokk kódlistája két oldalra törhet (hosszú fájllista a feladat szövegében)
- a "> **Háttér" kezdetű doboz (elméleti, történeti olvasnivaló) .aside jelölést kap: a PDF-ben eltérő háttérszínű
- <!-- színek: 1:1-11 cián; 2:32-37 sárga -->  közvetlenül egy ```text blokk előtt → a blokk a PDF-ben színes
  (sor:első-utolsó oszlop, 1-től számozva; a megjegyzést a színrögzítő írja a program tényleges futásából).
  Kézzel írható alak is van: <!-- szín: cián: 1. feladat|2. feladat; piros: Nincs ilyen vonat. -->
  (a felsorolt szövegek minden előfordulása színt kap). A megjegyzés végére írt [sötét] sötét hátteret ad.
  A .md-ben a blokk egyszínű marad.
- <!-- pdf-cover-begin --> ... <!-- pdf-cover-end -->  → fedőlap (::: {.cover}, külön oldalon)
- a "**Szint:**" vagy "**Megoldható:**" kezdetű sor (a kiegészítők feladatfeje) .meta jelölést kap
- a "| **Becsült idő** |" táblázatsort elhagyja: az időbecslés a tanárnak szól, a .md-ben marad, a diák-PDF-be nem kerül
- táblázatsorban a kódrészletbe írt függőleges vonal (a .md-ben `a \\| b`, a GitHub így kéri) a PDF-ben is
  visszaperjel nélkül jelenik meg
- az "## Összefoglalás", a "## Mit ír ki?" és a "## Kapott program" rész (a következő címsorig) .summary jelölést kap:
  a kódblokkjuk két oldalra törhet
- az első "# " sort (a dokumentum címe) elhagyja, mert a PDF-ben a címblokk váltja ki
- logikai blokkokra bont, és mindegyiket ::: {.keep} divbe teszi (CSS: break-inside: avoid),
  hogy táblázat, lista vagy összetartozó szöveg ne törjön két oldalra.
  Új blokk kezdődik: címsornál (#, ##, ###), "**Valami:**" kezdetű sornál, "> **" kezdetű dobozsornál,
  "---" elválasztónál. A címsor a következő blokkal együtt marad, és ez a blokk (.head)
  nem maradhat az oldal alján a következő blokk nélkül (CSS: break-after: avoid).
Használat: python3 collection_preprocess.py <be.md> <ki.md>"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
s = re.sub(r'\A# .*\n', '', s)
s = re.sub(r'(?m)^\| \*\*Becsült idő\*\* \|.*\n', '', s)

def _pipe_code(m):
    """Táblázatsor kódrészlete, amelyben függőleges vonal áll: <code> elem lesz belőle, a jelek karakterkóddal
    (a pandoc a kódrészletben a visszaperjelet is kiírná)."""
    if '\\|' not in m.group(1):
        return m.group(0)
    inner = m.group(1).replace('\\|', '|')
    return '<code>' + ''.join(c if c.isalnum() or c == ' ' else f'&#{ord(c)};' for c in inner) + '</code>'

def table_pipes(text):
    out, fenced = [], False
    for line in text.split('\n'):
        bare = line.lstrip('> ')
        if bare.startswith('```'):
            fenced = not fenced
        elif not fenced and bare.startswith('|') and '\\|' in line:
            line = re.sub(r'`([^`]*)`', _pipe_code, line)
        out.append(line)
    return '\n'.join(out)

s = table_pipes(s)
# a feladat fejsora (szint, pont, legkorábbi fejezet): .meta jelölést kap, hogy a CSS a leírással egy oldalon tartsa
s = re.sub(r'(?m)^(\*\*(?:Szint|Megoldható):\*\* .*)$', r'[\1]{.meta}', s)
s, n = re.subn(r'<!-- pdf-svg-begin: (\S+) -->.*?<!-- pdf-svg-end -->', r'![UI-vázlat](\1)', s, flags=re.S)
s = re.sub(r'<!-- pdf-only\n(.*?)\n-->', r'\1', s, flags=re.S)
# --- színes kimeneti minták -------------------------------------------------------------------------------------
COLORS = {"zöld": "green", "piros": "red", "sárga": "yellow", "cián": "cyan", "szürke": "gray", "kék": "blue", "lila": "magenta"}
TASK_START = re.compile(r"^(\s*\d+\. feladat:)")

def _line_html(text, colors, a=0, b=None):
    """A text[a:b] szakasz HTML-ben; colors: oszloponként a szín neve vagy None."""
    import html
    b = len(text) if b is None else b
    out, x = [], a
    while x < b:
        c = colors[x] if x < len(colors) else None
        e = x
        while e + 1 < b and (colors[e + 1] if e + 1 < len(colors) else None) == c:
            e += 1
        piece = html.escape(text[x:e + 1], quote=False)
        out.append(f'<span class="c-{c}">{piece}</span>' if c else piece)
        x = e + 1
    return "".join(out)

def _con_block(lines, colors, dark):
    """lines: a blokk sorai; colors: soronként oszloplista. A „N. feladat:” kezdetű sorok szerint feladatonként
    külön blokk készül (ugyanaz, amit a build_pdf.js az egyszínű mintákkal tesz), hogy oldaltörés csak két feladat közé essen."""
    starts = [i for i, l in enumerate(lines) if TASK_START.match(l)]
    cls = "con" + (" dark" if dark else "")
    if len(starts) < 2:
        body = "\n".join(_line_html(l, c) for l, c in zip(lines, colors))
        return f'<pre class="{cls}"><code>{body}</code></pre>'
    groups = []
    for i, l in enumerate(lines):
        if TASK_START.match(l) or not groups:
            groups.append([])
        groups[-1].append(i)
    parts = []
    for g in groups:
        first = g[0]
        m = TASK_START.match(lines[first])
        rows = []
        if m:
            n = len(m.group(1))
            rows.append("<b>" + _line_html(lines[first], colors[first], 0, n) + "</b>" + _line_html(lines[first], colors[first], n))
        else:
            rows.append(_line_html(lines[first], colors[first]))
        rows += [_line_html(lines[i], colors[i]) for i in g[1:]]
        parts.append('<span class="task-out">' + "\n".join(rows) + "</span>")
    return f'<pre class="{cls} task-output"><code>{"".join(parts)}</code></pre>'

def color_samples(text):
    src_lines = text.split("\n")
    out, i = [], 0
    head = re.compile(r"^((?:> ?)*)<!-- (színek|szín): (.*?)( \[sötét\])? -->$")
    while i < len(src_lines):
        m = head.match(src_lines[i])
        if not m or i + 1 >= len(src_lines) or src_lines[i + 1] != m.group(1) + "```text":
            out.append(src_lines[i]); i += 1
            continue
        prefix, kind, spec, dark = m.group(1), m.group(2), m.group(3), bool(m.group(4))
        j = i + 2
        body = []
        while j < len(src_lines) and src_lines[j] != prefix + "```":
            body.append(src_lines[j][len(prefix):] if src_lines[j].startswith(prefix) else src_lines[j].lstrip("> "))
            j += 1
        colors = [[None] * len(l) for l in body]
        if kind == "színek":
            for part in filter(None, (p.strip() for p in spec.split(";"))):
                pm = re.match(r"^(\d+):(\d+)-(\d+) (\S+)$", part)
                if not pm or pm.group(4) not in COLORS:
                    sys.exit(f"hibás színmegjegyzés a(z) {i + 1}. sorban: {part!r}")
                y, a, b, name = int(pm.group(1)), int(pm.group(2)), int(pm.group(3)), COLORS[pm.group(4)]
                if not (1 <= y <= len(body)) or not (1 <= a <= b <= len(body[y - 1])):
                    sys.exit(f"a színmegjegyzés kilóg a blokkból a(z) {i + 1}. sorban: {part!r}")
                for x in range(a - 1, b):
                    colors[y - 1][x] = name
        else:
            rules = []
            for part in spec.split(";"):
                name, _, words = part.partition(":")
                if name.strip() not in COLORS:
                    sys.exit(f"ismeretlen szín a(z) {i + 1}. sorban: {name.strip()!r}")
                rules += [(w.strip(), COLORS[name.strip()]) for w in words.split("|") if w.strip()]
            rules.sort(key=lambda r: len(r[0]), reverse=True)
            for y, l in enumerate(body):
                for w, name in rules:
                    at = l.find(w)
                    while at != -1:
                        if all(c is None for c in colors[y][at:at + len(w)]):
                            colors[y][at:at + len(w)] = [name] * len(w)
                        at = l.find(w, at + len(w))
        block = _con_block(body, colors, dark)
        out.append(prefix + "```{=html}")
        out += [prefix + l for l in block.split("\n")]
        out.append(prefix + "```")
        i = j + 1
    return "\n".join(out)

s = color_samples(s)
PAGE_BREAK = '<div class="page-break"></div>'
s = s.replace('<!-- pdf-page-break -->', PAGE_BREAK)
s = s.replace('<!-- pdf-cover-begin -->', '::: {.cover}').replace('<!-- pdf-cover-end -->', ':::')

def keep_blocks(text):
    lines = text.split("\n")
    chunks, cur, fence = [], [], False
    def is_start(line):
        return (re.match(r"#{1,3} ", line) or re.match(r"\*\*[^*]+:\*\*", line)
                or line.startswith("> **") or line.strip() in ("---", PAGE_BREAK))
    def only_headings(c):
        return all(l.strip() == "" or l.startswith("#") for l in c)
    for line in lines:
        if line.lstrip("> ").startswith("```"):
            fence = not fence
        if not fence and is_start(line) and cur and not (only_headings(cur) and not line.startswith("#") and line.strip() != "---"):
            chunks.append(cur); cur = []
        cur.append(line)
    if cur: chunks.append(cur)
    out = []
    in_summary = False
    for c in chunks:
        body = "\n".join(c).strip("\n")
        if not body: continue
        aside = " .aside" if re.match(r"> \*\*Háttér\b", body) else ""      # háttérdoboz: eltérő háttérszín
        # az összefoglaló és a kódolvasás a következő címsorig tart: a közbeeső doboz után álló kód is törhet
        if body.startswith("#") or body.strip() == PAGE_BREAK:
            in_summary = body.startswith(("## Összefoglalás", "## Mit ír ki?", "## Kapott program"))
        if body.strip() in ("---", PAGE_BREAK) or body.startswith("# ") or body.startswith("::: {.cover}"):
            out.append(body)          # elválasztó, oldaltörés és fejezetcím (új oldal) blokk nélkül
        elif "<!-- pdf-breakable -->" in body:
            # hosszú, táblázatos referencia-blokk: a táblázat sorai között törhet (a fejléc ismétlődik)
            # a jelző dobozban (idézetblokkban) is állhat: ilyenkor a doboz törhet a belső blokkjai között
            out.append("::: {.flow" + aside + "}\n" + re.sub(r"(?m)^(?:> ?)*<!-- pdf-breakable -->\n", "", body) + "\n:::")
        elif "<!-- pdf-code-breakable -->" in body:
            # hosszú kódlista a feladat szövegében: a blokk kódja két oldalra törhet (notes.css, .summary)
            out.append("::: {.keep .summary}\n" + re.sub(r"(?m)^<!-- pdf-code-breakable -->\n\n?", "", body) + "\n:::")
        elif in_summary and not aside:
            # fejezetvégi összefoglaló, kódolvasás, kapott program: a kódblokkjuk törhet (notes.css, .summary)
            out.append("::: {.keep .summary}\n" + body + "\n:::")
        else:
            out.append("::: {.keep" + aside + "}\n" + body + "\n:::")
    # a fejezetcím úgyis új oldalon kezdődik: az előtte álló oldaltörés üres oldalt adna, az elválasztó pedig
    # csak zavarná a tördelést
    out = [b for i, b in enumerate(out)
           if not (b.strip() in ("---", PAGE_BREAK) and i + 1 < len(out) and out[i + 1].startswith("# "))]
    # címsoros blokk (.head): ne maradjon egyedül az oldal alján, ha utána még tartalmi blokk jön
    for i in range(len(out) - 1):
        # csak rövid feladatfej (## cím + Cél): hosszú blokknál a tiltás a következő blokk belsejébe tolná a törést
        # kódblokkot tartalmazó blokk nem fej: a tiltás a következő blokkal együtt új oldalra vinné
        if (out[i].startswith("::: {.keep}\n## ") and len(out[i]) < 700 and "```" not in out[i]
                and out[i + 1].startswith("::: {.keep")):
            out[i] = out[i].replace("::: {.keep}", "::: {.keep .head}", 1)
    return "\n\n".join(out) + "\n"

s = keep_blocks(s)
# képernyőképek (img/shot-NN-….jpg): osztályt kapnak, mert a beágyazott képnek a PDF-ben már nincs fájlneve,
# amelyre a stíluslap hivatkozhatna (méretek: notes.css)
s = re.sub(r"(\]\(img/shot-(\d+)-[^)\s]*\))", r"\1{.shot .shot-\2}", s)
open(dst, "w", encoding="utf-8").write(s)
print(f"{n} ábra cserélve", file=sys.stderr)
