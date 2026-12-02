"""Bài tập về nhà · Lớp cơ bản Buổi 6 (いろどり 初級1 第1課) — 02/12/2026.
Nguồn câu: quiz trong slide Buoi06 (giaoan extract /tmp/ga/b6.json). Chỉ lấy câu chữ (không nghe).
Chạy: python3 src/tailieu_src/btvn_coban_buoi6.py  → /tmp/btvn6/btvn.html, /tmp/btvn6/dapan.html
PDF: node src/tailieu_src/handout_pdf.js /tmp/btvn6/btvn.html <ra.pdf> "Lớp cơ bản JFT · Buổi 6 · BTVN"
"""
import json, html, random
E = html.escape
R = '/home/claude/anhtrong-jft-app/'
SL = {s['i']: s for s in json.load(open('/tmp/ga/b6.json')) if s['t'] in ('quiz', 'listen', 'read')}
# nhóm câu: (tên nhóm, [số slide])
GROUPS = [
 ('A · Chữ Hán và cách đọc', [38, 39, 40, 41, 42, 43]),
 ('B · Từ vựng trong ngữ cảnh', [14, 15, 16, 17, 11, 12, 13]),
 ('C · Thể テ và ています', [66, 67, 68, 69, 70, 75, 76, 77]),
 ('D · に, になります, 来ました', [59, 60, 61]),
 ('E · Đề JFT dùng bài này (chỉ đọc)', [93, 94, 95, 96, 97, 98, 101, 102]),
]
random.seed(6)
def shuffle_opts(s):
    """Xáo vị trí đáp án (cố định seed) để không trùng thứ tự slide."""
    ks = 'abcd'[:len(s['opts'])]
    order = list(range(len(s['opts'])))
    random.shuffle(order)
    opts = [s['opts'][i] for i in order]
    ans = ks[order.index(ks.index(s['a']))]
    return opts, ans

def clean(x):
    return (x or '').split('SCRIPT')[0].split('DỊCH')[0].replace('Đáp án đúng:', '').replace('Đáp án:', '').strip()

def block(no, s, opts, ans, show):
    lab = 'abcd'
    q = s['q']
    if s.get('big'):
        q = f"{s['big']} — {q}"
    items = ''.join(f'<li><b>{lab[i]}</b> {E(o)}</li>' for i, o in enumerate(opts))
    out = f'<div class="q"><div class="qn">Câu {no}</div><div class="qt">{E(q)}</div><ul class="qo">{items}</ul>'
    if show:
        out += f'<div class="ans">Đáp án: <b>{ans}</b> · {E(clean(s["ex"]))[:220]}</div>'
    return out + '</div>'

def build(show):
    no = 0
    sections = []
    for title, ids in GROUPS:
        parts = []
        for i in ids:
            s = SL[i]
            if 'listen' == s['t']:
                continue
            opts, ans = shuffle_opts(s)
            no += 1
            parts.append(block(no, s, opts, ans, show))
        sections.append(f'<h2 class="s1">{E(title)}</h2>' + ''.join(parts))
    head = '<h1>Bài tập về nhà · Lớp cơ bản · Buổi 6</h1><div class="sub">いろどり 初級1 第1課 · Họ tên: ____________________</div>' if not show else '<h1>Đáp án · BTVN Buổi 6</h1><div class="sub">Dành cho giáo viên · không in cho học viên</div>'
    return head + ''.join(sections), no

CSS_EXTRA = '''.q{margin:2.2mm 0 3mm;page-break-inside:avoid}.qn{font-size:9pt;color:#c42f66;font-weight:700}.qt{font-size:11pt;font-family:"Klee One",serif;margin:1mm 0}
.qo{list-style:none;padding:0;margin:1mm 0 0;display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;font-size:10.5pt}.ans{font-size:8.5pt;color:#0d5a8c;margin-top:1mm;background:#eef5fb;padding:1mm 2mm;border-radius:1.5mm}'''

def page(body, title):
    css = open(R + 'src/tailieu_src/handout.css').read() + open(R + 'src/tailieu_src/handout_simple.css').read() + CSS_EXTRA
    return f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'

if __name__ == '__main__':
    import os
    os.makedirs('/tmp/btvn6', exist_ok=True)
    body, n = build(False)
    open('/tmp/btvn6/btvn.html', 'w').write(page(body, 'BTVN'))
    random.seed(6)
    body2, n2 = build(True)
    open('/tmp/btvn6/dapan.html', 'w').write(page(body2, 'Đáp án'))
    print('câu:', n, n2)
