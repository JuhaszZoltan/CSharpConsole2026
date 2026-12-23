"""Konzolos program futtatása ál-terminálban; a képernyő szövege és színei a jegyzet mintaformájában.

Használat:
  python3 conshot.py <futtatható fájl vagy projektmappa> [--in "szöveg"]... [--key "x"]... [--cols 110] [--wait 0.25]
                     [--timeout 20] [--cwd mappa] [--json] [--plain]

  --in "szöveg"   egy begépelt sor (Enterrel); annyiszor adható meg, ahány bekérés van, a megadás sorrendjében
  --key "x"       egyetlen leütés Enter nélkül (Console.ReadKey)
  --json          gépi kimenet: {"lines": [...], "spans": [[sor, kezdet, vég, szín], ...]}
  --plain         csak a ```text blokk, színmegjegyzés nélkül

A bemenetet akkor küldi, amikor a program már legalább --wait másodperce nem írt semmit (tehát bekérésre vár).
A begépelt szöveg a mintában «…» közé kerül, ahogy a jegyzetben.
A színmegjegyzés formája:  <!-- színek: 1:1-11 cián; 2:32-37 sárga -->   (sor:első-utolsó oszlop, 1-től számozva)
"""
import argparse, fcntl, json, os, pty, select, struct, sys, termios, time
import pyte

NAMES = {
    "cyan": "cián", "brightcyan": "cián",
    "red": "piros", "brightred": "piros",
    "brown": "sárga", "brightbrown": "sárga", "yellow": "sárga", "brightyellow": "sárga",
    "green": "zöld", "brightgreen": "zöld",
    "brightblack": "szürke",
    "blue": "kék", "brightblue": "kék",
    "magenta": "lila", "brightmagenta": "lila",
}
PLAIN = {"default", "white", "brightwhite", "black"}


def find_exe(path):
    if os.path.isfile(path):
        return os.path.abspath(path)
    name = os.path.basename(os.path.abspath(path))
    for cfg in ("Debug", "Release"):
        cand = os.path.join(path, "bin", cfg, "net10.0", name)
        if os.path.isfile(cand):
            return os.path.abspath(cand)
    sys.exit(f"nincs lefordított program itt: {path} (előbb: dotnet build)")


def run(exe, events, cols=110, rows=400, wait=0.25, timeout=20.0, cwd=None):
    """events: [("in", szöveg) | ("key", karakter)]. Vissza: (screen, inputs), inputs: [(sor, oszlop, hossz)]"""
    pid, fd = pty.fork()
    if pid == 0:
        os.environ.update(TERM="xterm-256color", LANG="hu_HU.UTF-8", LC_ALL="hu_HU.UTF-8", DOTNET_NOLOGO="1")
        os.chdir(cwd or os.path.dirname(exe))
        os.execv(exe, [exe])
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))
    screen = pyte.Screen(cols, rows)
    stream = pyte.ByteStream(screen)
    events = list(events)
    inputs = []
    start = last_out = time.time()
    alive = True
    while alive and time.time() - start < timeout:
        ready, _, _ = select.select([fd], [], [], 0.02)
        if ready:
            try:
                data = os.read(fd, 65536)
            except OSError:
                break
            if not data:
                break
            if b"\x1b[6n" in data:                       # a .NET a kurzor helyét kérdezi
                os.write(fd, f"\x1b[{screen.cursor.y + 1};{screen.cursor.x + 1}R".encode())
                data = data.replace(b"\x1b[6n", b"")
            stream.feed(data)
            last_out = time.time()
        elif events and time.time() - last_out >= wait and time.time() - start >= 0.4:
            kind, text = events.pop(0)
            inputs.append((screen.cursor.y, screen.cursor.x, len(text)))
            os.write(fd, (text + ("\n" if kind == "in" else "")).encode())
            last_out = time.time()
        else:
            done, _ = os.waitpid(pid, os.WNOHANG)
            if done:
                # a maradék kimenet kiolvasása
                while True:
                    r, _, _ = select.select([fd], [], [], 0.1)
                    if not r:
                        break
                    try:
                        data = os.read(fd, 65536)
                    except OSError:
                        break
                    if not data:
                        break
                    stream.feed(data)
                alive = False
    else:
        if alive:
            try:
                os.kill(pid, 9)
            except ProcessLookupError:
                pass
            if events:
                print(f"FIGYELEM: {len(events)} bemenet nem lett elküldve (a program előbb véget ért vagy letelt az idő)", file=sys.stderr)
            elif time.time() - start >= timeout:
                print("FIGYELEM: letelt az idő, a program még futott (hiányzik egy bemenet?)", file=sys.stderr)
    if not alive and events:
        print(f"FIGYELEM: {len(events)} bemenet nem lett elküldve (a program előbb véget ért)", file=sys.stderr)
    return screen, inputs


def render(screen, inputs):
    """Vissza: (lines, spans); spans: [(sor, kezdet, vég, szín)], sor 1-től, oszlop 1-től, a vég is beleértve."""
    cols = screen.columns
    last = -1
    for y in range(screen.lines):
        if "".join(screen.buffer[y][x].data for x in range(cols)).strip():
            last = y
    unknown = set()
    lines, spans = [], []
    for y in range(last + 1):
        row = screen.buffer[y]
        chars = [row[x].data or " " for x in range(cols)]
        cols_fg = []
        for x in range(cols):
            fg = row[x].fg
            if fg in PLAIN:
                cols_fg.append(None)
            elif fg in NAMES:
                cols_fg.append(NAMES[fg])
            else:
                unknown.add(fg)
                cols_fg.append(None)
            if row[x].bg not in ("default",):
                unknown.add("háttér:" + row[x].bg)
        text = "".join(chars).rstrip()
        # a begépelt részek «…» közé: jobbról balra szúrunk be, hogy az oszlopok ne csússzanak el előttük
        marks = sorted(((x, n) for (iy, x, n) in inputs if iy == y), reverse=True)
        out_chars = list(text.ljust(max(len(text), max((x + n for x, n in marks), default=0))))
        fg_list = cols_fg[:len(out_chars)] + [None] * max(0, len(out_chars) - len(cols_fg))
        for x, n in marks:
            out_chars[x + n:x + n] = ["»"]
            fg_list[x + n:x + n] = [None]
            out_chars[x:x] = ["«"]
            fg_list[x:x] = [None]
        text = "".join(out_chars).rstrip()
        lines.append(text)
        x = 0
        while x < len(text):
            c = fg_list[x] if x < len(fg_list) else None
            if c is None or text[x] == " ":
                x += 1
                continue
            e = x
            # a szóköz a színes szakasz belsejében nem töri meg a szakaszt
            while e + 1 < len(text) and (fg_list[e + 1] == c):
                e += 1
            while text[e] == " ":
                e -= 1
            spans.append((y + 1, x + 1, e + 1, c))
            x = e + 1
    if unknown:
        print("FIGYELEM: nem kezelt szín: " + ", ".join(sorted(unknown)), file=sys.stderr)
    return lines, spans


def comment(spans):
    return "<!-- színek: " + "; ".join(f"{y}:{a}-{b} {c}" for y, a, b, c in spans) + " -->"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--in", dest="events", action="append", type=lambda s: ("in", s), default=[])
    ap.add_argument("--key", dest="events", action="append", type=lambda s: ("key", s))
    ap.add_argument("--cols", type=int, default=110)
    ap.add_argument("--wait", type=float, default=0.25)
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--cwd")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--plain", action="store_true")
    a = ap.parse_args()
    screen, inputs = run(find_exe(a.target), a.events, cols=a.cols, wait=a.wait, timeout=a.timeout, cwd=a.cwd)
    lines, spans = render(screen, inputs)
    if a.json:
        print(json.dumps({"lines": lines, "spans": spans}, ensure_ascii=False, indent=1))
        return
    if spans and not a.plain:
        print(comment(spans))
    print("```text")
    print("\n".join(lines))
    print("```")


if __name__ == "__main__":
    main()
