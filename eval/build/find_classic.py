import json,time,urllib.parse,urllib.request
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u): time.sleep(0.4); return json.load(urllib.request.urlopen(u,timeout=30))
Q={"BRCA1":"A strong candidate for the breast and ovarian cancer susceptibility gene BRCA1",
"TP53":"Germ line p53 mutations in a familial syndrome of breast cancer, sarcomas, and other neoplasms",
"SHH":"Mutations in the human Sonic Hedgehog gene cause holoprosencephaly",
"TBX5":"Mutations in human TBX5 cause limb and cardiac malformation in Holt-Oram syndrome",
"JAG1":"Alagille syndrome is caused by mutations in human Jagged1",
"CHD7":"Mutations in a new member of the chromodomain gene family cause CHARGE syndrome",
"PTEN":"PTEN, a putative protein tyrosine phosphatase gene mutated in human brain, breast, and prostate cancer",
"LMNA":"Mutations in the gene encoding lamin A/C cause autosomal dominant Emery-Dreifuss muscular dystrophy",
"SOX9":"Campomelic dysplasia and autosomal sex reversal caused by mutations in an SRY-related gene",
"RET":"Point mutations affecting the tyrosine kinase domain of the RET proto-oncogene in Hirschsprung's disease",
"PAX6":"Positional cloning and characterization of a paired box- and homeobox-containing gene from the aniridia region",
"MLH1":"Mutation in the DNA mismatch repair gene homologue hMLH1 is associated with hereditary non-polyposis colon cancer",
"APC":"Identification and characterization of the familial adenomatous polyposis coli gene",
"VHL":"Identification of the von Hippel-Lindau disease tumor suppressor gene",
"RB1":"Human retinoblastoma susceptibility gene: cloning, identification, and sequence",
"GBA":"Gaucher disease glucocerebrosidase mutations",
"HBB":"beta-thalassemia mutations",
"SLC26A4":"Pendred syndrome is caused by mutations in a putative sulphate transporter gene (PDS)",
"COL1A1":"Osteogenesis imperfecta mutations in COL1A1 glycine substitution",
"AIRE":"Positional cloning of the APECED gene",
"EDA":"A novel putative transmembrane protein encoded by ectodysplasin hypohidrotic ectodermal dysplasia gene",
"FOXP2":"A forkhead-domain gene is mutated in a severe speech and language disorder",
"CDKL5":"Mutations in the cyclin-dependent kinase-like 5 gene (CDKL5/STK9) cause an X-linked epileptic encephalopathy",
"SCN5A":"SCN5A mutations associated with an inherited cardiac arrhythmia, long QT syndrome",
"HFE":"A novel MHC class I-like gene is mutated in patients with hereditary haemochromatosis",
"SPINK1":"Mutations in the pancreatic secretory trypsin inhibitor gene (PSTI) hereditary pancreatitis",
"PRSS1":"Hereditary pancreatitis is caused by a mutation in the cationic trypsinogen gene",
"WT1":"Homozygous deletion in Wilms tumours of a zinc-finger gene identified by chromosome jumping",
"EYA1":"Branchio-oto-renal syndrome is caused by mutations in EYA1",
"TGFBR2":"Loeys-Dietz syndrome mutations in TGFBR1 and TGFBR2",
}
for g,t in Q.items():
    ids=get(B+"esearch.fcgi?db=pubmed&retmode=json&retmax=3&term="+urllib.parse.quote(t))["esearchresult"]["idlist"]
    if not ids: print(g,"NONE"); continue
    r=get(B+"esummary.fcgi?db=pubmed&retmode=json&id="+",".join(ids))["result"]
    for i in ids: print(g,i,r[i]["pubdate"][:4],r[i]["source"],"|",r[i]["title"][:105],"|",",".join(r[i]["pubtype"])[:40])
