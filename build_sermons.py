import csv, json, re, os
HERE=os.path.dirname(os.path.abspath(__file__))
from collections import Counter
import openpyxl
E=json.load(open(os.path.join(HERE,'editions_old.json')))
_wb=openpyxl.load_workbook(os.path.join(HERE,'source-register-2026-12.xlsx'))
_rows=list(_wb['Register-Sortable'].iter_rows(values_only=True))
hdr=[('' if v is None else str(v)) for v in _rows[2][0:]]
data=[[str(i)]+['' if v is None else str(v) for v in row] for i,row in enumerate(_rows[3:],4)]
notes={}
for row in _wb['Register Notes'].iter_rows(values_only=True):
    if row[0] and re.match(r'^[BEGN]\d+$', str(row[0])): notes[str(row[0])]=row[1]
idx={h:i+1 for i,h in enumerate(hdr)}
ns={}; exec(open(os.path.join(HERE,'build_calendar_map.py')).read(), ns)
CAL=[list(x) for x in ns['CAL']]
# new occasions in the new register, appended after the existing 'Other occasions'
NEWDAYS=[("catech","Catechism Sermon","Other occasions",["Catechism Sermon"]),
 ("dying","Communion Sermon for the Dying","Other occasions",["Communion Sermon for the Dying"]),
 ("posconfirm","Possibly a Confirmation Sermon","Other occasions",["Possibly a Confirmation Sermon"]),
 ("sermon","Sermon","Other occasions",["Sermon"]),
 ("excerpts","Sermon Excerpts","Other occasions",["Sermon Excerpts"]),
 ("oscar","Day of Mourning for King Oscar I","Other occasions",["Day of Mourning for King Oscar I"])]
for c in NEWDAYS: CAL.append(list(c))
RAW={}
SKIPPED=[]
for cid,name,season,raws in CAL:
    for x in raws: RAW[x]=cid

def split_paren(s):
    # split 'A (B, C)' into ['A','B','C'] respecting nested parens
    s=s.strip()
    if not s.endswith(')'): return [s]
    depth=0; start=None
    for j in range(len(s)-1,-1,-1):
        if s[j]==')': depth+=1
        elif s[j]=='(':
            depth-=1
            if depth==0: start=j; break
    if start is None or start==0: return [s]
    head=s[:start].strip(); inner=s[start+1:-1]
    parts=[]; depth=0; cur=''
    for ch in inner:
        if ch=='(' : depth+=1
        if ch==')': depth-=1
        if ch==',' and depth==0:
            parts.append(cur.strip()); cur=''
        else: cur+=ch
    if cur.strip(): parts.append(cur.strip())
    return [head]+parts

def day_ids(raw):
    if not raw.strip(): return []
    if raw in RAW: return [RAW[raw]]
    ids=[]
    for p in split_paren(raw):
        if p not in RAW:
            SKIPPED.append(p); continue
        if RAW[p] not in ids: ids.append(RAW[p])
    return ids

def norm_ref(code, v):
    v=re.sub(r'\s+',' ',v.strip())
    # qualifiers: '21( E)' / '73( B)' / '007(E)' -> '21 (E)'
    v=re.sub(r'\s*\(\s*([BEM])\s*\)', r' (\1)', v)
    if code=='AB':
        v=re.sub(r'^(\d+)B$', r'\1 (B)', v)
    # strip leading zeros of the leading number (keep FR/F/IA volume-style forms as printed except zeros)
    v=re.sub(r'^0+(\d)', r'\1', v)
    if code in ('F','IA'):
        v=re.sub(r'\s+\(', '(', v)
    return v

def split_refs(code, v):
    v=v.strip()
    if not v: return []
    parts=[p.strip() for p in v.split(',') if p.strip()]
    out=[]
    for p in parts:
        if code=='FR' and re.fullmatch(r'\d+', p) and out and ':' in out[-1]:
            vol=out[-1].split(':')[0]
            p=vol+':'+p
        out.append(norm_ref(code,p))
    return out

# edition list in dropdown order
OLD={e['code']:e for e in E}
def ed(code, lang, title, yr, n, name, by='', page=False):
    d={"code":code,"lang":lang,"title":title,"yr":yr,"n":n,"name":name,"by":by}
    if page: d['page']=1
    return d
EDS=[
 dict(OLD['III*']), dict(OLD['III']), dict(OLD['IV']), dict(OLD['V']),
 ed('NP*','English','New Postilla','2023/2026',93,'New Postilla 2023/2026'),
 ed('NP','English','New Postilla','1925/1960/2001',97,'New Postilla 1925-2001'),
 ed('H','English','House Postilla Sermons','1894/1939, addition 1986/2002',24,'House Postilla Sermons',page=True),
 ed('F','English','The Fathers Voice I–III','1992/1998/2007',21,'The Fathers Voice I-III'),
 ed('LP','English','The Little Postilla','2010',32,'The Little Postilla'),
 dict(OLD['SI-III']),
 dict(OLD['PI-II'], code='PI-II2'),
 ed('IA','Finnish','Isän Ääni','',17,'Isän Ääni'),
 dict(OLD['SW']), dict(OLD['FR']), dict(OLD['B']), dict(OLD['P']),
 ed('PI-II','Swedish & Norwegian','Postilla, Biblioteca Laestadiana','2026',266,'Postilla (Biblioteca Laestadiana)','Biblioteca Laestadiana'),
 dict(OLD['RRS']), dict(OLD['AB']), dict(OLD['PW']), dict(OLD['JH']), dict(OLD['Sp']), dict(OLD['Pr']), dict(OLD['Spr']), dict(OLD['Ju']),
]
COL={'PI-II2':'PI-II2'}
sermons=[]
for i,r in enumerate(data):
    refs={}
    for e in EDS:
        c=e['code']
        vals=split_refs(c, r[idx[c]])
        if vals: refs[c]=vals
    t=[]
    for x in (r[28], r[29]):
        x=x.strip()
        if x and x not in t: t.append(x)
    raw=r[30].strip()
    n=[k.strip() for k in r[31].split(',') if k.strip()]
    sermons.append({"i":i,"r":refs,"t":t,"c":[raw] if raw else [],"n":n,"d":day_ids(raw),"row":int(r[0])})
print('skipped parts', Counter(SKIPPED))
print(len(sermons), len(EDS), len(CAL))
print(Counter(k for s in sermons for k in s['r']))

def js(x): return json.dumps(x, ensure_ascii=False)
cal=[{"id":c[0],"name":c[1],"season":c[2]} for c in CAL]
out="/* Generated from 'Sermon Register - Sortable' spreadsheet (Register-Sortable sheet, modified 2026-12-17), Old Apostolic Lutheran Church. Built by build_sermons.py */\n"
out+="window.EDITIONS="+js(EDS)+";\n"
out+="window.CALENDAR="+js(cal)+";\n"
out+="window.NOTES="+js(notes)+";\n"
out+="window.SERMONS="+js([{k:v for k,v in s.items() if k!='row'} for s in sermons])+";\n"
open(os.path.join(HERE,'sermons.js'),'w').write(out)
