#!/usr/bin/env python3
# Tab "Tổng ôn đọc hiểu": giáo án (giaoan.json, tách từ PDF anh gửi 23/12) + câu hỏi/ảnh/đáp án trong src/raw/jft_exams.json
# → public/app/data/dochieu.js
import json, os, re, html
A = os.path.dirname(os.path.abspath(__file__)) + '/'
R = A + '../../'
G = json.load(open(A + 'giaoan.json', encoding='utf-8'))
E = {e['id']: e for e in json.load(open(R + 'src/raw/jft_exams.json', encoding='utf-8'))}

# Không dùng chữ "bẫy" trong phần giải thích cho học viên
NICE = [('(bẫy: học viên quên chữ', '(chỗ dễ nhầm: quên chữ'), ('là bẫy', 'dễ gây nhầm'), ('(bẫy)', '(dễ nhầm)'),
        ('Bẫy câu', 'Dễ nhầm ở câu'), ('bẫy câu', 'dễ nhầm ở câu'), ('Bẫy:', 'Chỗ dễ nhầm:'), ('bẫy số', 'con số dễ nhầm'),
        ('bẫy từ ', 'dễ nhầm do '), ('bẫy chữ ', 'dễ nhầm vì chữ '), ('bẫy vì ', 'dễ nhầm vì '), ('bẫy lấy', 'dễ nhầm do lấy'),
        ('(bẫy ', '(dễ nhầm: '), ('bẫy:', 'dễ nhầm:'), ('— bẫy ', '— dễ nhầm: '), ('– bẫy ', '– dễ nhầm: '), ('bẫy ', 'dễ nhầm: '), ('Bẫy', 'Chỗ dễ nhầm')]
def nice(s):
    for a, b in NICE: s = s.replace(a, b)
    return re.sub(r'([①②③④]) ?\([abcd]\)', r'\1', s)   # "② (b)" → "②"

def split(s):
    """Tách phần giải thích thành từng ý cho dễ đọc."""
    s = re.sub(r'([.。)）])\s+(?=(?:[①②③④] |[ABC] \(|Chỗ dễ nhầm|Dễ nhầm))', '\\1\n', s)
    return [x.strip() for x in s.split('\n') if x.strip()]

K = re.compile(r'[\u3005\u3400-\u9fff]')
def ruby(word, rd):
    """働く/はたらく → 働(はたら)く"""
    e = html.escape
    if not rd or rd == word or not K.search(word): return e(word)
    i = 0
    while i < min(len(word), len(rd)) and word[i] == rd[i] and not K.match(word[i]): i += 1
    j = 0
    while j < min(len(word), len(rd)) - i and word[-1 - j] == rd[-1 - j] and not K.match(word[-1 - j]): j += 1
    mid, mrd = word[i:len(word) - j], rd[i:len(rd) - j]
    if not mid or not mrd: return e(word)
    return f'{e(word[:i])}<ruby>{e(mid)}<rt>{e(mrd)}</rt></ruby>{e(word[len(word) - j:])}'

# Bản dịch tiếng Việt cả bài đọc, câu hỏi, đáp án (dich.txt – dịch từ ảnh/đề gốc)
VI = {}
for block in re.split(r'^#(?=\d+$)', open(A + 'dich.txt', encoding='utf-8').read(), flags=re.M)[1:]:
    num, rest = block.split('\n', 1)
    m = re.match(r'Q: (.*?)\nP: (.*?)\nO: (.*?)\s*$', rest, re.S)
    assert m, num
    VI[int(num)] = {'q': m[1].strip(), 'p': m[2].strip(), 'o': [o.strip() for o in m[3].split(' | ')]}
assert sorted(VI) == list(range(1, len(G) + 1))
def passage(k):   # "=14" = dùng lại bài đọc của câu 14
    return '\n'.join(passage(int(l[1:])) if re.fullmatch(r'=\d+', l) else l for l in VI[k]['p'].split('\n'))

sets, n = [], 0
for x in G:
    eid, num = x['app']; q = E[eid]['qs'][num - 1]
    assert q['s'] == '読解', (eid, num)
    n += 1; assert x['n'] == n
    if not sets or sets[-1]['de'] != x['de']: sets.append({'de': x['de'], 'qs': []})
    t = q['t']; parts = re.split(r'<br\s*/?>', t, maxsplit=1)
    head, body = (parts[0], parts[1]) if len(parts) == 2 else (t, '')
    head = re.sub(r'^\s*(<ruby>問<rt>とい</rt></ruby>|問)\s*[0-9０-９]+\s*[：:]\s*', '', head)
    opts = [re.sub(r'^\s*(?:[a-dａ-ｄA-D]\s*[.．]|[-‐–]|[①②③④])\s*', '', o.get('t', '')) for o in q['o']]
    assert len(VI[n]['o']) == len(opts), n
    imgs = (q.get('imgs') or []) + [i for i in (q.get('img'), q.get('gimg')) if i]
    for i in imgs: assert os.path.exists(R + 'public/' + i), i
    pics = []
    if [o.strip() for o in opts] == ['A', 'B', 'C'][:len(opts)] and len(imgs) > len(opts):   # tranh đáp án A/B/C
        imgs, pics = imgs[:-len(opts)], imgs[-len(opts):]
    sets[-1]['qs'].append({'n': n, 'q': head, 'body': body, 'imgs': imgs, 'pics': pics, 'o': opts, 'a': q['a'][0],
        'gt': split(nice(x['gt'])), 'dh': nice(x['dh']),
        'vq': VI[n]['q'], 'vp': passage(n), 'vo': VI[n]['o'],
        'tv': [[ruby(r[0], r[1]), r[2], r[3]] for r in x['tv']],
        'ct': [[nice(c['p']), c['ex'], nice(c['note'])] for c in x['ct']]})

TIPS = [['Đọc câu hỏi trước', 'Gạch từ khoá câu hỏi (いつ・どこ・だれ・何・いくら・どうして) rồi mới đọc bài để biết cần tìm gì.'],
        ['Thông báo · áp phích', 'Quét tiêu đề in đậm, ngày giờ, địa điểm, 料金, 注意. Đáp án thường nằm ở dòng chú ý cuối.'],
        ['Email · tin nhắn', 'Xác định ai gửi cho ai, mục đích (nhờ / mời / báo). Câu cuối hay chứa yêu cầu chính.'],
        ['Chỗ dễ nhầm', 'Phủ định (〜ない), thời gian (前・後), con số, "không phải điều nào" (〜ではないか). So từng phương án với bài.']]
out = 'window.DOCHIEU=' + json.dumps({'tips': TIPS, 'sets': sets}, ensure_ascii=False, separators=(',', ':')) + ';'
out = out.translate(str.maketrans('⻑⻨⺠', '長麦民'))   # chữ bộ thủ lẫn trong PDF
assert not re.search(r'[\u2e80-\u2fdf]', out)
open(R + 'public/app/data/dochieu.js', 'w', encoding='utf-8').write(out)
left = re.findall(r'.{0,30}[Bb]ẫy.{0,20}', out)
print('ok', n, 'câu ·', len(sets), 'đề ·', len(out) // 1024, 'KB · còn chữ bẫy:', left)
