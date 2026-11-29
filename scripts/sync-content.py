#!/usr/bin/env python3
"""Build the two Quartz content trees from the xAI wiki.

content-en/ : the English wiki pages, as written in wiki/ (links fixed for Quartz)
content/    : bilingual pages in the 32_DBC style - Vietnamese first, then
              <span class="en">English</span> - assembled from translations/wiki/{en,vi}
Pages whose Vietnamese translation is incomplete fall back to the English page.

Run: python3 scripts/sync-content.py   (then ./scripts/build-site.sh to preview)
"""
import glob, json, os, re, shutil, sys

SRC = "/Volumes/DATA/.CloudStorage/Data/OneDrive-Personal/KHTN/xAI"
SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# Bilingual full-book page (claude.ai artifact). Empty -> raw links go to the original book site.
BOOK_URL = os.environ.get("BOOK_URL", "")
FOLDERS = ["concepts", "methods", "glossary", "comparisons", "synthesis"]

# raw/book stem -> original chapter URL
RAW_URL = {}
for f in glob.glob(f"{SRC}/raw/book/*.md"):
    m = re.search(r"^source_url:\s*(\S+)", open(f, encoding="utf-8").read(), flags=re.M)
    if m:
        RAW_URL[os.path.basename(f)[:-3]] = m.group(1)


def fix_url(url):
    m = re.search(r"raw/book/([\w-]+)\.md", url)
    if m:
        stem = m.group(1)
        if BOOK_URL:
            num = stem.split("-")[0]
            return f"{BOOK_URL}#ch{num}" if num.isdigit() else BOOK_URL
        return RAW_URL.get(stem, url)
    return url


def fix_links(md):
    # [text](target)
    def rep(m):
        text, url = m.group(1), m.group(2)
        if re.search(r"raw/book/", url):
            return f"[{text}]({fix_url(url)})"
        mm = re.match(r"^(?:\.\./|\./|wiki/)*(?:[\w-]+/)*([\w-]+)\.md(#[\w-]+)?$", url)
        if mm:
            stem = mm.group(1)
            if stem in ("CLAUDE", "log"):
                return text
            if stem == "index":
                return f"[[index|{text}]]"
            return f"[[{stem}|{text}]]"
        return m.group(0)
    return re.sub(r"(?<!!)\[([^\]\n]+)\]\(([^)\s]+)\)", rep, md)


def split_fm(t):
    m = re.match(r"^---\n(.*?)\n---\n", t, flags=re.S)
    return (m.group(1), t[m.end():]) if m else ("", t)


def iter_units(b):
    for u in b.get("units", []):
        yield u
    for it in b.get("items", []):
        yield from it["units"]
    for r in b.get("rows", []):
        for c in r.get("cells", []):
            yield from c["units"]


def load_vi(stem):
    vi = {}
    for f in sorted(glob.glob(f"{SRC}/translations/wiki/vi/{stem}.tsv") + glob.glob(f"{SRC}/translations/wiki/vi/{stem}.p*.tsv")):
        for line in open(f, encoding="utf-8"):
            if "\t" in line:
                k, v = line.rstrip("\n").split("\t", 1)
                vi[k.strip()] = v.strip()
    return vi


def restore(s, ph):
    return re.sub(r"⟦[A-Z]\d+⟧", lambda m: ph.get(m.group(0), m.group(0)), s)


def cur(s):
    # a literal $ left after math was placeholdered is a currency sign; escape it so the VI and
    # EN halves sharing one line cannot pair up into a bogus math span
    return re.sub(r"(?<!\\)\$", r"\\$", s)


def pair(units, vi, ph, sep="<br>"):
    en = " ".join(restore(cur(u["en"]), ph) for u in units)
    v = " ".join(restore(cur(vi[u["id"]]), ph) for u in units)
    return v, en


def assemble_vi(stem, data, vi, fm):
    ph = data["ph"]
    out = []
    title_vi = None
    for b in data["blocks"]:
        t = b["t"]
        if t == "h":
            v, en = pair(b["units"], vi, ph)
            if b["lvl"] == 1 and title_vi is None:
                title_vi = v
            out.append("#" * b["lvl"] + f" {v} - <span class=\"en\">{en}</span>")
        elif t in ("p", "quote", "cap", "tcap", "fn"):
            v, en = pair(b["units"], vi, ph)
            pre = "> " if t == "quote" else ("    " if b.get("indent") else "")
            out.append(f"{pre}{v}<br><span class=\"en\">{en}</span>")
        elif t == "list":
            lines = []
            for it in b["items"]:
                v, en = pair(it["units"], vi, ph)
                mark = it["mark"] if it["ord"] else "-"
                lines.append("    " * it["lvl"] + f"{mark} {v}<br><span class=\"en\">{en}</span>")
            out.append("\n".join(lines))
        elif t == "ptable":
            rows = []
            for r in b["rows"]:
                if "sep" in r:
                    rows.append(r["sep"])
                    continue
                cells = []
                for c in r["cells"]:
                    if c["units"]:
                        v, en = pair(c["units"], vi, ph)
                        cells.append(f"{v}<br><span class=\"en\">{en}</span>")
                    else:
                        cells.append(restore(c["raw"], ph))
                rows.append("| " + " | ".join(cells) + " |")
            out.append("\n".join(rows))
        else:  # code, math, pre, table
            out.append(b["raw"])
    body = "\n\n".join(out) + "\n"
    if title_vi:
        plain = re.sub(r"<[^>]+>|\*\*|\*", "", title_vi).replace('"', "'")
        if re.search(r"^title:", fm, flags=re.M):
            fm = re.sub(r"^title:.*$", f'title: "{plain}"', fm, count=1, flags=re.M)
        else:
            fm = f'title: "{plain}"\n' + fm
    fm = fm + "\nlang: vi"
    return f"---\n{fm.strip()}\n---\n\n" + fix_links(body)


def main():
    en_dir, vi_dir = f"{SITE}/content-en", f"{SITE}/content"
    for d in (en_dir, vi_dir):
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
    pages = [(f, os.path.relpath(f, f"{SRC}/wiki")) for fo in FOLDERS for f in sorted(glob.glob(f"{SRC}/wiki/{fo}/*.md"))]
    pages.append((f"{SRC}/index.md", "index.md"))
    full = fallback = 0
    for path, rel in pages:
        text = open(path, encoding="utf-8").read()
        fm, body = split_fm(text)
        if rel == "index.md":
            fm = 'title: "xAI Wiki — Interpretable Machine Learning"\naliases: ["overview"]'
            body = re.sub(r"^# .*\n", "", body, count=1)
        en_md = f"---\n{fm.strip()}\n---\n\n" + fix_links(body)
        os.makedirs(os.path.dirname(f"{en_dir}/{rel}"), exist_ok=True)
        open(f"{en_dir}/{rel}", "w", encoding="utf-8").write(en_md)

        stem = rel[:-3].replace("/", "__")
        jf = f"{SRC}/translations/wiki/en/{stem}.json"
        vi_md = en_md
        if os.path.exists(jf):
            data = json.load(open(jf, encoding="utf-8"))
            vi = load_vi(stem)
            ids = [u["id"] for b in data["blocks"] for u in iter_units(b)]
            if ids and all(i in vi for i in ids):
                if rel == "index.md":
                    data["blocks"] = [b for b in data["blocks"] if not (b["t"] == "h" and b["lvl"] == 1)]
                vi_md = assemble_vi(stem, data, vi, fm)
                full += 1
            else:
                fallback += 1
                print(f"  fallback EN: {rel} ({sum(i in vi for i in ids)}/{len(ids)} translated)")
        os.makedirs(os.path.dirname(f"{vi_dir}/{rel}"), exist_ok=True)
        open(f"{vi_dir}/{rel}", "w", encoding="utf-8").write(vi_md)
    print(f"content-en: {len(pages)} pages | content (VI): {full} bilingual, {fallback} English fallback")


if __name__ == "__main__":
    main()
