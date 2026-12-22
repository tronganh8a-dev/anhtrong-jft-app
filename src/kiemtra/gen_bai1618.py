#!/usr/bin/env python3
# Kiểm tra tổng ôn Bài 16–18 初級1 · 40 phút · 50 câu (文字・語彙 15+15 · 文法 20).
# Nguồn: từ vựng/chữ Hán lấy từ src/vocab/rows.json (bu=初級1, ka=16–18); câu ngữ pháp lấy từ quiz trong src/gram/out/X_16..18.json
# (đã kiểm từng đáp án, sửa 1 câu「それに」 a=0). Sinh: public/kiemtra/bai1618.html + kiemtra/bai1618.json + kiemtra/tests.js.
import json, re, html, os, glob, random
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
E = lambda x: html.escape(x or '', quote=False)
LET = 'ABC'
rng = random.Random(1618)

def ruby(s):
    return re.sub(r'([一-鿿ノ々]+)\(([ぁ-ゟ゠-ヿー]+)\)', r'<ruby>\1<rt>\2</rt></ruby>', s)

def qhtml(s):
    return ruby(E(s)).replace('\n', '<br>')

def mk(q, opts, ans, ex):
    # opts: danh sách đáp án, ans: đáp án đúng (chuỗi); xáo vị trí, cân bằng A/B/C
    o = list(opts); rng.shuffle(o)
    return dict(q=q, o=o, a=o.index(ans), ex=ex)

# ---- 文字・語彙: cách đọc chữ Hán (đáp án nhiễu = cách đọc gần giống) ----
KANJI = [
 ('健康','けんこう','sức khỏe',['げんこう','けんごう']),
 ('原因','げんいん','nguyên nhân',['げんにん','がんいん']),
 ('症状','しょうじょう','triệu chứng',['しょうしょう','じょうじょう']),
 ('予防接種','よぼうせっしゅ','tiêm phòng',['よほうせっしゅ','よぼうせっじゅ']),
 ('食中毒','しょくちゅうどく','ngộ độc thực phẩm',['しょくじゅうどく','しょくちゅうとく']),
 ('発熱','はつねつ','sốt',['はつにつ','ほつねつ']),
 ('睡眠','すいみん','giấc ngủ',['すいめん','ずいみん']),
 ('写真集','しゃしんしゅう','tập ảnh',['しゃしんじゅう','しゃじんしゅう']),
 ('誕生日','たんじょうび','sinh nhật',['たんしょうび','だんじょうび']),
 ('両親','りょうしん','bố mẹ',['りょうせん','りょうじん']),
 ('帽子','ぼうし','mũ',['ぼうす','ぼうじ']),
 ('経験','けいけん','kinh nghiệm',['けいげん','けいけい']),
 ('時計','とけい','đồng hồ',['じけい','とっけい']),
 ('参加者','さんかしゃ','người tham gia',['さんかじゃ','さんがしゃ']),
 ('結婚','けっこん','kết hôn',['けっごん','けつこん']),
]
kanji_items = []
for w, r, vi, nm in KANJI:
    it = mk(f"「{w}」の読み方はどれですか。", [r] + nm, r,
            f"<div class=\"ans\">Đáp án đúng: <span class=\"jp\">{r}</span></div><div>{w} ({vi}).</div>")
    kanji_items.append(it)

# ---- 文字・語彙: nghĩa của từ (đáp án nhiễu = nghĩa của từ gần nghĩa/cùng chủ đề) ----
VOC = [
 ('頭（あたま）','đầu',['cổ','chân'], '頭（あたま）'),
 ('腕（うで）','cánh tay',['bàn tay','cẳng chân'], None),
 ('肩がこる（かたがこる）','bị mỏi vai',['bị đau đầu','bị sốt'], None),
 ('下痢（げり）','tiêu chảy',['táo bón','nôn mửa'], None),
 ('寝不足（ねぶそく）','thiếu ngủ',['ngủ quá nhiều','ngủ đủ giấc'], None),
 ('感染する（かんせんする）','bị lây nhiễm',['được chữa khỏi','bị thương'], None),
 ('予防接種（よぼうせっしゅ）','tiêm phòng',['khám bệnh','uống thuốc'], None),
 ('食中毒（しょくちゅうどく）','ngộ độc thực phẩm',['dị ứng thức ăn','đau bụng do ăn quá nhiều'], None),
 ('発熱（はつねつ）','sốt',['ho','nôn mửa'], None),
 ('送別会（そうべつかい）','tiệc chia tay',['tiệc chào mừng','tiệc sinh nhật'], None),
 ('合格する（ごうかくする）','đỗ, đậu (kỳ thi)',['trượt','đăng ký'], None),
 ('期待する（きたいする）','kỳ vọng, mong đợi',['lo lắng','hối tiếc'], None),
 ('築く（きずく）','xây dựng (quan hệ, sự nghiệp)',['phá huỷ','sửa chữa'], None),
 ('思い出（おもいで）','kỷ niệm',['ước mơ','thói quen'], None),
 ('帰国する（きこくする）','về nước',['xuất cảnh','đi du lịch'], None),
]
voc_items = []
for w, vi, dis, _ in VOC:
    it = mk(f"「{w.split('（')[0]}」の意味はどれですか。", [vi] + dis, vi,
            f"<div class=\"ans\">Đáp án đúng: {vi}</div><div>{w} – Bài 16–18.</div>")
    voc_items.append(it)

# ---- 文法: 20 câu lấy từ quiz của app (X_16..18), đã kiểm đáp án ----
def clean(s):
    return re.sub(r'\{([^|}]+)\|([^}]+)\}', r'\1(\2)', s)
G = json.load(open(R + 'src/gram/out/X_16.json', encoding='utf-8'))['points']
G17 = json.load(open(R + 'src/gram/out/X_17.json', encoding='utf-8'))['points']
G18 = json.load(open(R + 'src/gram/out/X_18.json', encoding='utf-8'))['points']
PICK = [  # (tiền tố mẫu ngữ pháp, số thứ tự câu quiz trong mẫu)
 ('これ／それ／あれ', 0), ('この／その／あの', 1), ('【数量】ずつ', 0), ('【数量】ずつ', 2),
 ('V-ました／V-ませんでした', 0), ('何も／どこにも', 1), ('ナA-でした／イA-かったです', 2), ('Nでした', 1),
 ('Nじゃなかったです', 1), ('V-ました／V-ませんでした', 2), ('ナA-でした／イA-かったです', 0),
 ('V-たいです', 0), ('どこか', 0), ('S1。あと、S2。', 0), ('【場所】へ行きます', 1), ('S1。それから、S2。', 0), ('Nでした', 2),
 ('S1。それに、S2。', 1), ('S1。それに、S2。', 2), ('どこか', 2),
]
ALLP = G + G17 + G18
gram_items = []
for pre, qi in PICK:
    hit = [pt for pt in ALLP if pt['pattern'].startswith(pre) and len(pt.get('quiz') or []) > qi]
    assert len(hit) >= 1, (pre, qi)
    qq = hit[0]['quiz'][qi]
    opts = [clean(o) for o in qq['o']]
    it = dict(q=clean(qq['q']), o=opts, a=qq['a'], ex=qq.get('ex_vi', ''))
    if 'とても疲' in it['q']:
        it['a'] = opts.index('でも')   # sửa lỗi: 2 ý đối lập (景色はすばらしい / 疲れた) → でも
    gram_items.append(it)
assert len(gram_items) == 20, len(gram_items)
def shuffle_gram(it):
    ans = it['o'][it['a']]
    o = list(it['o']); rng.shuffle(o)
    return dict(q=it['q'], o=o, a=o.index(ans), ex=it['ex'] + f" Đáp án đúng: 「{ans}」.")
gram_items = [shuffle_gram(x) for x in gram_items]

secs = [
    ('文字・語彙', '文字・語彙 · Chữ Hán và từ vựng: chọn cách đọc đúng hoặc nghĩa đúng.', kanji_items[:15] + voc_items[:15]),
    ('文法', '文法 · Chọn từ, trợ từ hoặc mẫu câu thích hợp để điền vào chỗ trống ＿＿.', gram_items),
]
PUB_SECS = [dict(name=n, ins=ins, qs=[dict(q=qhtml(x['q']), o=[ruby(E(o)) for o in x['o']]) for x in qs]) for n, ins, qs in secs]
PUB = dict(id='bai1618', title='Kiểm tra tổng ôn · Bài 16–18', sub='文字・語彙 · 文法 — いろどり 初級1 Bài 16–18 · 40 phút',
           min=40, secs=PUB_SECS)
KEY = dict(title=PUB['title'], secs=[dict(name=n, n=len(qs)) for n, _, qs in secs],
           key=[dict(a=x['a'], ex=x['ex']) for _, _, qs in secs for x in qs],
           qs=[re.sub(r'<rt>.*?</rt>|<[^>]+>', '', qhtml(x['q'])).strip()[:80] for _, _, qs in secs for x in qs])
json.dump(KEY, open(R + 'kiemtra/bai1618.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(R + 'kiemtra/*.json'))
open(R + 'kiemtra/tests.js', 'w', encoding='utf-8').write(
    '// SINH RA bởi src/kiemtra/gen_*.py — đáp án (KHÔNG nằm trong public/)\n' +
    ''.join(f"import t{i} from './{x}.json';\n" for i, x in enumerate(ids)) +
    'export default {' + ','.join(f"'{x}':t{i}" for i, x in enumerate(ids)) + '};\n')
tpl = open(R + 'src/kiemtra/tpl.html', encoding='utf-8').read()
open(R + 'public/kiemtra/bai1618.html', 'w', encoding='utf-8').write(
    tpl.replace('__TITLE__', PUB['title']).replace('__DATA__', json.dumps(PUB, ensure_ascii=False).replace('</', '<\\/')))
print(len(KEY['key']), 'câu', [len(qs) for _, _, qs in secs])
