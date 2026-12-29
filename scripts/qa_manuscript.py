"""Read-only terminology checks for UTF-8 manuscripts and Word body paragraphs."""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("global", "CTA", "AAS", "CIE", "IEEE")
BASE = ROOT/"data/ssot_public" if (ROOT/"data/ssot_public").exists() else ROOT/"ssot"


def profile(name):
    return json.loads((ROOT/"profiles"/(name+".json")).read_text("utf8"))


def records(name):
    return [json.loads(s) for s in (BASE/(name+".jsonl")).read_text("utf8").splitlines()]


def blocks(path, headings=None):
    if path.suffix.lower() == ".docx":
        with ZipFile(path) as z:
            root = ET.fromstring(z.read("word/document.xml"))
            styles = ET.fromstring(z.read("word/styles.xml")) if "word/styles.xml" in z.namelist() else []
        ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        def level(node):
            outline = node.find(f"{ns}pPr/{ns}outlineLvl")
            if outline is not None:
                return int(outline.get(ns+"val"))+1
            for tag in ("name","pPr/"+ns+"pStyle"):
                elem = node.find(ns+tag)
                if elem is not None:
                    style = elem.get(ns+"val","")
                    match = re.fullmatch(r"(?:heading|标题)\s*(\d+)",style,re.I)
                    return int(match[1]) if match else levels.get(style)
        levels = {}
        for style in styles:
            levels[style.get(ns+"styleId")] = level(style)
        tables = dict(enumerate(root.iter(ns+"tbl"), 1))
        cells = {c: f"T{i}-R{j}C{k}" for i, table in tables.items()
                 for j, row in enumerate(table.findall(ns+"tr"), 1)
                 for k, c in enumerate(row.findall(ns+"tc"), 1)}
        def content(node):
            if node.tag.endswith(("}oMath", "}oMathPara")):
                return " "
            if node.tag == ns+"t":
                return node.text or ""
            if node.tag in (ns+"br", ns+"tab"):
                return " "
            return "".join(content(child) for child in node if child.tag != ns+"p")

        number = 0
        def visit(node, cell=None):
            nonlocal number
            if node.tag == ns+"p":
                number += int(cell is None)
                if headings is not None and cell is None and level(node) in range(1,10):
                    headings[f"P{number}"] = level(node)
                yield cell or f"P{number}", content(node)
            for child in node:
                yield from visit(child, cells.get(child, cell))
        yield from visit(root)
        return
    if path.suffix.lower() not in (".md", ".txt", ".tex"):
        raise ValueError("Expected md, txt, tex or docx")
    yield from enumerate(path.read_text("utf-8-sig").splitlines(), 1)


def document(path, headings=None):
    labels, lines = [], []
    for label, text in blocks(path, headings):
        if re.fullmatch(r"(?:#+\s*|\\(?:sub)*section\*?\{)?(?:references|参\s*考\s*文\s*献)[}:：\s#]*", text.strip(), re.I):
            break
        labels.append(label)
        lines.append(text.replace("\n", " ").replace("\r", " "))
    return labels, "\n".join(lines)


def ranges(lines, labels, headings, section, diff):
    if diff is not None or re.fullmatch(r"L?\d+-L?\d+",section or "",re.I):
        intervals = []
        for span in (diff if diff is not None else section).split(","):
            m = re.fullmatch(r"L?(\d+)(?:-L?(\d+))?",span.strip(),re.I)
            if not m or not 1 <= int(m[1]) <= int(m[2] or m[1]) or int(m[1])>len(lines):
                raise ValueError("Invalid line range: "+span)
            intervals.append((int(m[1])-1,min(len(lines),int(m[2] or m[1]))))
        merged = []
        for start,end in sorted(intervals):
            if merged and start<=merged[-1][1]:
                merged[-1]=(merged[-1][0],max(merged[-1][1],end))
            else:
                merged.append((start,end))
        return merged
    titles = {}
    for i,line in enumerate(lines):
        md = re.match(r"^\s*(#{1,6})\s+(.+)",line)
        tex = re.match(r"^\s*\\((?:sub)*section|chapter)\*?(?:\[.*?\])?\{(.+)\}",line)
        if labels[i] in headings:
            titles[i]=(headings[labels[i]],line)
        elif md:
            number=re.match(r"(\d+(?:\.\d+)+)\s",md[2])
            titles[i]=(2+number[1].count(".") if number else len(md[1]),md[2])
        elif tex:
            titles[i]=(0 if tex[1]=="chapter" else 1+tex[1].count("sub"),tex[2])
    found=[i for i,(_,name) in titles.items() if section.casefold() in name.casefold()]
    if len(found)!=1:
        raise ValueError("Expected one heading, found "+str(len(found)))
    start=found[0]
    return [(start,next((i for i in titles if i>start and titles[i][0]<=titles[start][0]),len(lines)))]


def read(path):
    return document(path)[1]


def literal(s):
    return re.escape(s).replace(r"\(s\)", "s?").replace(r"\ ", r"\s+")


def scan(text, pack, scope, lang, labels=None, prior="", following=""):
    text = text.translate(str.maketrans({'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl',
                                         '–':'-','‑':'-','‐':'-'}))
    text = re.split(r"(?im)^[ \t#]*(?:references|参\s*考\s*文\s*献)[ \t:：]*$", text, maxsplit=1)[0]
    hits = []
    langs = ("zh", "en") if lang == "both" else (lang,)

    def add(m, code, advice, reason):
        pos = m.start()
        excerpt = text[max(0, pos-42):m.end()+42].replace("\n", " ")
        hits.append((text.count("\n", 0, pos)+1, code, excerpt, advice, reason, m[0]))

    for rule in pack["rules"]:
        if rule["project_scope"] in ("global", scope) and rule["lang"] in langs:
            flags = re.I if rule["lang"] == "en" else 0
            for m in re.finditer(rule["pattern"], text, flags):
                add(m, rule["rule_id"], rule["preferred_replacement"], rule["reason"])

    seen = set()
    for t in pack["terms"]:
        if t["project_scope"] not in ("global", scope):
            continue
        for language in langs:
            pref = t[language+"_preferred"]
            forms = [pref, *t[language+"_admitted"]]
            if len(forms) < 2:
                continue
            # Longest first so a longer variant cannot also count as its own prefix.
            choices = "|".join(literal(v) for v in sorted(forms, key=len, reverse=True))
            if language == "en":
                choices = rf"(?<![a-z0-9])(?:{choices})(?![a-z0-9])"
            found = {}
            for m in re.finditer(choices, text, re.I):
                found.setdefault(bool(re.fullmatch(literal(pref), m[0], re.I)), m)
            if len(found) == 2:
                line = text.count("\n", 0, found[True].start())+1
                add(found[False], "混用 "+t["concept_id"], pref,
                    f"{labels[line-1] if labels else line} 处另有首选形式。若指同一对象，请统一用词。")

        for ab in re.findall(r"\b[A-Z]{2,}\b", t["abbr"]):
            if ab in seen or re.search(rf"(?<![A-Za-z0-9]){ab}s?(?![A-Za-z0-9])",prior):
                continue
            seen.add(ab)
            def relevant(match):
                left = text[max(0,match.start()-40):match.start()]
                right = text[match.end():match.end()+40]
                if left.endswith(r"\mathrm{") or re.match(r"-[A-Z]{2,}-[A-Z]",right):
                    return False
                if re.search(r'\b[A-Z]+-\s*$',left) or re.match(r'\s*工具箱',right):
                    return False
                prefix = re.search(r'\b([A-Z]{2,}) $',left)
                if prefix and prefix[1]+'-'+ab in text:
                    return False
                if ab == 'HE' and (re.search(r'\bT\s+$',left) or re.match(r'\{|\s+[A-Z][a-z]+-',right)):
                    return False
                if re.search(r'\bFig\.\s*\d+\.[^\n]*$',left,re.I):
                    return False
                return not re.match(r'\s+[a-z]\s*=\s*\{',right)
            m = next((x for x in re.finditer(rf"(?<![A-Za-z0-9]){ab}s?(?![A-Za-z0-9])",text)
                      if relevant(x)),None)
            if not m:
                continue
            names = [t[k+"_preferred"] for k in ("en", "zh")]
            names += t["en_admitted"] + t["zh_admitted"]
            if ab == "CI":
                names.extend(["covariance intersection","协方差交叉"])
            names += [n[:-3] for n in names if n.endswith("Kalman filtering")]
            names.extend({'FDI':['false data injection'], 'ETM':['event trigger mechanism'],
                          'MMSE':['minimum mean squared error']}.get(ab,[]))
            names += [n+'s' for n in names if n.endswith('filter')]
            names += [n.replace('mean square','mean-square') for n in names if 'mean square' in n]
            before = (prior[-160:] + text[max(0, m.start()-160):m.start()])[-160:]
            after = (text[m.end():m.end()+160] + following[:160])[:160]
            compact_before = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])","",before)
            if any(re.search(literal(n)+r"[\s,，(（]*$",compact_before,re.I) for n in names):
                continue
            if any(re.search(literal(n)+r"[\s,，(（]*$", before, re.I) or
                   re.match(r"[\s(（:：]+"+literal(n), after, re.I) for n in names):
                continue
            add(m, "缩写 "+ab, "核对含义并在首次出现时给出全称", "附近未识别到匹配的全称。")
    return [(labels[i-1], *rest) if labels is not None else (i, *rest[:-1])
            for i, *rest in sorted(hits)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("input", "rules", "out"):
        parser.add_argument("--"+key, required=key=="input", type=Path)
    parser.add_argument("--scope", "--profile", choices=PROFILES, default="global")
    subset=parser.add_mutually_exclusive_group()
    subset.add_argument("--section",help="Unique heading substring or L100-L220")
    subset.add_argument("--diff-lines",help="1-based ranges, e.g. 5,12-16,L20-L21")
    parser.add_argument("--format", choices=["md","compact","json"])
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    args = parser.parse_args()
    if args.out and any(p and args.out.resolve()==p.resolve() for p in (args.input,args.rules)):
        parser.error("Output must be separate from inputs")
    pack = json.loads(args.rules.read_text("utf-8-sig")) if args.rules else dict(
        terms=records("terms"), rules=records("anti_calque_rules"))
    scopes = profile(args.scope)["scopes"]
    pack["rules"] = [r for r in pack["rules"] if r["project_scope"] in scopes]
    headings={}
    labels, text = document(args.input,headings)
    local=args.section is not None or args.diff_lines is not None
    args.format=args.format or ("compact" if local else "md")
    if local:
        lines=text.split("\n") if labels else []
        try:
            intervals=ranges(lines,labels,headings,args.section,args.diff_lines)
        except ValueError as err:
            parser.error(str(err))
        hits=[]
        for start,end in intervals:
            hits.extend(scan("\n".join(lines[start:end]),pack,args.scope,args.lang,labels[start:end],
                             "\n".join(lines[:start])+"\n","\n"+"\n".join(lines[end:end+5])))
    else:
        hits = scan(text, pack, args.scope, args.lang, labels)
    rows = [f"# {args.input.name} 写后检查", "",
            f"{args.scope} / {args.lang} 共 {len(hits)} 条提示。DOCX 按正文段落编号。请结合语境复核。", "",
            "|行号|检查项|上下文|建议|原因|", "|---:|---|---|---|---|"]
    for hit in hits:
        rows.append("|"+"|".join(str(v).replace("|", r"\|").replace("\n", " ") for v in hit[:-1])+"|")
    if args.format == "compact":
        rows = [" ".join(f"[{loc}] {match} -> {fix} ({why})".split())
                for loc, _, _, fix, why, match in hits]
        if local:
            rows=[f"{len(hits)} 条"]
            grouped={}
            for loc,_,_,fix,_,match in hits:
                grouped.setdefault((match,fix),[]).append(str(loc))
            for (match,fix),places in grouped.items():
                row=" ".join(f"[{','.join(places)}] {match} -> {fix}".split())
                if len("\n".join(rows+[row]).encode())>120:
                    rows.append("详见 --format json")
                    break
                rows.append(row)
    elif args.format == "json":
        keys = "location code context suggestion reason match".split()
        rows = [json.dumps([dict(zip(keys,h)) for h in hits], ensure_ascii=False)]
    output = "".join(row+"\n" for row in rows)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf8")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
