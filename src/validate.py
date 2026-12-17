"""Evaluate versioned typed detection rules over labeled synthetic events."""
import argparse,json
from pathlib import Path
from collections import Counter
def match(rule,event):
    if rule["technique"]!=event["technique"]:return False
    if not all(k in event and event[k]==v for k,v in rule["equals"].items()):return False
    if any(k in event and event[k]==v for k,v in rule["exclude"].items()):return False
    for k,v in rule["minimum"].items():
        value=event.get(k)
        if not isinstance(value,(int,float)) or isinstance(value,bool) or value<v:return False
    return True
def validate_rules(rules):
    seen=set()
    for r in rules:
        if set(r)!={"id","technique","equals","minimum","exclude"}:raise ValueError("Invalid rule schema")
        if r["id"] in seen:raise ValueError("Duplicate rule ID")
        seen.add(r["id"])
        if not all(isinstance(r[k],dict) for k in ("equals","minimum","exclude")):raise ValueError("Invalid clauses")
        if any(not isinstance(v,(int,float)) or isinstance(v,bool) for v in r["minimum"].values()):raise ValueError("Invalid threshold")
def metrics(rows):
    c=Counter(r["outcome"] for r in rows);tp,fp,fn,tn=(c[x] for x in ("TP","FP","FN","TN"))
    def ratio(a,b):return round(a/b,4) if b else None
    return {"tp":tp,"fp":fp,"fn":fn,"tn":tn,"precision":ratio(tp,tp+fp),"recall":ratio(tp,tp+fn)}
def evaluate(events,rules):
    validate_rules(rules)
    rows=[];seen=set()
    for e in events:
        if e["id"] in seen:raise ValueError("Duplicate event ID")
        seen.add(e["id"])
        if type(e["expected_alert"]) is not bool:raise ValueError("Expected boolean label")
        matching=[r["id"] for r in rules if match(r,e)]
        actual=bool(matching);expected=e["expected_alert"]
        outcome="TP" if actual and expected else "FP" if actual else "FN" if expected else "TN"
        rows.append(dict(id=e["id"],technique=e["technique"],expected=expected,actual=actual,
                         matching_rules=matching,outcome=outcome))
    techniques=sorted({e["technique"] for e in events})
    return {"summary":metrics(rows),"by_technique":{t:metrics([r for r in rows if r["technique"]==t]) for t in techniques},"events":rows}
def load_events(path):return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
def generate(events,baseline,tuned,out):
    old,new=evaluate(events,baseline),evaluate(events,tuned)
    out.mkdir(parents=True,exist_ok=True)
    (out/"validation.json").write_text(json.dumps({"baseline":old,"tuned":new},indent=2)+"\n")
    lines=["# Purple Team validation","","Labeled synthetic test data; not production SIEM accuracy.","",
           "| Metric | Baseline | Tuned |","|---|---:|---:|"]
    for k,v in old["summary"].items():lines.append(f"| {k.upper()} | {v} | {new['summary'][k]} |")
    lines += ["","## Technique-level regression","", "| ATT&CK | Baseline FN | Baseline FP | Tuned FN | Tuned FP |","|---|---:|---:|---:|---:|"]
    for t,b in old["by_technique"].items():
        n=new["by_technique"][t];lines.append(f"| {t} | {b['fn']} | {b['fp']} | {n['fn']} | {n['fp']} |")
    lines += ["","## Changes","- Lowered repeated-failure marker threshold and excluded the approved fixture source.","- Added approved-context checks for interpreter and directory markers.","- Added an unexpected-zone authentication rule.","","## Remaining gaps","Independent holdout data and real authorized telemetry are not supplied. Validate exceptions and drift before deployment."]
    (out/"validation-report.md").write_text("\n".join(lines)+"\n")
    return old,new
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("events",type=Path);p.add_argument("baseline",type=Path);p.add_argument("tuned",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    b,t=generate(load_events(a.events),json.loads(a.baseline.read_text()),json.loads(a.tuned.read_text()),a.out)
    print(f"Baseline: {b['summary']}; tuned: {t['summary']}")
if __name__=="__main__":main()
