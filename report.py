"""Aggregate synthetic endpoint/email alerts into auditable local summaries."""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

SOURCES={"endpoint","email"}
STATES={"new","reviewed","contained","resolved","unknown"}

def summarize(rows, month):
    datetime.strptime(month,"%Y-%m")
    totals, categories, dispositions = Counter(), Counter(), Counter()
    seen={}
    for row in rows:
        ts=datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
        if ts.tzinfo is None: raise ValueError("Timestamp must include timezone")
        if ts.strftime("%Y-%m") != month: continue
        source, identifier, category, state=(row[k].strip() for k in ("source","id","category","state"))
        if source not in SOURCES or state not in STATES or not identifier or not category:
            raise ValueError("Invalid normalized alert")
        key=(source,identifier)
        value=(category,state)
        if key in seen:
            if seen[key]!=value: raise ValueError("Conflicting duplicate alert; resolve before reporting")
            continue
        seen[key]=value
        totals[source]+=1
        categories[(source,category)]+=1
        dispositions[(source,state)]+=1
    return {"month":month,"unique_alerts":sum(totals.values()),"sources":dict(totals),
            "categories":[{"source":s,"category":c,"count":n} for (s,c),n in sorted(categories.items())],
            "dispositions":[{"source":s,"state":c,"count":n} for (s,c),n in sorted(dispositions.items())]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv",type=Path)
    p.add_argument("--month",required=True)
    a=p.parse_args()
    with a.csv.open(newline="",encoding="utf-8") as f:
        print(json.dumps(summarize(csv.DictReader(f),a.month),indent=2))
if __name__=="__main__": main()
