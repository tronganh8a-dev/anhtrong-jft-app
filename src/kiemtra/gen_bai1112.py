#!/usr/bin/env python3
# Kiểm tra đầu giờ 10 phút · Bài 11–12 初級1 (20 câu: 文字・語彙 + 会話と表現).
# Dữ liệu: src/kiemtra/data/bai1112.json (ChatGPT soạn, em rà soát). Sinh: public/kiemtra/bai1112.html + kiemtra/bai1112.json, cập nhật kiemtra/tests.js.
import json, re, html, os, glob
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
items = json.load(open(R + 'src/kiemtra/data/bai1112.json', encoding='utf-8'))
E = lambda x: html.escape(x or '', quote=False)

def ruby(s):
    # 漢字(かな) → <ruby>漢字<rt>かな</rt></ruby>
    s = re.sub(r'([一-鿿ノ々]+)\(([ぁ-ゟ゠-ヿー]+)\)', r'<ruby>\1<rt>\2</rt></ruby>', s)
    return s

def qhtml(s):
    return ruby(E(s)).replace('\n', '<br>')

LET = 'ABC'
secs = []
for ph, name, ins in [
    ('A', 'Văn tự · Từ vựng', 'Chọn cách đọc đúng của từ, hoặc từ phù hợp với câu.'),
    ('B', 'Hội thoại · Mẫu câu', 'Chọn câu đáp đúng với lời nói trước đó.')]:
    qs = [x for x in items if x['phan'] == ph]
    secs.append(dict(name=name, ins=ins, qs=qs))

PUB = dict(id='bai1112', title='Kiểm tra đầu giờ · Bài 11–12', sub='文字・語彙 · 会話と表現 — いろどり 初級1 Bài 11–12 · 10 phút',
           min=10,
           secs=[dict(name=s['name'], ins=s['ins'],
                      qs=[dict(q=qhtml(x['q']), o=[ruby(E(o)) for o in x['o']]) for x in s['qs']]) for s in secs])

KEY = dict(title=PUB['title'], secs=[dict(name=s['name'], n=len(s['qs'])) for s in secs],
           key=[dict(a=LET.index(x['a']), ex=E(x['gt'])) for s in secs for x in s['qs']],
           qs=[re.sub(r'<rt>.*?</rt>|<[^>]+>', '', qhtml(x['q'])).strip() for s in secs for x in s['qs']])

os.makedirs(R + 'kiemtra', exist_ok=True)
json.dump(KEY, open(R + 'kiemtra/bai1112.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(R + 'kiemtra/*.json'))
open(R + 'kiemtra/tests.js', 'w', encoding='utf-8').write(
    '// SINH RA bởi src/kiemtra/gen_*.py — đáp án (KHÔNG nằm trong public/)\n' +
    ''.join(f"import t{i} from './{x}.json';\n" for i, x in enumerate(ids)) +
    'export default {' + ','.join(f"'{x}':t{i}" for i, x in enumerate(ids)) + '};\n')
tpl = open(R + 'src/kiemtra/tpl.html', encoding='utf-8').read()
os.makedirs(R + 'public/kiemtra', exist_ok=True)
open(R + 'public/kiemtra/bai1112.html', 'w', encoding='utf-8').write(
    tpl.replace('__TITLE__', PUB['title']).replace('__DATA__', json.dumps(PUB, ensure_ascii=False).replace('</', '<\\/')))
print(len(KEY['key']), 'câu', [len(s['qs']) for s in secs])
