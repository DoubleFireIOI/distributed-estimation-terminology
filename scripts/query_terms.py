"""Select a budgeted writing card using only local data and the standard library."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import qa_manuscript as qa

MOVES = "abstract intro model theorem proof simulation discussion".split()


def estimate(text):
    ascii_part = text.encode("ascii", "ignore")
    return (len(ascii_part)+2)//3 + (len(text)-len(ascii_part))*3//2


def card(args):
    config = qa.profile(args.profile)
    draft = qa.read(args.draft) if args.draft else ""
    keywords = [s.strip().casefold() for s in re.split("[,，]", args.keywords) if s.strip()]
    text = "\n".join([*keywords, draft])
    lang = config["language"]

    def rank(row):
        forms = [row["zh_preferred"], row["en_preferred"], *row["zh_admitted"],
                 *row["en_admitted"], *re.findall("[A-Z]{2,}", row["abbr"])]
        score = 0
        for v in filter(bool, forms):
            pattern = qa.literal(v)
            if v.isascii():
                pattern = rf"(?<![a-z0-9]){pattern}(?![a-z0-9])"
            if v.casefold() in keywords:
                score = 1000
            elif re.search(pattern, text, re.I):
                score = max(score, 200+len(v))
            elif any(k in v.casefold() for k in keywords):
                score = max(score, 100)
            elif v in config["preferred"]:
                score = max(score, 10)
        if row["concept_id"]=="TERM-0187" and re.search(r"模数|\bmodulus\b",text,re.I):
            score = 1000
        return score

    def select(name):
        rows = [r for r in qa.records(name) if r["project_scope"] in config["scopes"]
                and (name=="terms" or r["rhetorical_move"]==args.move)]
        return sorted(rows, key=lambda r:(rank(r),r["status"]=="approved"), reverse=True)

    def pair(r):
        if r["concept_id"]=="TERM-0017" and config.get("policy",{}).get("估计","").startswith("本地"):
            return "本地估计="+r["en_preferred"]
        return r["zh_preferred"]+"="+r["en_preferred"]

    terms = select("terms")
    ids = {r["concept_id"] for r in terms if rank(r)>=100}
    groups = json.loads((qa.BASE/"disambiguation.json").read_text("utf8"))
    notes = [g.get("legacy",g)["推荐区分"] for g in groups if ids.intersection(g["concept_ids"])]
    risks = []
    for r in qa.records("anti_calque_rules"):
        if r["project_scope"] in config["scopes"]:
            hit = re.search(r["pattern"], text, re.I if r["lang"]=="en" else 0)
            risks.append((bool(hit), r["lang"]==lang,
                          (hit[0] if hit else r["bad_example"])+"→"+r["preferred_replacement"]))
    risks.sort(key=lambda x:x[:2], reverse=True)
    sections = {"术语":[pair(r) for r in terms[:10]],"辨析":notes,
                "搭配":[],"句式":[],"复核":[x[2] for x in risks[:5]]}
    for label, name, limit in [("搭配","collocations",8),("句式","phrasebank",5)]:
        sections[label] = [pair(r) if lang=="both" else r[lang+"_preferred"]
                           for r in select(name)[:limit]]
    result = {"profile":args.profile,"move":args.move,"guide":config["guide"],
              **{k:[] for k in sections}}

    def render():
        if args.format=="json":
            return json.dumps(result,ensure_ascii=False,separators=(",",":"))
        return "\n".join([args.profile+"/"+args.move+" "+config["guide"],
                          *(k+"："+" | ".join(result[k]) for k in sections if result[k])])

    if estimate(render()) > args.max_tokens:
        raise ValueError("Budget too small for profile")
    for key, n in [("术语",2),("复核",1),("辨析",1),("搭配",6),("句式",4),
                   ("复核",2),("术语",4),("搭配",2),("句式",1),("辨析",2),("术语",4),("复核",2)]:
        for _ in range(min(n,len(sections[key]))):
            result[key].append(" ".join(sections[key].pop(0).split()))
            if estimate(render()+"\n") > args.max_tokens:
                result[key].pop()
    return render()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile",choices=qa.PROFILES,default="global")
    p.add_argument("--move",choices=MOVES,default="abstract")
    p.add_argument("--keywords",default="")
    p.add_argument("--draft",type=Path)
    p.add_argument("--max-tokens",type=int,default=600,help="Approximate token budget")
    p.add_argument("--format",choices=["prompt","json"],default="prompt")
    p.add_argument("--compare-profiles", nargs=2, choices=qa.PROFILES)
    args=p.parse_args()
    if not args.compare_profiles:
        print(card(args))
        return
    a,b=args.compare_profiles
    def policy(name):
        cfg=qa.profile(name)
        return {"写作":cfg["guide"], **cfg.get("policy",{})}
    left,right=policy(a),policy(b)
    diff={k:[left.get(k,"按原稿"),right.get(k,"按原稿")] for k in dict.fromkeys([*left,*right])
          if left.get(k)!=right.get(k)}
    if args.format=="json":
        scopes=[qa.profile(name)["scopes"] for name in (a,b)]
        changes=[[{"term":r["bad_example"],"check":r["preferred_replacement"]} for r in qa.records("anti_calque_rules")
                  if r["project_scope"] in set(own)-set(other)] for own,other in (scopes,scopes[::-1])]
        print(json.dumps(dict(profiles=[a,b],differences=diff,removed=changes[0],added=changes[1]),ensure_ascii=False))
    else:
        print(f"核对项 | {a} | {b}")
        for key,values in diff.items():
            print(" | ".join([key,*values]))


if __name__ == "__main__":
    main()
