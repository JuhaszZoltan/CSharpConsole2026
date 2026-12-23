"""A jegyzet .md szerkezete: fejezetek, szakaszok (feladatok és fejezetvégi blokkok), kódblokkok, dobozok.
A hivatkozás- és a sorrend-ellenőrző közös alapja."""
import re

CHAPTER = re.compile(r"^# (\d{2}) – ")
EXTRA = re.compile(r"^# (Extra|Kiegészítő)")
SECTION = re.compile(r"^## (.*)$")
TASK = re.compile(r"^(\d{1,2})\.(\d{1,2}) ")


class Section:
    def __init__(self, chapter, index, title, line):
        self.chapter, self.index, self.title, self.line = chapter, index, title, line
        m = TASK.match(title)
        self.task = (int(m.group(1)), int(m.group(2))) if m else None

    @property
    def pos(self):
        """Rendezhető hely a könyvben: (fejezet, szakasz sorszáma a fejezeten belül)."""
        return (self.chapter, self.index)

    def label(self):
        if self.task:
            return f"{self.task[0]}.{self.task[1]}"
        return f"{self.chapter:02d}. fej. / {self.title[:28]}" if self.title else f"{self.chapter:02d}. fej. eleje"


class Notes:
    def __init__(self, path):
        self.lines = open(path, encoding="utf-8").read().split("\n")
        self.sections = []          # könyvsorrendben
        self.section_of = {}        # sorszám (1-től) -> Section vagy None (előszó, kiegészítő)
        self.tasks = {}             # (fejezet, feladat) -> Section
        self.chapters = {}          # fejezet -> a fejezet első sora
        self.in_code = {}           # sorszám -> a kódblokk nyelve ("csharp", "text", ""), ha a sor kódblokk belsejében van
        self.in_box = set()         # sorszámok, amelyek dobozban (> kezdetű sorban) vannak
        chapter, index, cur, fence = None, 0, None, None
        for no, line in enumerate(self.lines, 1):
            bare = re.sub(r"^(?:> ?)+", "", line)
            if bare.startswith("```"):
                if fence is None:
                    fence = bare[3:].strip()
                else:
                    fence = None
                self.section_of[no] = cur
                continue
            if fence is not None:
                self.in_code[no] = fence
                if line.startswith(">"):
                    self.in_box.add(no)
                self.section_of[no] = cur
                continue
            if line.startswith(">"):
                self.in_box.add(no)
            m = CHAPTER.match(line)
            if m:
                chapter, index = int(m.group(1)), 0
                self.chapters[chapter] = no
                cur = Section(chapter, 0, "", no)
                self.sections.append(cur)
            elif EXTRA.match(line) or (line.startswith("# ") and chapter is not None and not m):
                chapter, cur = None, None
            elif chapter is not None:
                s = SECTION.match(line)
                if s:
                    index += 1
                    cur = Section(chapter, index, s.group(1), no)
                    self.sections.append(cur)
                    if cur.task:
                        self.tasks[cur.task] = cur
            self.section_of[no] = cur

    def code_blocks(self, lang=None):
        """(első sor, [sorok], dobozban van-e, Section) a kódblokkokra."""
        block, start = [], None
        for no in range(1, len(self.lines) + 1):
            if no in self.in_code and (lang is None or self.in_code[no] == lang):
                if start is None:
                    start = no
                block.append(re.sub(r"^(?:> ?)+", "", self.lines[no - 1]))
            elif start is not None:
                yield start, block, start in self.in_box, self.section_of[start]
                block, start = [], None
        if start is not None:
            yield start, block, start in self.in_box, self.section_of[start]
