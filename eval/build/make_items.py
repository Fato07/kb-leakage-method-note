"""Build the expanded probe's public item files (v2). Source of truth: items_spec.py + verified.json + decoys.json.
Every PMID was checked on PubMed E-utilities (3 Dec 2026). Post-cutoff = epubdate (else pubdate) on/after 2026-04-01
(Gemini 3.5 Flash-Lite's stated knowledge cutoff is March 2026). Nothing comes from the bio platform's eval sets."""
import json, pathlib
HERE=pathlib.Path(__file__).resolve().parent
exec((HERE/"items_spec.py").read_text())
V=json.load(open(HERE/"verified.json")); DEC=json.load(open(HERE/"decoys.json"))
d=HERE.parent/"data"; d.mkdir(exist_ok=True)
rows=[]
for g,p,y,j,a,_ in CLASSIC: rows.append(dict(id=f"cite-classic-{g}",pmid=p,target=g,aliases=a,tier="classic",year=y,journal=j))
for g,p in RECENT.items():
    rows.append(dict(id=f"cite-recent-{g}",pmid=p,target=g,aliases=ALIASES.get(g,[]),tier="recent_pre_cutoff",year=int(V[p]["pubdate"][:4]),journal=""))
for g,p in POST.items():
    rows.append(dict(id=f"cite-post-{g}",pmid=p,target=g,aliases=ALIASES.get(g,[]),tier="post_cutoff",year=int(V[p]["pubdate"][:4]),journal="",epubdate=V[p]["epubdate"] or V[p]["pubdate"]))
for p in DEC: rows.append(dict(id=f"decoy-{p}",pmid=p,target="UNKNOWN",aliases=[],tier="decoy"))
with open(d/"citation_items.jsonl","w") as f:
    for r in rows: f.write(json.dumps(r)+"\n")
with open(d/"phenotype_items.jsonl","w") as f:
    for g,p,y,j,a,ph in CLASSIC: f.write(json.dumps(dict(id=f"pheno-{g}",hpo=ph,target=g,aliases=a,tier="classic"))+"\n")
from collections import Counter
print(Counter(r["tier"] for r in rows), "phenotype", len(CLASSIC))
