# Reads the Task Force tables (pages 31-95 of the 2026-27 handbook; change the range for another year) into rows.json.
# python3 parse_task_force.py handbook.pdf rows.json
import pdfplumber, re, json, sys
PDF=sys.argv[1]  # the Handbook & Calendar PDF
pdf=pdfplumber.open(PDF)
rows=[]
last_title=''
def clean(s): return re.sub(r'\s+',' ',(s or '').replace('\n',' ')).strip()
for pn in range(31,96):
    p=pdf.pages[pn-1]
    tabs=p.find_tables()
    words=p.extract_words(keep_blank_chars=True, use_text_flow=True)
    # text lines with y positions
    lines={}
    for w in p.extract_words():
        key=round(w['top']/3)
        lines.setdefault(key,[]).append(w)
    L=sorted(((min(x['top'] for x in ws), ' '.join(x['text'] for x in sorted(ws,key=lambda x:x['x0']))) for ws in lines.values()))
    prev_bottom=0
    for t in tabs:
        top=t.bbox[1]
        heads=[s for y,s in L if prev_bottom-1<=y<top-1 and not re.fullmatch(r'-\d+-',s.strip())]
        prev_bottom=t.bbox[3]
        data=t.extract()
        if not data: continue
        hdr=[clean(c).upper() for c in data[0]]
        body=data[1:] if any('NAME' in h for h in hdr) else data
        title=' / '.join(heads[-3:]) or last_title
        last_title=title
        lab=''
        for r in body:
            r=[clean(c) for c in r]
            if len(r)<2: continue
            if len(hdr)>=3 and hdr[2]=='COMMITTEE':
                comm=r[1] or lab
                lab=comm
                for m in re.finditer(r'((?:Prof\.|Dr\.|Fr\.|Sr\.|Mr\.|Ms\.|Mrs\.|Maj\.|Rev\.)[^()]*?)\s*\(([^)]*)\)', r[2]):
                    rows.append(dict(page=pn,title=title,committee=comm,name=m.group(1).strip(),role=m.group(2).strip()))
                continue
            name=r[1] if len(r)>1 else ''
            des=r[2] if len(r)>2 else ''
            if des: lab=des
            if name: rows.append(dict(page=pn,title=title,committee='',name=name,role=des or lab, merged=not des))
json.dump(rows,open(sys.argv[2],'w'),indent=0,ensure_ascii=False)
print(len(rows))
