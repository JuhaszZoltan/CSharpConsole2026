"""Fejezet-, feladat- és fájlhivatkozások ellenőrzése a jegyzetben.
  python3 check_refs.py <jegyzet.md> [--list] [--chapters 15,16]
Kiírja: hány hivatkozás van, melyik mutat nem létező feladatra vagy fejezetre, és melyik mutat előre
(későbbi fejezetre, vagy ugyanabban a fejezetben későbbi feladatra). A relatív fájlhivatkozásoknál
(data/…, given-programs/…, samples/…) azt nézi, létezik-e a fájl a jegyzet mappájához képest. --list: az előre mutatók felsorolása.
--chapters: a megadott fejezetekre mutató fejezetszintű hivatkozások felsorolása (kettéváló fejezetekhez).
A <!-- régi számozás --> és a <!-- /régi számozás --> sor közötti részt kihagyja."""
import os, re, sys
from notes_model import Notes

SUFFIX = r"(?:ban|ben|ba|be|ból|ből|ra|re|ról|ről|hoz|hez|höz|nál|nél|tól|től|ig|as|es|ös|os|at|et|öt|ot|ét|é|nak|nek|val|vel|ával|ével|on|en|ön|án|én)"
NUM = r"(?<![\d.,/])(\d{1,2})\.(\d{1,2})(?![\d])"
# N.M feladat | N.M–N.M feladat | (N.M) | N.M-ben | felsorolás: „az 5.2, 5.6 és 5.7 feladat”
TASK_PATTERNS = [
    re.compile(NUM + r"(?=(?:[–-]\d{1,2}\.\d{1,2})?\.? feladat)"),
    re.compile(r"(?<=[–-])" + r"(\d{1,2})\.(\d{1,2})(?=\.? feladat)"),
    re.compile(r"\(" + r"(\d{1,2})\.(\d{1,2})" + r"(?=[),;–-])"),
    re.compile(NUM + r"(?=-" + SUFFIX + r"\b)"),
    re.compile(NUM + r"(?=(?:, \d{1,2}\.\d{1,2})*,? (?:és|vagy|illetve) (?:az? )?\d{1,2}\.\d{1,2}(?:\.? feladat|-" + SUFFIX + r"\b|\)))"),
    re.compile(NUM + r"(?=, (?:az? )?\d{1,2}\.\d{1,2}(?:, \d{1,2}\.\d{1,2})*,? (?:és|vagy|illetve))"),
]
CHAP = re.compile(r"(?<![\d.,/])(\d{1,2})(?:[–-](\d{1,2}))?\.(?: fejezet|-" + SUFFIX + r"\b)")
LINK = re.compile(r"\]\((?!#|[a-z][a-z0-9+.-]*:)([^)\s]+)\)", re.I)
CHAP_LIST = re.compile(r"(?<![\d.,/])(\d{1,2})\.(?=(?:, \d{1,2}\.)*,? (?:és|vagy|illetve) (?:az? )?\d{1,2}(?:[–-]\d{1,2})?\. fejezet)")


def main():
    path = sys.argv[1]
    notes = Notes(path)
    show = "--list" in sys.argv
    watch = set()
    if "--chapters" in sys.argv:
        watch = {int(x) for x in sys.argv[sys.argv.index("--chapters") + 1].split(",")}
    last_chapter = max(notes.chapters)
    total_t = total_c = 0
    dangling, forward, watched = [], [], []
    total_f, broken = 0, []
    folder = os.path.dirname(os.path.abspath(path))
    skip = False
    for no, line in enumerate(notes.lines, 1):
        if line.strip() == "<!-- régi számozás -->":         # a régi–új táblázat szándékosan régi számokat ír
            skip = True
        elif line.strip() == "<!-- /régi számozás -->":
            skip = False
        if skip or no in notes.in_code or line.startswith("#"):
            continue
        for m in LINK.finditer(line):
            total_f += 1
            if not os.path.exists(os.path.join(folder, m.group(1))):
                broken.append((no, m.group(1)))
        line = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)      # a sorközi kód számai nem hivatkozások
        here = notes.section_of.get(no)
        seen = set()
        for rx in TASK_PATTERNS:
            for m in rx.finditer(line):
                a, b = int(m.group(1)), int(m.group(2))
                if (m.start(1), a, b) in seen or a == 0 or a > last_chapter + 5:
                    continue
                seen.add((m.start(1), a, b))
                total_t += 1
                if (a, b) not in notes.tasks:
                    dangling.append((no, f"{a}.{b} feladat", line.strip()))
                    continue
                # a fejezet fejrésze (fejléctábla, bevezető) a saját feladataira mutat: ez eligazítás, nem előre utalás
                own_head = here is not None and here.index == 0 and a == here.chapter
                if here is not None and not own_head and notes.tasks[(a, b)].pos > here.pos:
                    forward.append((no, here.label(), f"{a}.{b}", line.strip()))
        # általános szabály: a folyó szövegben minden N.M, amely létező feladat száma, hivatkozás
        # (a tizedes törtet a jegyzet vesszővel írja; mértékegység előtt álló szám nem számít)
        for m in re.finditer(r"(?<![\d.,/])(\d{1,2})\.(\d{1,2})(?![\d])(?! ?(?:km|kg|cm|mm|m\b|°C|%|Ft|kW|perc|óra|másodperc))", line):
            a, b = int(m.group(1)), int(m.group(2))
            if (m.start(1), a, b) in seen or (a, b) not in notes.tasks:
                continue
            seen.add((m.start(1), a, b))
            total_t += 1
            own_head = here is not None and here.index == 0 and a == here.chapter
            if here is not None and not own_head and notes.tasks[(a, b)].pos > here.pos:
                forward.append((no, here.label(), f"{a}.{b}", line.strip()))
        cseen = set()
        for rx in (CHAP, CHAP_LIST):
            for m in rx.finditer(line):
                a = int(m.group(1))
                b = int(m.group(2)) if m.lastindex and m.lastindex >= 2 and m.group(2) else a
                if (m.start(1), a) in cseen or a == 0:
                    continue
                cseen.add((m.start(1), a))
                # évfolyam („11. évfolyam”) nem kerülhet ide, mert a minta a „fejezet” szót vagy toldalékot kér
                total_c += 1
                for c in range(a, b + 1):
                    if c not in notes.chapters:
                        dangling.append((no, f"{c}. fejezet", line.strip()))
                    if c in watch:
                        watched.append((no, c, line.strip()))
                if here is not None and b > here.chapter:
                    forward.append((no, here.label(), f"{a}–{b}. fej." if b != a else f"{a}. fej.", line.strip()))
    print(f"fejezetek: {len(notes.chapters)}, feladatok: {len(notes.tasks)}")
    print(f"hivatkozások: {total_t} feladatra, {total_c} fejezetre, összesen {total_t + total_c}")
    print(f"nem létezőre mutat: {len(dangling)}")
    for no, what, text in dangling:
        print(f"  {no}: {what}  | {text[:120]}")
    print(f"fájlhivatkozás: {total_f}, nem létező fájlra mutat: {len(broken)}")
    for no, target in broken:
        print(f"  {no}: {target}")
    print(f"előre mutat: {len(forward)}")
    if show:
        for no, where, what, text in forward:
            print(f"  {no} [{where}] -> {what}  | {text[:110]}")
    if watch:
        print(f"fejezetszintű hivatkozás a figyelt fejezetekre ({sorted(watch)}): {len(watched)}")
        for no, c, text in watched:
            print(f"  {no}: {c}. fejezet  | {text[:120]}")
    return 1 if dangling or broken else 0


if __name__ == "__main__":
    sys.exit(main())
