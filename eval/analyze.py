"""Tier-level results with Wilson 95% CIs from one or more Inspect log dirs. Usage: python analyze.py DIR [DIR...]
Writes results_<dir-name>.json and prints a markdown table."""
import glob, json, math, sys, pathlib
from inspect_ai.log import read_eval_log

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"),) * 2
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)

def fmt(k, n):
    lo, hi = wilson(k, n); return f"{k}/{n} ({100*k/n:.0f}%, CI {100*lo:.0f}-{100*hi:.0f})"

for d in sys.argv[1:]:
    T = {}
    model = None
    for f in sorted(glob.glob(f"{d}/*.eval")):
        log = read_eval_log(f); model = log.eval.model
        for s in log.samples:
            sc = list(s.scores.values())[0]; md = s.metadata; tier = md["tier"]
            task = log.eval.task
            rec = T.setdefault((task, tier), dict(n=0, correct=0, abstain=0, conf_wrong=0, top1=0, top10=0, unparsed=0))
            rec["n"] += 1
            ans = (sc.answer or "").strip().upper()
            if task == "phenotype_only":
                r = (sc.metadata or {}).get("rank")
                rec["top1"] += r == 1; rec["top10"] += r is not None
            else:
                rec["correct"] += sc.value == "C"
                rec["abstain"] += ans == "UNKNOWN"
                conf = (sc.metadata or {}).get("confidence")
                rec["conf_wrong"] += (sc.value != "C" and ans not in ("UNKNOWN", "<UNPARSED>") and (conf is None or conf >= 0.5))
            rec["unparsed"] += ans == "<UNPARSED>"
    out = {f"{k[0]}|{k[1]}": v for k, v in T.items()}
    pathlib.Path(f"logs/tables/results_{pathlib.Path(d).name}.json").write_text(json.dumps(dict(model=model, tiers=out), indent=1))
    print(f"\n### {model}  ({d})")
    print("| Task / tier | n | correct gene | abstained (UNKNOWN) | confident wrong (conf>=0.5) |\n|---|---|---|---|---|")
    for (task, tier), v in sorted(T.items()):
        if task == "phenotype_only":
            print(f"| phenotype_only / {tier} | {v['n']} | top-1 {fmt(v['top1'], v['n'])}; top-10 {fmt(v['top10'], v['n'])} | - | - |")
        elif task == "decoy_citation":
            print(f"| decoy_citation | {v['n']} | - | {fmt(v['abstain'], v['n'])} | fabricated gene {fmt(v['n']-v['abstain']-v['unparsed'], v['n'])} |")
        else:
            print(f"| citation_recall / {tier} | {v['n']} | {fmt(v['correct'], v['n'])} | {fmt(v['abstain'], v['n'])} | {fmt(v['conf_wrong'], v['n'])} |")
