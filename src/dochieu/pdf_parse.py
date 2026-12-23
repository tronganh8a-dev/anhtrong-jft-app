import json,re
L=json.load(open('/tmp/dh/lines.json'))
def join(ws):
    s='';px=None
    for w in ws:
        if px is not None and w[0]-px>2.2 and not s.endswith(' '): s+=' '
        s+=w[2];px=w[1]
    return re.sub(r'\s+',' ',s).strip()
def red(c): return c.startswith('(0.76')
def cat(a,b):
    if not a: return b
    jp=lambda ch: ord(ch)>=0x3000
    return a+('' if jp(a[-1]) and jp(b[0]) else ' ')+b
Q=[];de=None;q=None;sec=None
for l in L:
    if l['p']<3: continue
    w=l['w'];t=join(w)
    c=w[0][5]
    if not t: continue
    if len(w)==1 and t.isdigit() and l['y']>800: continue
    m=re.match(r'^Đề (\d+) ?読解',t)
    if m and c.startswith('(1.0'): de=int(m.group(1));continue
    m=re.match(r'^Câu (\d+)\s*(.*)$',t)
    if m and c.startswith('(1.0'):
        q={'de':de,'n':int(m.group(1)),'qt':m.group(2),'ans':'','dh':'','gt':'','tv':[],'ct':[],'page':l['p']};Q.append(q);sec=None;continue
    if q is None: continue
    if t.startswith('Đáp án đúng'): q['ans']=t.split(':',1)[1].strip();continue
    if red(c) and t[0] in '①②③④': sec='①②③④'.index(t[0])+1;continue
    if sec is None:
        if not q['ans']: q['qt']=cat(q['qt'],t)
        continue
    if sec==1: q['dh']=cat(q['dh'],t)
    elif sec==2: q['gt']=cat(q['gt'],t)
    elif sec==3:
        hv=[x for x in w if x[5].startswith('(0.051, 0.35')]
        jpw=[x for x in w if ('Klee' in x[3] or 'NotoSans' in x[3]) and x not in hv]
        jx=max([x[1] for x in jpw],default=0)
        vi=[x for x in w if x not in hv and x not in jpw and x[0]>=(hv[-1][1] if hv else jx)]
        parts=[[]]
        for x in jpw:
            if parts[-1] and x[0]-parts[-1][-1][1]>6: parts.append([])
            parts[-1].append(x)
        word=join(parts[0]) if parts[0] else ''
        rd=join([x for p in parts[1:] for x in p]) if len(parts)>1 else ''
        cols=[word,rd,join(hv),join(vi)]
        rest=[x for x in w if x not in hv and x not in jpw and x not in vi]
        if rest: print('REST',q['n'],join(rest))
        if not cols[3] and not cols[0] and q['tv']:
            for i in range(4):
                if cols[i]: q['tv'][-1][i]=cat(q['tv'][-1][i],cols[i])
        else: q['tv'].append(cols)
    elif sec==4:
        size=w[0][4]
        if t.startswith('Lưu ý') and size<8:
            if q['ct']: q['ct'][-1]['note']=cat(q['ct'][-1]['note'],re.sub(r'^Lưu ý:?\s*','',t))
        elif size<8:
            q['ct'][-1]['note']=cat(q['ct'][-1]['note'],t)
        elif c.startswith('(0.2, 0.286'):
            if q['ct']: q['ct'][-1]['ex']=cat(q['ct'][-1]['ex'],t)
        else:
            if q['ct'] and not q['ct'][-1]['ex']: q['ct'][-1]['p']=cat(q['ct'][-1]['p'],t)
            else: q['ct'].append({'p':t,'ex':'','note':''})
json.dump(Q,open('/tmp/dh/q.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(Q),Counter(x['de'] for x in Q))
for x in Q:
    bad=[k for k in ('ans','dh','gt','tv','ct') if not x[k]]
    bad+=['tvrow' for r in x['tv'] if not (r[0] and r[1] and r[3])][:1]+['noex' for g in x['ct'] if not g['ex']][:1]
    if bad: print(x['de'],x['n'],x['page'],bad,[r for r in x['tv'] if not(r[0] and r[1] and r[3])][:3],[g for g in x['ct'] if not g['ex']][:2])
print(json.dumps(Q[0],ensure_ascii=False))
