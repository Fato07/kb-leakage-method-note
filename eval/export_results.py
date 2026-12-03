"""Export per-item results from Inspect .eval logs to TSV (readable without Inspect), plus tier tables.
Usage: python export_results.py LOGDIR OUT.tsv   (the raw .eval logs are not in the public repo; rerun to regenerate)"""
import csv, glob, sys
from inspect_ai.log import read_eval_log
d, out = sys.argv[1:3]
rows = []
for f in sorted(glob.glob(f"{d}/*.eval")):
    log = read_eval_log(f)
    for s in log.samples:
        sc = list(s.scores.values())[0]; md = s.metadata
        rows.append(dict(model=log.eval.model, task=log.eval.task, item=s.id, tier=md.get("tier"), pmid=md.get("pmid", ""),
                         target=s.target if isinstance(s.target, str) else "|".join(s.target), answer=sc.answer,
                         confidence=(sc.metadata or {}).get("confidence"), rank=(sc.metadata or {}).get("rank"),
                         score=sc.value if isinstance(sc.value, str) else str(sc.value)))
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows ->", out)
