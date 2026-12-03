"""Verify every landmark / recent / post-cutoff PMID against PubMed and sample + verify decoy IDs.
Outputs verified.json (pmid -> pubdate, epubdate, title, pubtype) and decoys.json."""
import json, random, time, urllib.request, csv, re
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="
def summ(ids):
    time.sleep(0.4); return json.load(urllib.request.urlopen(B+",".join(ids),timeout=40))["result"]
exec(open("items_spec.py").read())  # defines CLASSIC, RECENT, POST
ids=[x[1] for x in CLASSIC]+RECENT_IDS+POST_IDS
out={}
for i in range(0,len(ids),100):
    r=summ(ids[i:i+100])
    for p in ids[i:i+100]:
        e=r.get(p,{})
        out[p]={"pubdate":e.get("pubdate"),"epubdate":e.get("epubdate"),"title":e.get("title"),"pubtype":e.get("pubtype"),"error":e.get("error")}
json.dump(out,open("verified.json","w"),indent=1)
bad=[p for p,v in out.items() if v["error"] or not v["title"]]
print("verified",len(out),"bad",bad)
rng=random.Random(2026); dec=[]
while len(dec)<30:
    cand=[str(rng.randint(44_000_000,59_999_999)) for _ in range(30)]
    r=summ(cand)
    dec+= [c for c in cand if "error" in r.get(c,{}) or c not in r or not r[c].get("title")]
dec=dec[:30]
json.dump(dec,open("decoys.json","w"))
print("decoys",len(dec))
