import json,time,urllib.parse,urllib.request
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u): time.sleep(0.4); return json.load(urllib.request.urlopen(u,timeout=30))
Q={"BRCA1":"strong candidate breast ovarian cancer susceptibility gene BRCA1[ti] AND 1994[dp]",
"TP53":"germ line p53 mutations familial syndrome breast cancer sarcomas[ti] AND 1990[dp]",
"SHH":"Sonic Hedgehog gene cause holoprosencephaly[ti] AND 1996[dp]",
"TBX5":"TBX5 Holt-Oram syndrome mutations[ti] AND 1997[dp]",
"JAG1":"Alagille syndrome mutations Jagged1[ti] AND 1997[dp]",
"CHD7":"chromodomain gene family cause CHARGE syndrome[ti]",
"PTEN":"PTEN putative protein tyrosine phosphatase gene mutated brain breast prostate cancer[ti]",
"LMNA":"lamin A/C Emery-Dreifuss muscular dystrophy autosomal dominant[ti] AND 1999[dp]",
"SOX9":"campomelic dysplasia autosomal sex reversal SRY-related gene[ti]",
"MLH1":"hMLH1 hereditary nonpolyposis colon cancer mutation[ti] AND 1994[dp]",
"APC":"familial adenomatous polyposis coli gene identification characterization[ti] AND 1991[dp]",
"VHL":"von Hippel-Lindau disease tumor suppressor gene identification[ti] AND 1993[dp]",
"RB1":"retinoblastoma susceptibility gene cloning identification sequence[ti] AND 1987[dp]",
"SLC26A4":"Pendred syndrome putative sulphate transporter gene[ti]",
"AIRE":"APECED gene positional cloning autoimmune polyendocrinopathy[ti] AND 1997[dp]",
"FOXP2":"forkhead-domain gene mutated severe speech language disorder[ti]",
"HFE":"novel MHC class I-like gene mutated hereditary haemochromatosis[ti]",
"PRSS1":"hereditary pancreatitis mutation cationic trypsinogen gene[ti]",
"EYA1":"branchio-oto-renal syndrome EYA1 human homologue Drosophila eyes absent[ti]",
}
for g,t in Q.items():
    ids=get(B+"esearch.fcgi?db=pubmed&retmode=json&retmax=3&term="+urllib.parse.quote(t))["esearchresult"]["idlist"]
    if not ids: print(g,"NONE"); continue
    r=get(B+"esummary.fcgi?db=pubmed&retmode=json&id="+",".join(ids))["result"]
    for i in ids: print(g,i,r[i]["pubdate"][:4],r[i]["source"],"|",r[i]["title"][:105],"|",",".join(r[i]["pubtype"])[:30])
