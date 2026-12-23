"""Sorrend-ellenőrzés: eszköz csak a tanítása után; zárt forma egy megadott feladatig.

  python3 check_order.py <jegyzet.md> [--closed-until 7.7] [--sol <megoldások mappája>] [--all]

1. ESZKÖZ A TANÍTÁSA UTÁN. A jegyzet a dobozokban tanít („Új elem”, „Jó tudni”, „Kapaszkodó”: > kezdetű sorok).
   Minden figyelt nyelvi elemre megkeresi az első dobozbeli kódot és az első dobozon kívüli kódot.
   Hiba, ha a dobozon kívüli használat korábbi feladatban van, mint az első doboz, vagy ha doboz egyáltalán nincs.
   (Ugyanazon a feladaton belül a sorrend nem számít: a feladat a saját dobozával együtt egység.)
2. A MEGOLDÁSOK (--sol): a chNN/tNNM mappa a N.M feladat megoldása, a chNN/eNN, gNN, qNN, sNN a fejezet zárásáé.
   Hiba, ha a megoldás olyan elemet használ, amelyet a jegyzet csak később tanít.
3. ZÁRT FORMA (--closed-until N.M): a megadott feladat előtt (az nem számít bele) a kódokban nem lehet
   ciklusból kilépő break, continue, goto, ciklus belsejéből vagy feltételből korán visszatérő return, while (true).
--all: a rendben lévő elemeket is kiírja (hol tanítja a jegyzet)."""
import glob, os, re, sys
from notes_model import Notes

L = lambda name: (name, r"(?<!Math)\." + name + r"\s*\(")          # LINQ- és egyéb metódushívás (a Math.Max nem LINQ)
FEATURES = [
    # vezérlés
    ("if", r"\bif\s*\("), ("else", r"\belse\b"), ("switch utasítás", r"\bswitch\s*\("), ("switch kifejezés", r"\w\)?\s+switch\s*(?:\{|$)"),
    ("while", r"\bwhile\s*\("), ("do–while", r"\bdo\s*(?:\{|$)"), ("for", r"\bfor\s*\("), ("foreach", r"\bforeach\s*\("),
    ("feltételes operátor ?:", r"\s\?\s[^:;]+\s:\s"), ("goto", r"\bgoto\b"),
    # típusok, deklaráció
    ("const", r"\bconst\b"), ("var", r"\bvar\s+\w+\s*="), ("double", r"\bdouble\b"), ("decimal", r"\bdecimal\b"), ("bool", r"\bbool\b"),
    ("char", r"\bchar\b"), ("long", r"\blong\b"), ("tömb", r"\w\[\]\s+\w+"), ("kétdimenziós tömb", r"\[,\]"), ("List<T>", r"\bList<"),
    ("Dictionary", r"\bDictionary<"), ("HashSet", r"\bHashSet<"), ("Stack", r"\bStack<"), ("Queue", r"\bQueue<"),
    ("LinkedList", r"\bLinkedList<"), ("tuple", r"\(\s*(?:int|string|double|bool)\s+\w+,\s*(?:int|string|double|bool)\s+\w+\s*\)"),
    ("gyűjteménykifejezés []", r"=\s*\[[^\]]*\]\s*;"), ("szétterítés ..", r"\[\s*\.\.\s*\w"), ("new()", r"=\s*new\s*\("),
    ("null", r"\bnull\b"), ("is / is not", r"\bis\s+(?:not\s+)?(?:null|[A-Z]\w*)"), ("as", r"\)\s*as\s+[A-Z]|\w\s+as\s+[A-Z]\w*\s*;"),
    ("?? / ?.", r"\?\?|\?\."), ("nameof", r"\bnameof\s*\("),
    # metódus
    ("saját metódus (static)", r"^\s*static\s+[\w<>\[\]]+\s+\w+\s*\("), ("out paraméter", r"\bout\s+(?:int|double|var|string|\w+)\b"),
    ("ref paraméter", r"\bref\s+\w"), ("params", r"\bparams\b"), ("kifejezéstörzs =>", r"\)\s*=>\s*[^{]"), ("lambda", r"[(,]\s*\(?\w+(?:,\s*\w+)?\)?\s*=>"),
    ("Func / Action", r"\b(?:Func|Action)<"), ("args", r"\bargs\b"),
    # osztály
    ("class", r"\bclass\s+\w+"), ("struct", r"\bstruct\s+\w+"), ("record", r"\brecord\s+\w+"), ("enum", r"\benum\s+\w+"),
    ("interface", r"\binterface\s+\w+"), ("tulajdonság { get; set; }", r"\{\s*get;\s*set;\s*\}"), ("csak olvasható { get; }", r"\{\s*get;\s*\}"),
    ("private set", r"private\s+set;"), ("init", r"\binit;"), ("private mező", r"^\s*private\s+(?:readonly\s+)?[\w<>\[\]]+\s+\w+\s*(?:=|;)"),
    ("readonly", r"\breadonly\b"), ("this", r"\bthis\b"), ("base", r"\bbase\b"), ("static tag osztályban", r"\bpublic\s+static\b"),
    ("static class", r"\bstatic\s+class\b"), ("abstract", r"\babstract\b"), ("virtual", r"\bvirtual\b"), ("override", r"\boverride\b"),
    ("protected", r"\bprotected\b"), ("öröklés (class A : B)", r"\bclass\s+\w+\s*:\s*\w"), ("namespace", r"\bnamespace\b"),
    ("IComparable", r"\bIComparable\b"), ("operator", r"\boperator\b"),
    # kivétel
    ("try", r"\btry\b"), ("catch", r"\bcatch\b"), ("finally", r"\bfinally\b"), ("throw", r"\bthrow\b"), ("using deklaráció", r"\busing\s+(?:var|Stream\w+|\w+)\s+\w+\s*="),
    # beépített osztályok
    ("TryParse", r"\.TryParse\s*\("), ("Parse", r"\b(?:int|double|decimal|long)\.Parse\s*\("), ("Convert", r"\bConvert\.\w+"), ("Math", r"\bMath\.\w+"),
    ("Random", r"\bRandom\b"), ("DateTime", r"\bDateTime\b"), ("TimeSpan", r"\bTimeSpan\b"), ("DateOnly", r"\bDateOnly\b"), ("TimeOnly", r"\bTimeOnly\b"),
    ("DayOfWeek", r"\bDayOfWeek\b"), ("StreamReader", r"\bStreamReader\b"), ("StreamWriter", r"\bStreamWriter\b"),
    ("File.ReadAllLines", r"\bFile\.ReadAllLines"), ("File.Write…", r"\bFile\.(?:WriteAllLines|WriteAllText|AppendAllText)"), ("File.Exists", r"\bFile\.Exists"),
    ("Encoding", r"\bEncoding\."), ("CultureInfo", r"\bCultureInfo\b"), ("StringBuilder", r"\bStringBuilder\b"), ("Stopwatch", r"\bStopwatch\b"),
    ("Thread.Sleep", r"\bThread\.Sleep"), ("JsonSerializer", r"\bJsonSerializer\b"), ("Regex", r"\bRegex\b"), ("Enum.", r"\bEnum\.\w+"),
    ("Environment", r"\bEnvironment\.\w+"), ("string.Join", r"\bstring\.Join"), ("char.Is…", r"\bchar\.Is\w+"),
    L("Split"), L("Trim"), L("Substring"), L("IndexOf"), L("StartsWith"), L("EndsWith"), L("ToUpper"), L("ToLower"), L("Replace"),
    L("PadLeft"), L("PadRight"), L("Add"), L("AddRange"), L("Insert"), L("RemoveAt"), L("Remove"), L("Sort"), L("BinarySearch"), L("Reverse"),
    L("ContainsKey"), L("TryGetValue"), ("Array.", r"\bArray\.\w+"),
    ("formázás {x:N0}", r"\{[^{}]+:[NFCDPX]\d?\}"), ("igazítás {x,8}", r"\{[^{}:]+,\s*-?\d+(?::[^}]*)?\}"), ("dátumformátum", r"\{[^{}]+:[^{}]*(?:yyyy|HH|mm|dd)[^{}]*\}"),
    # konzol
    ("Console.ReadKey", r"\bConsole\.ReadKey"), ("ForegroundColor", r"\bConsole\.ForegroundColor"), ("BackgroundColor", r"\bConsole\.BackgroundColor"),
    ("Console.Clear", r"\bConsole\.Clear"), ("SetCursorPosition", r"\bConsole\.SetCursorPosition"), ("OutputEncoding", r"\bConsole\.OutputEncoding"),
    # LINQ
    L("Where"), L("Select"), L("SelectMany"), L("OrderBy"), L("OrderByDescending"), L("ThenBy"), L("ThenByDescending"), L("GroupBy"),
    L("Sum"), L("Count"), L("Average"), L("Max"), L("Min"), L("MaxBy"), L("MinBy"), L("Any"), L("All"), L("First"), L("FirstOrDefault"),
    L("Last"), L("LastOrDefault"), L("Single"), L("SingleOrDefault"), L("Take"), L("Skip"), L("TakeWhile"), L("SkipWhile"), L("Distinct"),
    L("ToList"), L("ToArray"), L("ToDictionary"), L("ToLookup"), L("ToHashSet"), L("Zip"), L("Union"), L("Intersect"), L("Except"),
    L("Aggregate"), L("Chunk"), L("Contains"), L("FindIndex"), L("Find"), L("Exists"),
    # teszt
    ("[Fact]", r"\[Fact\]"), ("[Theory]", r"\[Theory\]"), ("Assert", r"\bAssert\.\w+"),
]
# a dobozok sorközi kódjában (`Trim()`, `s.Trim()`) a metódus neve elég
INLINE = {n: re.compile(r"(?<![\w.])(?<!Math\.)" + n + r"\b") for n, r in FEATURES if r.startswith(r"(?<!Math)\.")}
FEATURES = [(n, re.compile(r, re.M)) for n, r in FEATURES]


HARNESS = "// tanári ellenőrző"        # az így jelölt fájl nem diákmegoldás (a kimenetet vizsgáló segédprogram): kimarad


def task_of(ch, proj):
    """A megoldásmappa nevéből a feladat: ch02/t22 és ch02/t28x -> (2, 2), (2, 8); ch14/t142 -> (14, 2); más -> None."""
    m = re.match(r"t(\d+?)(\d)[a-z]*$", proj)
    if m and int(m.group(1)) == ch:
        return (ch, int(m.group(2)))
    return None


def strip(code):
    """Megjegyzések és szövegek kivétele, hogy a szövegbe írt kulcsszó ne számítson."""
    code = re.sub(r"//.*", "", code)
    return re.sub(r'(\$?@?)"(?:\\.|[^"\\\n])*"', lambda m: m.group(1) + '""' if "{" not in m.group(0) else m.group(0), code)


def jumps(code):
    """Vissza: [(fajta, sor a blokkon belül)] a zárt formát megtörő utasításokra."""
    src = re.sub(r"//.*", "", code)
    src = re.sub(r'\$?@?"(?:\\.|[^"\\\n])*"', '""', src)
    found = []
    for m in re.finditer(r"\bwhile\s*\(\s*true\s*\)|\bfor\s*\(\s*;\s*;\s*\)", src):
        found.append(("végtelen ciklus", src.count("\n", 0, m.start())))
    for m in re.finditer(r"\bgoto\b", src):
        found.append(("goto", src.count("\n", 0, m.start())))
    tok = re.compile(r"\b(?:for|foreach|while|do|switch|break|continue|return)\b|=>|[{}();]")
    stack, pending, paren = [], None, 0
    method_returns = []            # a legkülső metódustörzsek return-sorai
    depth_marks = []               # a 'method' blokkok indexe a veremben
    prev = None
    for m in tok.finditer(src):
        t = m.group(0)
        line = src.count("\n", 0, m.start())
        if t == "(":
            paren += 1
        elif t == ")":
            paren -= 1
        elif t in ("for", "foreach", "while", "do"):
            # a do–while záró while-ja nem nyit blokkot
            if t == "while" and prev == "}" and stack_closed_do:
                pending = None
            else:
                pending = "loop"
        elif t == "switch":
            pending = "switch"
        elif t == "{":
            kind = pending or ("method" if prev == ")" and not any(s in ("loop", "switch", "method") for s in stack) else "other")
            stack.append(kind)
            if kind == "method":
                method_returns.append([])
            pending = None
        elif t == "}":
            closed = stack.pop() if stack else None
            stack_closed_do = closed == "loop"
            pending = None
        elif t == ";":
            if paren == 0:
                pending = None
        elif t == "break":
            for s in reversed(stack):
                if s == "switch":
                    break
                if s == "loop":
                    found.append(("break ciklusból", line))
                    break
            else:
                if pending == "loop":
                    found.append(("break ciklusból", line))
        elif t == "continue":
            found.append(("continue", line))
        elif t == "return":
            if "loop" in stack:
                found.append(("return ciklusból", line))
            elif "method" in stack and len(stack) - stack.index("method") > 1:
                found.append(("korai return (feltételből)", line))
        if t not in ("(", ")"):
            prev = t
        elif t == ")":
            prev = ")"
    return found


def main():
    args = sys.argv[1:]
    notes = Notes(args[0])
    show_all = "--all" in args
    closed_until = None
    if "--closed-until" in args:
        a, b = args[args.index("--closed-until") + 1].split(".")
        key = (int(a), int(b))
        # ha a feladat még nincs megírva, a fejezet végéig tart a zárt forma
        closed_until = notes.tasks[key].pos if key in notes.tasks else (int(a), 10 ** 6)
    sol = args[args.index("--sol") + 1] if "--sol" in args else None

    taught, used = {}, {}           # elem -> (pos, sor, Section)
    blocks = list(notes.code_blocks("csharp"))
    for start, lines, boxed, section in blocks:
        if section is None:
            continue
        code = strip("\n".join(lines))
        for name, rx in FEATURES:
            m = rx.search(code)
            if not m:
                continue
            line = start + code.count("\n", 0, m.start())
            target = taught if boxed else used
            if name not in target or section.pos < target[name][0]:
                target[name] = (section.pos, line, section)
    # a dobozok sorközi kódja (táblázatok, felsorolások) is tanítás
    for no in sorted(notes.in_box):
        if no in notes.in_code:
            continue
        section = notes.section_of.get(no)
        if section is None:
            continue
        for frag in re.findall(r"`([^`]+)`", notes.lines[no - 1]):
            for name, rx in FEATURES:
                if rx.search(frag) or (name in INLINE and INLINE[name].search(frag)) or (name in INLINE and re.search(r"\." + name + r"\b", frag) and "Math." + name not in frag):
                    if name not in taught or section.pos < taught[name][0]:
                        taught[name] = (section.pos, no, section)
    problems = 0
    print("== 1. Eszköz a tanítása után (a jegyzet kódjai) ==")
    for name, _ in FEATURES:
        t, u = taught.get(name), used.get(name)
        if t is None and u is None:
            continue
        if t is None:
            problems += 1
            print(f"  NINCS DOBOZBAN  {name:28} első használat: {u[2].label()} ({u[1]}. sor)")
        elif u is not None and u[0] < t[0] and not (u[2].index == 0 and u[2].chapter == t[2].chapter):
            problems += 1
            print(f"  ELŐBB HASZNÁLVA {name:28} használat: {u[2].label()} ({u[1]}. sor); doboz: {t[2].label()} ({t[1]}. sor)")
        elif show_all:
            print(f"  rendben         {name:28} doboz: {t[2].label()} ({t[1]}. sor)")
    print(f"  találat: {problems}")

    # a feladatszöveg sorközi kódja (lépések, továbbfejlesztések): említés a tanítás előtt = előre utalás vagy tényleges használat
    print("== 1/b. Szövegben említve a tanítása előtt (kézzel átnézendő: előre utalás vagy használat?) ==")
    early = 0
    for no, line in enumerate(notes.lines, 1):
        if no in notes.in_code or no in notes.in_box or line.startswith("#") or line.startswith("| **"):
            continue
        section = notes.section_of.get(no)
        if section is None:
            continue
        for frag in re.findall(r"`([^`]+)`", line):
            for name, rx in FEATURES:
                hit = rx.search(frag) or (name in INLINE and (INLINE[name].search(frag) or re.search(r"\." + name + r"\b", frag)) and "Math." + name not in frag)
                if not hit:
                    continue
                t = taught.get(name)
                if t is not None and t[0] > section.pos and not (section.index == 0 and section.chapter == t[2].chapter):
                    early += 1
                    print(f"  {section.label():30} {no}. sor: {name} (doboz: {t[2].label()})  | `{frag[:60]}`")
    print(f"  találat: {early}")

    if sol:
        print("== 2. A megoldások csak tanult eszközt használnak ==")
        bad = 0
        last_index = {c: max(s.index for s in notes.sections if s.chapter == c) for c in notes.chapters}
        for chdir in sorted(glob.glob(os.path.join(sol, "ch[0-9][0-9]"))):
            ch = int(os.path.basename(chdir)[2:])
            for proj in sorted(os.listdir(chdir)):
                task = task_of(ch, proj)
                if task in notes.tasks:
                    pos = notes.tasks[task].pos
                    label = f"{task[0]}.{task[1]}"
                elif ch in last_index:
                    pos, label = (ch, last_index[ch]), f"{ch:02d}. fej. zárása ({proj})"
                else:
                    continue
                hits = {}
                for f in glob.glob(os.path.join(chdir, proj, "**", "*.cs"), recursive=True):
                    if os.sep + "obj" + os.sep in f or os.sep + "bin" + os.sep in f:
                        continue
                    raw = open(f, encoding="utf-8-sig").read()
                    if HARNESS in raw:
                        continue
                    code = strip(raw)
                    for name, rx in FEATURES:
                        if name in hits or not rx.search(code):
                            continue
                        t = taught.get(name)
                        if t is None:
                            hits[name] = "sehol nem tanítja doboz"
                        elif t[0] > pos:
                            hits[name] = f"doboz: {t[2].label()}"
                if hits:
                    bad += 1
                    print(f"  {label} [{os.path.basename(chdir)}/{proj}]: " + "; ".join(f"{k} ({v})" for k, v in hits.items()))
        print(f"  érintett megoldás: {bad}")
        problems += bad

    if closed_until:
        print("== 3. Zárt forma ==")
        n = 0
        for start, lines, boxed, section in blocks:
            if section is None or section.pos >= closed_until:
                continue
            for kind, off in jumps("\n".join(lines)):
                n += 1
                print(f"  {section.label():34} {start + off}. sor: {kind}")
        if sol:
            for chdir in sorted(glob.glob(os.path.join(sol, "ch[0-9][0-9]"))):
                ch = int(os.path.basename(chdir)[2:])
                if ch > closed_until[0]:
                    continue
                for f in sorted(glob.glob(os.path.join(chdir, "**", "*.cs"), recursive=True)):
                    if os.sep + "obj" + os.sep in f or os.sep + "bin" + os.sep in f:
                        continue
                    proj = os.path.relpath(f, chdir).split(os.sep)[0]
                    task = task_of(ch, proj)
                    if ch == closed_until[0] and (task not in notes.tasks or notes.tasks[task].pos >= closed_until):
                        continue                    # a határfeladat, az utána jövők és a fejezet zárása már nem kötött
                    raw = open(f, encoding="utf-8-sig").read()
                    if HARNESS in raw:
                        continue
                    for kind, off in jumps(raw):
                        n += 1
                        print(f"  megoldás {os.path.relpath(f, sol):30} {off + 1}. sor: {kind}")
        print(f"  találat: {n}")
        problems += n
    return 1 if problems else 0


stack_closed_do = False
if __name__ == "__main__":
    sys.exit(main())
