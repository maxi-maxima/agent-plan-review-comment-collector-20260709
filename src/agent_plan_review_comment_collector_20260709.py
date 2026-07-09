#!/usr/bin/env python
import argparse, json, re, sys, pathlib
PATTERNS=[('blocker',re.compile(r'\b(BLOCKER|MUST FIX|DO NOT RUN)\b[:\- ]*(.*)',re.I)),('risk',re.compile(r'\b(RISK|SECURITY|PRIVACY)\b[:\- ]*(.*)',re.I)),('question',re.compile(r'\?\s*$')),('todo',re.compile(r'\b(TODO|FIXME|FOLLOWUP)\b[:\- ]*(.*)',re.I))]
def collect(text):
    out=[]
    for i,line in enumerate(text.splitlines(),1):
        s=line.strip(' -#\t')
        if not s: continue
        for kind,pat in PATTERNS:
            m=pat.search(s)
            if m:
                msg=(m.group(2).strip() if len(m.groups())>1 else s) or s
                out.append({'line':i,'type':kind,'comment':msg})
                break
    return out
def summarize(items):
    counts={k:0 for k in ['blocker','risk','question','todo']}
    for it in items: counts[it['type']]=counts.get(it['type'],0)+1
    return {'total':len(items),'counts':counts,'ready_to_run':counts.get('blocker',0)==0 and counts.get('risk',0)<=2}
def main(argv=None):
    p=argparse.ArgumentParser(description='Collect AI agent plan review comments')
    p.add_argument('file'); p.add_argument('--json',action='store_true')
    a=p.parse_args(argv); text=pathlib.Path(a.file).read_text(encoding='utf-8')
    items=collect(text); data={'summary':summarize(items),'comments':items}
    if a.json: print(json.dumps(data,indent=2))
    else:
        print(f"comments={data['summary']['total']} ready_to_run={data['summary']['ready_to_run']}")
        for it in items: print(f"L{it['line']} [{it['type']}] {it['comment']}")
if __name__=='__main__': main()
