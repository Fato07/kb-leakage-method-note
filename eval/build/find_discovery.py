"""Find gene-discovery papers on PubMed by date window; gene symbol parsed from title ('... variants in GENE cause ...').
Writes candidates to cand_<tag>.tsv for manual review. Public E-utilities only."""
import json, re, sys, time, urllib.parse, urllib.request
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    time.sleep(0.4); return json.load(urllib.request.urlopen(u, timeout=40))
tag, mind, maxd = sys.argv[1:4]
term = '(("variants in"[ti] OR "mutations in"[ti] OR "variants in the"[ti] OR "variant in"[ti] OR "deficiency"[ti] OR "pathogenic variants"[ti]) AND (cause[ti] OR causes[ti] OR "lead to"[ti] OR underlie[ti] OR "associated with"[ti] OR "responsible for"[ti]) AND (disorder[ti] OR syndrome[ti] OR disease[ti] OR epilepsy[ti] OR dysplasia[ti] OR ataxia[ti] OR neuropathy[ti] OR myopathy[ti] OR encephalopathy[ti])) AND journal article[pt] NOT review[pt] NOT mice[ti] NOT mouse[ti] NOT cohort[ti]'
ids = get(B+"esearch.fcgi?db=pubmed&retmode=json&retmax=400&datetype=pdat&mindate=%s&maxdate=%s&term=%s"%(mind,maxd,urllib.parse.quote(term)))["esearchresult"]["idlist"]
print(len(ids),"ids",file=sys.stderr)
rx=re.compile(r"(?:variants|mutations|variation|alterations) (?:in|of|affecting) ([A-Z][A-Z0-9]{1,9}(?:-[A-Z0-9]+)?)(?:[,;]| cause| lead| underlie| are| result| impair| disrupt| define| link)", re.I)
rows=[]
for i in range(0,len(ids),100):
    r=get(B+"esummary.fcgi?db=pubmed&retmode=json&id="+",".join(ids[i:i+100]))["result"]
    for p in r["uids"]:
        t=r[p]["title"]; m=rx.search(t)
        if m and m.group(1).isupper():
            rows.append((p,m.group(1),r[p]["pubdate"],r[p]["source"],t))
open(f"cand_{tag}.tsv","w").write("\n".join("\t".join(x) for x in rows))
print(len(rows),"candidates",file=sys.stderr)
