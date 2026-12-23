import pdfplumber,unicodedata,sys,json
def nz(s): return ''.join(unicodedata.normalize('NFKC',c) if '\u2e80'<=c<='\u2fdf' or '\uf900'<=c<='\ufaff' else c for c in s)
out=[]
with pdfplumber.open(sys.argv[1]) as pdf:
    for pn,p in enumerate(pdf.pages):
        ws=p.extract_words(extra_attrs=['fontname','size','non_stroking_color'],y_tolerance=4,x_tolerance=1.5,keep_blank_chars=True,use_text_flow=False)
        ws.sort(key=lambda w:(w['bottom'],w['x0']))
        L=[]
        for w in ws:
            mid=(w['top']+w['bottom'])/2
            if L and abs(L[-1]['mid']-mid)<5: L[-1]['w'].append(w)
            else: L.append({'mid':mid,'w':[w]})
        for l in L:
            w=sorted(l['w'],key=lambda w:w['x0'])
            out.append({'p':pn+1,'y':round(l['mid']),'w':[[round(x['x0']),round(x['x1']),nz(x['text']),x['fontname'].split('+')[-1],round(x['size'],1),str(x['non_stroking_color'])] for x in w]})
json.dump(out,open('/tmp/dh/lines.json','w'),ensure_ascii=False)
