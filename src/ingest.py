"""Load note files, split by "## " topic, and attach metadata.

Header (before ---): company, year, topic, difficulty, source.
Optional location markers inside a section: "(page 3)" or "[00:09:45]".
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

TIMESTAMP_RE = re.compile(r"\[(\d{2}:\d{2}:\d{2})\]")
PAGE_RE = re.compile(r"\(page\s+(\d+)\)", re.IGNORECASE)


@dataclass
class Chunk:
    chunk_id: str
    text: str
    title: str
    meta: dict = field(default_factory=dict)
    location: str = ""


def split_file(path: Path):
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    meta, i = {}, 0
    while i < len(lines) and lines[i].strip() != "---":
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            meta[k.strip().lower()] = v.strip()
        i += 1
    body = lines[i + 1:]
    meta.setdefault("source", path.name)
    meta["file"] = path.name
    for k in ("company", "year", "topic", "difficulty"):
        meta.setdefault(k, "")

    sections, title, buf = [], None, []
    for line in body:
        if line.startswith("## "):
            if title is not None:
                sections.append((title, buf))
            title, buf = line[3:].strip(), []
        elif title is not None:
            buf.append(line)
    if title is not None:
        sections.append((title, buf))

    chunks = []
    for n, (title, sec) in enumerate(sections, 1):
        text = "\n".join(sec).strip()
        if not text:
            continue
        loc = ""
        if m := TIMESTAMP_RE.search(text):
            loc = f"video @ {m.group(1)}"
        elif m := PAGE_RE.search(text):
            loc = f"page {m.group(1)}"
        chunks.append(Chunk(f"{path.stem}#{n}", f"{title}\n{text}", title, dict(meta), loc))
    return chunks


def load_corpus(notes_dir):
    chunks = []
    for p in sorted(Path(notes_dir).rglob("*")):
        if p.suffix.lower() in {".md", ".txt"}:
            chunks.extend(split_file(p))
    return chunks


if __name__ == "__main__":
    import sys
    for c in load_corpus(sys.argv[1] if len(sys.argv) > 1 else "data/notes"):
        print(c.chunk_id, "|", c.title, "|", c.meta["company"], c.meta["year"], c.location)
