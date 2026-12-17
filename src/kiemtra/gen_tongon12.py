#!/usr/bin/env python3
# Bài kiểm tra tổng ôn Bài 1–12 初級1 · 60 phút · 156 câu (文字と語彙 · 会話と表現 · 聴解 · 読解).
# Câu lấy từ bộ đề trong app: Tổng ôn Bài 1–12 (src/raw/jft_exams.json, id tongon-s1-1-12) + 12 câu 聴解 của Đề 25 (jft-y1).
# Sinh: public/kiemtra/tongon12.html (không có đáp án) + kiemtra/tongon12.json (đáp án) + kiemtra/tests.js.
import json, os, glob
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
E = {e['id']: e for e in json.load(open(R + 'src/raw/jft_exams.json', encoding='utf-8'))}
tongon = E['tongon-s1-1-12']['qs']
listen = [q for q in E['jft-y1']['qs'] if q.get('s') == '聴解']
assert len(listen) == 12

def is_empty(v):
    return v in (None, '', 'None', '[]') or v == []

def fix_au(p):
    return 'au/' + os.path.basename(p)

secs_src = {
    '文字と語彙': ('文字・語彙', 'Chọn cách đọc đúng của từ có chữ Hán được gạch chân.'),
    '会話と表現': ('会話・表現', 'Chọn từ hoặc mẫu câu thích hợp để điền vào chỗ trống ＿＿.'),
    '聴解': ('聴解', 'Nghe đoạn ghi âm rồi chọn đáp án đúng. Mỗi câu có thể bấm nghe lại.'),
    '読解': ('読解', 'Đọc đoạn văn rồi chọn đáp án đúng.'),
}
order = ['文字と語彙', '会話と表現', '聴解', '読解']
groups = {k: [] for k in order}
for q in tongon:
    if q['s'] in ('文字と語彙', '会話と表現'):
        continue  # 文字と語彙: bộ đọc chữ Hán đủ 12 bài; 会話と表現: bộ ngữ pháp do ChatGPT soạn (bên dưới)
    assert is_empty(q.get('imgs')) and is_empty(q.get('img')), 'câu có hình, cần xử lý riêng'
    groups[q['s']].append(q)

# 文字と語彙: hỏi cách đọc của MỌI từ có chữ Hán trong Bài 1–12 (đáp án nhiễu = cách đọc gần giống, lấy từ app)
import random
rng = random.Random(12)
KANJI = json.load(open(R + 'src/kiemtra/data/kanji1112.json', encoding='utf-8'))
KANJI.sort(key=lambda x: (x['b'], x['r']))
for w in KANJI:
    opts = [w['r']] + w['rd'][:3]
    rng.shuffle(opts)
    groups['文字と語彙'].append(dict(
        s='文字と語彙', t=f"Từ <u>{w['w']}</u> đọc là gì?<br><span class=\"jp\" style=\"font-size:14px;color:#5a6873\">（Bài {w['b']}）</span>",
        o=[{'t': o} for o in opts], a=[opts.index(w['r'])], au=None,
        ex=f"<div class=\"ans\">Đáp án đúng: <span class=\"jp\">{w['r']}</span></div><div>{w['w']} ({w['vi']}) – Bài {w['b']}.</div>"))
for q in listen:
    groups['聴解'].append(q)

# 会話と表現: 53 câu ngữ pháp Bài 1–12 do ChatGPT soạn (đã kiểm tra, xem data/gram1112_chatgpt.json)
GRAM = json.load(open(R + 'src/kiemtra/data/gram1112_chatgpt.json', encoding='utf-8'))
for g in GRAM:
    groups['会話と表現'].append(dict(
        s='会話と表現', t=g['q'].replace('\n', '<br>'),
        o=[{'t': o} for o in g['o']], a=[g['a']], au=None,
        ex=f"<div class=\"ans\">Đáp án đúng: <span class=\"jp\">{g['o'][g['a']]}</span></div><div>{g['gt']} (Bài {g['bai']})</div>"))

PUB_SECS, KEY_SECS, KEY = [], [], []
for s in order:
    name, ins = secs_src[s]
    qs = groups[s]
    PUB_SECS.append(dict(name=name, ins=ins, qs=[dict(
        q=q['t'], o=[o['t'] for o in q['o']], au=(fix_au(q['au']) if not is_empty(q.get('au')) else '')) for q in qs]))
    KEY_SECS.append(dict(name=name, n=len(qs)))
    for q in qs:
        a = q['a'][0] if isinstance(q['a'], list) else q['a']
        KEY.append(dict(a=a, ex=q['ex']))

PUB = dict(id='tongon12', title='Kiểm tra tổng ôn Bài 1–12', sub='いろどり 初級1 · Bài 1–12 · 60 phút',
           min=60, secs=PUB_SECS)

import re
QS = [re.sub(r'<rt>.*?</rt>|<[^>]+>', '', q['t']).strip()[:80] for s in order for q in groups[s]]
json.dump(dict(title=PUB['title'], secs=KEY_SECS, key=KEY, qs=QS), open(R + 'kiemtra/tongon12.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(R + 'kiemtra/*.json'))
open(R + 'kiemtra/tests.js', 'w', encoding='utf-8').write(
    '// SINH RA bởi src/kiemtra/gen_*.py — đáp án (KHÔNG nằm trong public/)\n' +
    ''.join(f"import t{i} from './{x}.json';\n" for i, x in enumerate(ids)) +
    'export default {' + ','.join(f"'{x}':t{i}" for i, x in enumerate(ids)) + '};\n')
tpl = open(R + 'src/kiemtra/tpl.html', encoding='utf-8').read()
open(R + 'public/kiemtra/tongon12.html', 'w', encoding='utf-8').write(
    tpl.replace('__TITLE__', PUB['title']).replace('__DATA__', json.dumps(PUB, ensure_ascii=False).replace('</', '<\\/')))
print(len(KEY), 'câu', [len(g) for g in groups.values()])
