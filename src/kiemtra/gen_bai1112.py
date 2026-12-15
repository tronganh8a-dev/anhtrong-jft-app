#!/usr/bin/env python3
# Bài kiểm tra Bài 11–12 初級1 (chấm điểm + bảng xếp hạng qua kiemtra.js). Dữ liệu: public/app/data/docs.js
import json, re, random, html, os, glob
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
s = open(R + 'public/app/data/docs.js', encoding='utf-8').read()
D = json.loads(s[s.index('=') + 1:s.rindex(';')])
st = lambda x: re.sub('<rt>.*?</rt>|<[^>]+>', '', x)
E = lambda x: html.escape(x or '', quote=False)
rnd = random.Random(1112)

def mk(q, correct, dis, ex):
    o = [correct] + [d for d in dis if d != correct][:3]
    idx = list(range(len(o))); rnd.shuffle(idx)
    return dict(q=q, o=[o[i] for i in idx], a=idx.index(0), ex=ex)

# 1) Từ vựng Bài 11–12: nghĩa tiếng Việt → chọn cách đọc đúng
V = [w for w in D['vocab']['初級1'] if w['b'] in (11, 12) and len(w['r']) <= 12 and w.get('vi')]
rnd.shuffle(V)
V = list({w['vi']: w for w in V}.values())
pool_r = [w['r'] for w in D['vocab']['初級1'] if w['b'] in (11, 12, 10, 9)]
vq = []
for w in V[:10]:
    dis = [x for x in pool_r if x != w['r'] and abs(len(x) - len(w['r'])) <= 2]
    rnd.shuffle(dis)
    vq.append(mk(f'<div class="mean">「{E(w["vi"])}」</div>', w['r'], dis[:3],
                 f'<b class="jp">{w["wr"]}</b> – {E(w["vi"])} (Bài {w["b"]})'))

# 2) Chữ Hán: chọn cách đọc của từ có chữ Hán trong Bài 11–12
K = [w for w in V if w['wr'] != w['r'] and w.get('rd')]
kq = []
for w in K[:6]:
    ex = w.get('ex')
    sent = (ex[0]['jp'] if isinstance(ex, list) and ex and isinstance(ex[0], dict) else (ex if isinstance(ex, str) else None)) or w['wr']
    sent = st(sent).replace(w['wr'], f'<u>{w["wr"]}</u>', 1)
    dis = [x for r in pool_r for x in [r] if x != w['r']]
    rnd.shuffle(dis)
    kq.append(mk(f'<div class="sent jp">{sent}</div>', w['r'], dis[:3],
                 f'<b class="jp">{w["wr"]}</b> – {E(w["vi"])}'))

# 3) Ngữ pháp Bài 11–12 (câu trắc nghiệm có sẵn trong giáo trình app)
G = [p for p in D['gram']['初級1'] if p['bai'] in (11, 12)]
GQ = [q for p in G for q in p.get('qz', [])[1:]]
rnd.shuffle(GQ)
gq = []
for q in GQ[:8]:
    idx = list(range(len(q['o']))); rnd.shuffle(idx)
    gq.append(dict(q=f'<div class="sent jp">{q["q"]}</div>'.replace('B：', '<br>B：'),
                   o=[q['o'][j] for j in idx], a=idx.index(q['a']), ex=q['ex']))

T = dict(id='bai1112', title='Kiểm tra Bài 11–12', sub='Từ vựng · Chữ Hán · Ngữ pháp — 初級1 Bài 11–12',
         secs=[dict(name='Từ vựng', ins='Từ tiếng Nhật nào có nghĩa như sau? Chọn cách đọc đúng.', qs=vq),
               dict(name='Chữ Hán', ins='Chọn cách đọc đúng của từ được gạch chân.', qs=kq),
               dict(name='Ngữ pháp', ins='Chọn đáp án đúng.', qs=gq)])

KEYD = dict(title=T['title'], secs=[dict(name=x['name'], n=len(x['qs'])) for x in T['secs']],
            key=[dict(a=q['a'], ex=q['ex']) for x in T['secs'] for q in x['qs']],
            qs=[re.sub('<rt>.*?</rt>|<[^>]+>', '', q['q']).strip() for x in T['secs'] for q in x['qs']])
os.makedirs(R + 'kiemtra', exist_ok=True)
json.dump(KEYD, open(R + f'kiemtra/{T["id"]}.json', 'w'), ensure_ascii=False, indent=0)
ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(R + 'kiemtra/*.json'))
open(R + 'kiemtra/tests.js', 'w').write('// SINH RA bởi src/kiemtra/gen_bai1112.py và gen.py — đáp án (KHÔNG nằm trong public/)\n' + ''.join(f"import t{i} from './{x}.json';\n" for i, x in enumerate(ids)) + 'export default {' + ','.join(f"'{x}':t{i}" for i, x in enumerate(ids)) + '};\n')
PUB = dict(id=T['id'], title=T['title'], sub=T['sub'], secs=[dict(name=x['name'], ins=x['ins'], qs=[dict(q=q['q'], o=q['o']) for q in x['qs']]) for x in T['secs']])
tpl = open(R + 'src/kiemtra/tpl.html', encoding='utf-8').read()
os.makedirs(R + 'public/kiemtra', exist_ok=True)
open(R + 'public/kiemtra/' + T['id'] + '.html', 'w', encoding='utf-8').write(tpl.replace('__TITLE__', T['title']).replace('__DATA__', json.dumps(PUB, ensure_ascii=False).replace('</', '<\\/')))
print(len(KEYD['key']), 'câu', [len(x['qs']) for x in T['secs']])
