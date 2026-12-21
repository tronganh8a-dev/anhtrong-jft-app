# Khoá cấp tốc · Buổi 18 = いろどり 初級1 第16・17・18課 (3 bài trong 1 buổi)
# Từ vựng · chữ Hán · ngữ pháp (文法ノート + giải thích tự soạn) · nghe/đọc chắt lọc từ bài học + ngân hàng đề của app
# Chạy: python3 src/tailieu_src/buoi18_captoc_shokyu1_bai16_18_build.py → public/tailieu/Buoi18_Shokyu1_Bai16_17_18.html
import re
R = '/home/claude/anhtrong-jft-app/'
_b9 = open(R + 'src/tailieu_src/buoi09_shokyu1_bai05_06_build.py').read()
exec(_b9[:_b9.index('# ===== DỮ LIỆU BÀI 5 & 6')])          # tongon defs + exq + EXTRA/HEAD2 + sl/quiz/DICSS/shuf
import os, html, json, base64, io
from PIL import Image

CR = ('<div class="cr">Cấp tốc · Buổi 18 · いろどり 初級1 第16・17・18課 · Anh Trọng Dạy JFT · 出典：いろどり 生活の日本語 初級1 (Quỹ Giao lưu Quốc tế Nhật Bản), '
      '文法ノート いろどり, ngân hàng đề trong app · nét viết: KanjiVG (CC BY-SA 3.0) · giải thích thêm, bảng tóm tắt, câu đánh dấu "tự soạn" là tự soạn</div>')
BD = {b: R + f'src/tailieu_src/s1b{b}/' for b in (16, 17, 18)}
def LI(b, i, w=520): return fimg(BD[b] + f'l{i:02d}.jpg', w)
import subprocess
def au_of(t):
    b = int(t[:2])
    x = subprocess.run(['ffmpeg', '-v', 'error', '-i', BD[b] + t + '.mp3', '-ac', '1', '-b:a', '56k', '-f', 'mp3', '-'], capture_output=True, check=True).stdout
    return 'data:audio/mpeg;base64,' + base64.b64encode(x).decode()
def AU(t, lab=''):
    return f'<div class="aud"><span>🔊 {t}{(" · " + lab) if lab else ""}</span><audio controls preload="none" src="{au_of(t)}"></audio></div>'
DOCIMG = lambda w: fimg(R + 'public/app/media/doc/' + w['img'], 420) if w.get('img') else ''
GR = {g['bai']: g for g in GRAM if g['lv'] == '初級1' and g['bai'] in (16, 17, 18)}
def GPt(b, no): return [p for p in GR[b]['points'] if p['no'] == no][0]
V = {b: [w for w in DOCS['vocab']['初級1'] if w['b'] == b] for b in (16, 17, 18)}
VW = {w['w']: w for b in V for w in V[b]}
K1 = {k['w']: k for k in DOCS['kanji']['初級1']}
K1['耳'] = {'w': '耳', 'r': 'みみ', 'wr': '<ruby>耳<rt>みみ</rt></ruby>', 'vi': 'Tai', 'hv': 'NHĨ',
            'chars': [{'k': '耳', 'hv': 'NHĨ', 'on': 'ジ', 'kun': 'みみ', 'vi': 'tai'}],
            'tip': 'Chữ 耳 là hình cái tai có vành. 耳鼻科（じびか）= khoa tai mũi (tự soạn).',
            'ex': {'jp': '<ruby>耳<rt>みみ</rt></ruby>が<ruby>痛<rt>いた</rt></ruby>いです。', 'vi': 'Tôi bị đau tai.'}, 'rd': ['みい', 'じみ', 'めめ']}
T2ID = {e['title']: e['id'] for e in EXAMS.values()}
LET = 'abcdefghijklmnop'

EXTRA2 = '''<style>
.dic.c6{grid-template-columns:repeat(6,1fr)}.dic.c6 img{height:120px;object-fit:contain;background:#fff}
.dic img{object-fit:contain!important;background:#fff}
.bp{display:grid;grid-template-columns:1fr;gap:12px}.bp>img{width:100%;max-height:330px;object-fit:contain;background:#fff;border-radius:18px;box-shadow:0 6px 18px #0d2b4010}
.bpc{display:grid;grid-template-columns:repeat(8,1fr);gap:10px}.bpc>div{background:#fff;border-radius:14px;padding:8px 6px;text-align:center;box-shadow:0 4px 12px #0d2b4010;cursor:pointer}
.bpc .w{font-family:"Klee One",serif;font-weight:600;font-size:40px;line-height:1.5}.bpc .w rt{font-size:.42em}.bpc .m{font-size:20px;font-weight:800;color:#c42f66;visibility:hidden}.bpc>div.on .m{visibility:visible}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:6px}.flow>div{background:#fff;border-radius:20px;padding:16px 18px;box-shadow:0 6px 18px #0d2b4012;border-top:8px solid #0d5a8c}
.flow>div:nth-child(2){border-color:#c42f66}.flow>div:nth-child(3){border-color:#f2a93b}.flow>div:nth-child(4){border-color:#5a9e2f}
.flow h4{font:800 22px Quicksand,sans-serif;color:#6b8296;margin:0 0 6px}.flow .jpt{font-size:29px;line-height:1.7;display:block}.flow .jpt rt{font-size:.45em}.flow small{display:block;font-size:20px;color:#47647a;line-height:1.35;margin-bottom:6px}
.hint{background:#fff8e6;border-radius:16px;padding:12px 22px;font-size:25px;color:#7a5200;line-height:1.5;margin-top:16px}.hint b{color:#c42f66}.hint .jpt{font-size:27px}.hint rt{font-size:.5em}
.kj4{display:grid;grid-template-columns:1fr 1fr;gap:18px 22px}.kj4.c3{grid-template-columns:1fr 1fr 1fr}
.kj{position:relative;background:#fff;border-radius:22px;padding:14px 20px 14px 22px;box-shadow:0 6px 18px #0d2b4012;display:grid;grid-template-columns:auto 1fr;gap:4px 22px;align-items:center;border-left:10px solid #0d5a8c;min-height:300px}
.kj:nth-child(2){border-color:#c42f66}.kj:nth-child(3){border-color:#f2a93b}.kj:nth-child(4){border-color:#5a9e2f}
.kj .kk1{font-family:"Klee One",serif;font-weight:600;font-size:96px;line-height:1.1;color:#0d2b40;white-space:nowrap}.kj .kk1.l3{font-size:66px}.kj .kk1.l4{font-size:54px}
.kj .kr1{font:800 30px "Klee One",Quicksand,sans-serif;color:#0d5a8c}.kj .khv{display:inline-block;background:#c42f66;color:#fff;border-radius:10px;padding:2px 12px;font:800 22px Quicksand,sans-serif;margin-left:6px}
.kj .km1{font-size:24px;font-weight:800;color:#0d2b40;margin-top:2px}.kj .kok{font-size:20px;color:#6b8296}
.kj .ktp{grid-column:1/3;font-size:21px;line-height:1.45;color:#47647a;background:#f3f7fb;border-radius:12px;padding:8px 14px}
.kj .kex{grid-column:1/3;font-size:24px;line-height:1.7}.kj .kex rt{font-size:.5em}.kj .kex small{display:block;font-size:19px;color:#6b8296;line-height:1.3;font-family:Quicksand,sans-serif;font-weight:600}
.kj4.c3 .kj{grid-template-columns:1fr;min-height:0}.kj4.c3 .ktp,.kj4.c3 .kex{grid-column:1}
.kj .kw{top:10px;right:10px}
.kz{display:grid;grid-template-columns:1fr 1fr;gap:12px 22px}.kz>div{background:#fff;border-radius:16px;padding:10px 20px;box-shadow:0 4px 12px #0d2b4010;cursor:pointer}
.kz .jpt{font-size:31px;line-height:1.95}.kz rt{font-size:.5em;visibility:hidden;color:#c42f66}.kz>div.on rt{visibility:visible}.kz small{display:block;font-size:20px;color:#6b8296;visibility:hidden}.kz>div.on small{visibility:visible}
.kz b.n{color:#c42f66;margin-right:8px;font-family:Quicksand}
.tb3{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 8px 24px #0d2b4012;font-size:27px}
.tb3 th{background:#0d5a8c;color:#fff;padding:10px 16px;font:800 24px Quicksand,sans-serif;text-align:left}.tb3 td{padding:8px 16px;border-top:1px solid #e3ebf2;line-height:1.5}
.tb3 .jpt{font-size:30px}.tb3 rt{font-size:.5em}.tb3 small{color:#6b8296;font-size:20px}.tb3 td.p{color:#c42f66;font-weight:800}
.bk{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start}.bk .exp{margin-top:0}
.bkq{font-size:30px;line-height:1.6;background:#fff;border-radius:18px;padding:14px 22px;box-shadow:0 6px 18px #0d2b4010}.bkq .jpt{font-size:32px}.bkq rt{font-size:.5em}.bkq small{display:block;color:#47647a;font-size:22px}
details.an{margin-top:12px;font-size:26px;background:#fff;border-radius:16px;padding:10px 20px;box-shadow:0 4px 12px #0d2b4010}details.an summary{cursor:pointer;font:800 24px Quicksand,sans-serif;color:#c42f66}
details.an .jpt{font-size:28px;line-height:1.75}details.an rt{font-size:.5em}details.an small{display:block;color:#47647a;font-size:20px;line-height:1.35;margin-bottom:6px}
.sc{max-height:520px;overflow:auto}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:24px}.cmp>div{background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 6px 18px #0d2b4012;border-top:10px solid #0d5a8c}.cmp>div+div{border-color:#c42f66}
.cmp h3{font-size:30px;margin:0 0 8px}.cmp .jpt{font-size:30px;line-height:1.8;display:block}.cmp rt{font-size:.45em}.cmp small{display:block;font-size:21px;color:#47647a;line-height:1.4;margin-bottom:8px}
.qz h2.q.qxl{font-size:22px!important;line-height:1.6!important;max-height:400px;overflow:auto}
.gxn{font-size:23px!important;line-height:1.5!important}.gxx li{font-size:23.5px!important}.gxe .jpt{font-size:32px!important}.gxe .vi{font-size:22px!important}.gxm{font-size:29px!important}.gx{gap:28px!important}
.gx.sm .gxx li{font-size:21px!important}.gx.sm .gxe .jpt{font-size:28px!important}
.sc{max-height:330px!important}
.fam{display:grid;grid-template-columns:repeat(4,1fr);gap:12px 16px}.fam>div{background:#fff;border-radius:16px;padding:8px 14px;box-shadow:0 4px 12px #0d2b4010;display:grid;grid-template-columns:1fr 1fr;align-items:end}
.fam .v{grid-column:1/3;font:800 20px Quicksand,sans-serif;color:#6b8296}.fam .jpt{font-size:34px;line-height:1.6}.fam rt{font-size:.42em}.fam .p{color:#c42f66}
.rdq .opts.list .o{height:auto!important;min-height:70px;padding:8px 20px!important}.rdq .opts.list .o .ot{font-size:25px;line-height:1.45}
.dic.sm img{height:84px!important}
.auR{position:absolute;right:90px;top:58px;z-index:3}.auR .aud{margin:0}
</style>''' + RDCSS

class SL(list):
    def append(self, x):
        super().append(x); META.append(dict(CUR))
META = []; CUR = {}
def M(**k): CUR.clear(); CUR.update(k)
S = SL()
CTX = ['']
def sec18(n, t, j, d, m=None):
    M(k='sec', n=n, t=t, d=d, m=m); CTX[0] = f'{n} · {t}'
    sl('', f'<div class="sec"><div class="n">{n}</div><div class="t">{t}</div><div class="j">{j}</div><div class="d">{d}</div>{f"<div class=tm>{m} phút</div>" if m else ""}</div>')

NQB = [0]
def bank(title, no, part):
    """Câu trong ngân hàng đề của app (Đề x câu y) — dựng như màn thi."""
    eid = T2ID[title]; qi = no - 1; q = EXAMS[eid]['qs'][qi]
    NQB[0] += 1; lab = f'Đề JFT {NQB[0]}'
    M(k='bank', title=title, no=no, part=part, eid=eid, qi=qi, ctx=CTX[0], lab=lab)
    if q.get('au') or q.get('img') or q.get('imgs'):
        return exq(S, CR, eid, qi, lab, part, bool(q.get('au')))
    ks = 'abcd'; a = q['a'][0]
    L = len(re.sub('<[^>]+>', '', re.sub(r'<rt>.*?</rt>', '', q['t'])))
    cl = ' qxl' if L > 140 else (' qlong' if L > 60 else '')
    ot = lambda t: re.sub(r'^\s*[a-dA-D]\s*[\.．]\s*', '', t)
    ob = ''.join(f'<button class="o" data-k="{ks[i]}"><b>{ks[i]}</b><span class="jp ot">{ot(o["t"])}</span><i></i><em></em></button>' for i, o in enumerate(q['o']))
    S.append(f'<section class="slide qz ls"><div class="kk2">{lab} <span class="src">{part} · {html.escape(EXAMS[eid]["title"])} câu {no} trong app</span></div><h2 class="jp q{cl}">{q["t"]}</h2>'
             f'<div class="opts list" data-a="{ks[a]}">{ob}</div><div class="ex lex">{q.get("ex", "")}</div><button class="lsb" onclick="this.previousElementSibling.classList.toggle(&quot;open&quot;)">📄 Dịch · giải thích</button>{CR}</section>')

def gq(b, no, i):
    q = GPt(b, no)['quiz'][i]
    M(k='gq', b=b, no=no, i=i)
    quiz(RB(q['q']).replace('（　）', '<u>（　　）</u>'), [RB(o) for o in q['o']], q['a'], RB(q.get('ex_vi', '')), f'文法ノート いろどり 初級1 第{b}課')

def gram(b, no, note, quizzes=(1,), banks=()):
    p = GPt(b, no); CTX[0] = f'Bài {b} · ngữ pháp {no} {p["pattern"]}'
    M(k='gram', b=b, no=no, note=note)
    sl(f'Ngữ pháp {no} <small>文法ノート 初級1 第{b}課 · bấm → để hiện từng ý</small>', G1CSS_TAG + g1slide(p, note))
    for i in quizzes: gq(b, no, i)
    for t, n, part in banks: bank(t, n, part)

G1CSS_TAG = '<style>' + G1CSS + '</style>'

def dic(words, cols=6, sm=False):
    """Lưới tranh: bấm ô để hiện từ + nghĩa (words: list of (img_datauri, wr_html, vi))."""
    cells = ''.join(
        f'<div><img src="{im}"><span class="dl">{LET[i]}</span>'
        f'<div class="wl" onclick="this.firstChild.style.visibility=&quot;visible&quot;"><div class="st" style="visibility:hidden"><div class="w">{wr}</div><div class="m">{html.escape(vi)}</div></div></div></div>'
        for i, (im, wr, vi) in enumerate(words))
    return DICSS + f'<div class="dic{" sm" if sm else ""}" style="grid-template-columns:repeat({cols},1fr)">{cells}</div>'
def dw(w): return (DOCIMG(VW[w]), VW[w]['wr'] or html.escape(w), VW[w]['vi'])

def vq(w, seed, src):
    x = VW[w]; o, a = shuf(x['r'], x['rd'], seed)
    M(k='vq', w=w, o=o, a=a)
    quiz('Nhìn tranh, chọn cách đọc đúng.', [html.escape(t) for t in o], a, f'<span class="jp">{x["wr"]}</span> ({html.escape(x["r"])}) – {html.escape(x["vi"])}', src, pic=DOCIMG(x))

KUSED = []
def kcards(b, words, cols=2):
    KUSED.extend(words); cards = ''
    for w in words:
        k = K1[w]; kj = ''.join(c for c in w if c in KVG)
        L = len(w); cl = ' l4' if L >= 4 else (' l3' if L == 3 else '')
        ok = ' · '.join(f'{c["k"]}: {c.get("on") or "–"} / {c.get("kun") or "–"}' for c in k['chars'] if c.get('k'))
        ex = k.get('ex') or {}
        cards += (f'<div class="kj">' + (f'<button class="kw" data-w="{kj}" data-c="{html.escape(w)} · {html.escape(k["hv"])}">✍ Nét</button>' if kj else '') +
                  f'<div class="kk1{cl}">{html.escape(w)}</div><div><div class="st"><span class="kr1">{html.escape(k["r"])}</span><span class="khv">{html.escape(k["hv"])}</span></div>'
                  f'<div class="st km1">{html.escape(k["vi"])}</div><div class="st kok jp">{html.escape(ok)}</div></div>'
                  f'<div class="st ktp">{html.escape(k.get("tip", ""))}</div>'
                  + (f'<div class="st kex jpt">{ex["jp"]}<small>{html.escape(ex.get("vi", ""))}</small></div>' if ex.get('jp') else '') + '</div>')
    return f'<div class="kj4{" c3" if cols == 3 else ""}">{cards}</div>'

def kanji_block(b, words, sents):
    sec18(f'Bài {b}', 'Chữ Hán', 'かんじ', 'Âm Hán Việt · cách đọc · cách nhớ · câu ví dụ · bấm ✍ Nét để xem cách viết')
    for i in range(0, len(words), 4):
        grp = words[i:i + 4]
        M(k='kanji', b=b, words=grp)
        sl(f'Chữ Hán · Bài {b} <small>漢字のことば · {i + 1}–{i + len(grp)}/{len(words)} · bấm → để hiện</small>', kcards(b, grp, 3 if len(grp) == 3 else 2))
    M(k='ksent', b=b, sents=sents)
    rows = ''.join(f'<div onclick="this.classList.toggle(&quot;on&quot;)"><span class="jpt"><b class="n">{"①②③④⑤⑥⑦⑧"[i]}</b>{J(s)}</span><small>{html.escape(v)}</small></div>' for i, (s, v) in enumerate(sents))
    sl(f'Đọc câu có chữ Hán · Bài {b} <small>tự đọc trước, bấm từng câu để hiện cách đọc + nghĩa</small>', f'<div class="kz">{rows}</div>')

def kq(w, seed, src='Chữ Hán'):
    k = K1[w]; o, a = shuf(k['r'], k['rd'], seed)
    M(k='kq', w=w, o=o, a=a)
    quiz('Từ này đọc thế nào?', [html.escape(t) for t in o], a, f'{html.escape(w)} đọc là <b>{html.escape(k["r"])}</b> ({html.escape(k["hv"])}) – {html.escape(k["vi"])}', src + ' · cách đọc gần giống là tự soạn', big=html.escape(w))

def bookq(track, title, q_jp, q_vi, ans_html, script, pic=None, more=''):
    """Bài nghe trong sách: audio + câu hỏi + đáp án (bấm) + script (bấm)."""
    sc = ''.join(f'<span class="jpt">{J(a)}</span><small>{html.escape(v)}</small>' for a, v in script)
    left = (f'<img src="{pic}" style="width:100%;max-height:300px;object-fit:contain;border-radius:16px;background:#fff;margin-bottom:10px">' if pic else '') + AU(track) + more
    sl(f'{title} <small>いろどり 初級1 · nghe {track}</small>',
       f'<div class="bk"><div>{left}<div class="bkq"><span class="jpt">{J(q_jp)}</span><small>{html.escape(q_vi)}</small></div></div>'
       f'<div><details class="an"><summary>Đáp án</summary>{ans_html}</details><details class="an"><summary>Script</summary><div class="sc">{sc}</div></details></div></div>')


jt = lambda s: f'<span class="jpt">{J(s)}</span>'
def rskill(key, title, sub, items, hint=''):
    """Slide dạy kỹ năng đọc: các bước / dấu hiệu (tự soạn)."""
    M(k='x', key=key)
    body = '<div class="rk">' + ''.join(f'<div class="st"><b class="n">{n}</b><b>{h}</b><br>{t}</div>' for n, h, t in items) + '</div>'
    sl(f'{title} <small>{sub}</small>', body + (f'<div class="hint st">{hint}</div>' if hint else ''))

# ============ BÌA + KẾ HOẠCH ============
M(k='x', key='cover')
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">KHOÁ CẤP TỐC · BUỔI 18 · いろどり 初級1 · 第16・17・18課</div>
<h1>Sức khỏe · Quà tặng<br><span>Chúc mừng</span></h1><p class="jp">食べすぎないようにしています · 兄がくれたお守りです · 何かプレゼントをあげませんか？</p><p>3 bài cuối 初級1 · từ vựng · chữ Hán · ngữ pháp · câu đề trong app</p></div>{CR}</section>''')
plan = [('Bài 16', 'Sức khỏe', '〜といいですよ · 〜すぎます · 〜たり〜たり · 〜ようにしています'),
        ('Bài 17', 'Thăm nhà · quà', 'V(thể thường)+N · もらいます · くれます · thể タ'),
        ('Bài 18', 'Chúc mừng · tặng quà', '〜そうです · あげます · 〜と言っていました · 〜と思います'),
        ('Kỹ năng', 'Đọc hiểu', 'áp phích · email cảm ơn · bài đăng mạng xã hội')]
M(k='x', key='plan')
sl('Nội dung buổi 18 <small>khoá cấp tốc · khoảng 3 giờ (có thể tách 2 buổi: Bài 16–17 / Bài 18)</small>',
   '<div class="plan">' + ''.join(f'<div><b>{m}</b><h3>{h}</h3><p class="jp">{p}</p></div>' for m, h, p in plan) + '</div>'
   '<div class="hint st">Cách học buổi này: từ vựng → chữ Hán → từng mẫu ngữ pháp, sau mỗi mẫu làm luôn câu trong ngân hàng đề có mẫu đó → nghe (câu đề trong app) → kỹ năng đọc hiểu + bài đọc trong đề.</div>')

# ===================== BÀI 16 =====================
M(k='x', key='intro16')
sl('Bài 16 · 食べすぎないようにしています <small>Tôi cố gắng không ăn quá nhiều · 健康な生活</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Học xong em làm được</h3><ul class="ck"><li>Nói chỗ đau, chỗ mệt: 頭が痛い・肩がこる</li><li>Khuyên người khác: 〜といいですよ</li><li>Kể thói quen giữ sức khỏe: 〜ようにしています</li></ul></div>'
   '<div class="kcd kp"><h3>Đề JFT hay hỏi</h3><ul class="ck"><li>Nghe: người này bị gì, được khuyên làm gì</li><li>Hội thoại: chọn すぎ / ように / たり đúng dạng</li><li>Đọc: áp phích cúm, tin ngộ độc thực phẩm</li></ul></div></div>')
sec18('Bài 16', 'Từ vựng', 'ことば', 'Bộ phận cơ thể · triệu chứng · lời khuyên · thói quen sống khỏe', 15)
BODY = [('頭', 'あたま', 'đầu'), ('顔', 'かお', 'mặt'), ('目', 'め', 'mắt'), ('耳', 'みみ', 'tai'), ('鼻', 'はな', 'mũi'), ('口', 'くち', 'miệng'), ('歯', 'は', 'răng'), ('首', 'くび', 'cổ'),
        ('肩', 'かた', 'vai'), ('胸', 'むね', 'ngực'), ('お腹', 'おなか', 'bụng'), ('背中', 'せなか', 'lưng'), ('腰', 'こし', 'hông, eo'), ('腕', 'うで', 'cánh tay'), ('手', 'て', 'bàn tay'), ('指', 'ゆび', 'ngón tay')]
M(k='x', key='body')
sl('Bộ phận cơ thể <small>【顔と体】 · nghe 16-01 · bấm từng ô để hiện nghĩa</small>',
   '<div class="bp"><img src="' + LI(16, 0, 1400) + '"><div class="bpc">' + ''.join(
       f'<div onclick="this.classList.toggle(&quot;on&quot;)"><div class="w"><ruby>{w}<rt>{r}</rt></ruby></div><div class="m">{v}</div></div>' for w, r, v in BODY) + '</div></div>' + AU('16-01'))
SYM = ['肩がこる', '体がだるい', '頭が痛い', '胃の調子が悪い', '二日酔い', 'よく眠れない']
ADV = ['ゆっくりお風呂に入る', 'お腹を温める', '寝る', '温かい飲み物を飲む', 'マッサージする', '薬を飲む']
M(k='x', key='sym')
sl('Triệu chứng a–f · Lời khuyên ア–カ <small>【体の調子】 · bấm ô để hiện từ và nghĩa</small>',
   dic([dw(w) for w in SYM + ADV], 6) + '<div class="hint st">Nói triệu chứng có 3 khuôn: <span class="jpt">〜が痛い</span> (đau ~) · <span class="jpt">〜がこる</span> (mỏi, cứng ~) · <span class="jpt">〜の調子が悪い</span> (~ không ổn). <span class="jpt">二日酔い</span> = "hai ngày say": hôm sau vẫn còn mệt vì rượu.</div>')
HL = [(13, 'ジムに行く', 'đi tập gym'), (14, 'ジョギングする／走る', 'chạy bộ'), (15, 'ウォーキングする／歩く', 'đi bộ thể dục'), (16, 'プールで泳ぐ', 'bơi ở hồ bơi'),
      (17, 'ヨガをする', 'tập yoga'), (18, '野菜を食べる', 'ăn rau'), (19, '食べすぎない', 'không ăn quá nhiều'), (20, '飲みすぎない', 'không uống quá nhiều'),
      (21, '早く起きる', 'dậy sớm'), (22, '早く寝る', 'ngủ sớm'), (23, 'たくさん寝る', 'ngủ nhiều')]
M(k='x', key='health')
sl('Sống khỏe <small>【運動・食生活・睡眠】 · nghe 16-10 · bấm ô để hiện từ và nghĩa</small>',
   dic([(LI(16, i, 300), J(w), v) for i, w, v in HL], 6) + AU('16-10'))
M(k='x', key='flow')
sl('Nói chuyện sức khỏe trong đề <small>khung hội thoại hay gặp · tự soạn theo bài nghe 16-03 → 16-06</small>',
   '<div class="flow">'
   f'<div class="st"><h4>① Hỏi thăm</h4><span class="jpt">{J("どうしたんですか？")}</span><span class="jpt">{J("具合が悪そうですね。")}</span><small>Bạn sao vậy? · Trông bạn không khỏe nhỉ.</small></div>'
   f'<div class="st"><h4>② Nói triệu chứng</h4><span class="jpt">{J("最近よく眠れなくて、体がだるいんです。")}</span><small>Gần đây ngủ không ngon, người uể oải.</small></div>'
   f'<div class="st"><h4>③ Thông cảm + khuyên</h4><span class="jpt">{J("それはいけませんね。")}</span><span class="jpt">{J("お風呂にゆっくり入るといいですよ。")}</span><small>Thế thì không ổn rồi. · Ngâm bồn thong thả thì tốt đấy.</small></div>'
   f'<div class="st"><h4>④ Đáp lại lời khuyên</h4><span class="jpt">{J("へー、そうなんですか。")}</span><span class="jpt">{J("試してみます。")}</span><small>Ồ, vậy à. · Tôi sẽ thử.</small></div></div>'
   '<div class="hint st">Phần 会話と表現 hay cắt đúng ô ③ hoặc ④ để em chọn câu đáp. Người kia kể bệnh → <b>それはいけませんね / 大変ですね</b>; người kia khuyên → <b>へー、そうなんですか / やってみます</b>.</div>')
vq('肩がこる', 1, 'Từ vựng いろどり 初級1 第16課')
vq('二日酔い', 2, 'Từ vựng いろどり 初級1 第16課')
bank('Đề 10', 25, '会話と表現')
bank('Đề 6', 1, '文字と語彙')
bank('Đề 17', 8, '文字と語彙')

kanji_block(16, ['体', '頭', '顔', '目', '耳', '口', '手', '足', '起きる', '歩く', '走る', '運動する'], [
    ('足をくじきました。', 'Tôi bị trẹo chân.'), ('この病院は、耳や鼻の病気のときに行きます。', 'Bệnh viện này đến khi bị bệnh tai, mũi.'),
    ('朝起きたときから、体がだるくて、頭が痛いんです。', 'Từ lúc thức dậy, người uể oải và đau đầu.'), ('のどを見ますね。口を開けてください。', 'Tôi xem họng nhé. Há miệng ra.'),
    ('歩いたり、走ったり、できるだけ運動するようにしています。', 'Tôi đi bộ, chạy… cố gắng vận động nhiều nhất có thể.'), ('眠いときは、顔を洗うといいですよ。', 'Khi buồn ngủ thì rửa mặt là được đấy.'),
    ('石けんでよく手を洗ってください。', 'Hãy rửa tay kỹ bằng xà phòng.'), ('スマホを見すぎて、目が悪くなりました。', 'Xem điện thoại quá nhiều nên mắt kém đi.')])
kq('走る', 3); kq('起きる', 4)
bank('Đề 13', 7, '文字と語彙')

sec18('Bài 16', 'Ngữ pháp', 'ぶんぽう', '4 mẫu · học mẫu nào làm ngay câu đề có mẫu đó', 30)
gram(16, '❶', 'Cách nối: động từ <b>thể từ điển</b> + といいですよ (寝る → 寝るといいですよ). Đề hay hỏi 2 kiểu: chọn đúng dạng trước と (温めると, không phải 温めても); hoặc chọn câu đáp lại lời khuyên: へー、そうなんですか (tự soạn).',
     (1,), [('Đề 26', 23, '会話と表現'), ('Đề 3', 27, '会話と表現')])
gram(16, '❷', 'Bỏ ます + すぎる: 食べます → 食べすぎる, します → しすぎる. Tính từ cũng đi được: 高い → 高すぎる, ふくざつ → ふくざつすぎる. Dạng すぎて = vì quá … nên …: 飲みすぎて、頭が痛い (tự soạn).',
     (1,), [('Đề 4', 22, '会話と表現'), ('Đề 9', 4, '文字と語彙'), ('Đề 28', 10, '文字と語彙')])
gram(16, '❸', 'Thể タ + り: 見た → 見たり, 読んだ → 読んだり (đuôi だ thì thành だり). Câu luôn kết bằng します / しています. Chỉ nêu vài việc tiêu biểu, ngoài ra còn việc khác (tự soạn).',
     (1,), [('Đề 4', 13, '会話と表現'), ('Đề 10', 11, '文字と語彙')])
gram(16, '❹', 'Thể từ điển / thể ナイ + ようにしています = thói quen mình đang cố giữ mỗi ngày. Câu hỏi đi kèm trong đề: 健康のために、何か気をつけていますか (tự soạn).',
     (1,), [('Đề 25', 23, '会話と表現'), ('Đề 1', 23, '会話と表現'), ('Đề 9', 16, '会話と表現')])

sec18('Bài 16', 'Nghe hiểu', 'ちょうかい', 'Câu nghe trong ngân hàng đề — đúng audio bài 16 (いろどり 16-04 · 16-05 · 16-06 · 16-12)', 15)
bank('Đề 1', 35, '聴解 · 16-12 · 〜たり')
bank('Đề 4', 34, '聴解 · 16-04 · 〜すぎ')
bank('Đề 25', 35, '聴解 · 16-05 · 〜といい')
bank('Đề 26', 35, '聴解 · 16-06 · 〜といい')
bank('Đề nghe 3', 20, '聴解 · 〜ようにしています')
bank('Đề nghe 3', 9, '聴解 · 〜たり')
sec18('Kỹ năng', 'Đọc hiểu', 'どっかい', 'Cách làm bài đọc JFT · áp phích, thông báo sức khỏe', 25)
rskill('rd4', 'Làm bài đọc JFT: 4 bước', 'tự soạn · dùng cho mọi bài đọc', [
    ('1', 'Đọc câu hỏi TRƯỚC', 'Gạch từ để hỏi: ' + jt('何・どうして・だれ・いつ・どれ') + ' và từ khóa: ' + jt('原因・予防・お礼')),
    ('2', 'Nhìn tiêu đề, đoán loại bài', jt('ポスター・お知らせ・メール・SNS') + ' → biết thông tin nằm ở đâu'),
    ('3', 'Tìm từ khóa trong bài', 'Bài hay viết khác câu hỏi: ' + jt('感染 ↔ かんせん') + ' · ' + jt('予防 ↔ 気をつけましょう')),
    ('4', 'So từng phương án với bài', 'Loại phương án trái ý hoặc bài không nói tới. Câu hỏi có ' + jt('ではない') + ' → tìm cái KHÔNG đúng')],
    'Không dịch cả bài. Đề JFT cho khoảng 1 phút mỗi câu đọc: đọc câu hỏi, tìm đúng chỗ, chọn, sang câu.')
rskill('rdposter', 'Áp phích · thông báo sức khỏe', 'tự soạn · Bài 16 phần 3, 4: tin ノロウイルス, áp phích インフルエンザ', [
    ('原因', 'Nguyên nhân', jt('〜を食べると、感染します') + ' · ' + jt('〜が原因で')),
    ('症状', 'Triệu chứng', jt('熱・せき・のどの痛み・だるさ') + ' · ' + jt('腹痛・おう吐・下痢')),
    ('予防', 'Phòng ngừa', jt('手洗い・うがい・マスク・加熱') + ' · ' + jt('〜ましょう／〜ないようにしましょう')),
    ('問', 'Câu hỏi hay gặp', jt('原因は何ですか') + ' · ' + jt('正しいものはどれですか') + ' · ' + jt('予防方法ではないのは'))],
    'Áp phích luôn chia khối có tiêu đề nhỏ (原因・症状・予防). Câu hỏi hỏi khối nào thì nhìn đúng khối đó.')
_q = EXAMS[T2ID['Đề 25']]['qs'][46]
M(k='x', key='rddemo')
sl('Làm mẫu · Đề 25 câu 47 <small>bấm → để hiện từng bước · tự soạn</small>',
   '<div class="qi rdq" style="grid-template-columns:1.2fr 1fr"><img src="' + pimg(_q['imgs'][0], 900) + '"><div>'
   + ''.join(f'<div class="exl c st" style="font-size:25px;margin-top:10px"><b style="color:#c42f66">{n}</b>　{t}</div>' for n, t in [
       ('①', 'Câu hỏi: ' + jt('ノロウイルスにかんせんする原因は何ですか') + ' → từ khóa <b>原因</b> (NGUYÊN NHÂN) và <b>かんせん</b> (lây nhiễm)'),
       ('②', 'Tìm chữ かんせん trong bài: ' + jt('カキなどの貝を生で食べたり…すると、かんせんすることがあります')),
       ('③', 'Đối chiếu: ' + jt('生のカキを食べること') + ' ✓ · rau, vận động, uống nước: bài không nói → loại'),
       ('④', 'Câu (2) hỏi ' + jt('正しいもの') + ' → nhìn khối ' + jt('よぼうのために') + ', so từng ý')]) + '</div></div>')
bank('Đề 25', 47, '読解 · ノロウイルス')
bank('Đề 25', 48, '読解 · ノロウイルス')
bank('Đề 16', 33, '読解 · áp phích cúm')
bank('Đề 16', 34, '読解 · áp phích cúm')
bank('Đề 27', 39, '読解 · áp phích cúm · ではない')
bank('Đề 6', 39, '読解 · lời khuyên sức khỏe')
bank('Đề 1', 47, '読解 · hội thoại sức khỏe')
bank('Đề 1', 48, '読解 · hội thoại sức khỏe')

# ===================== BÀI 17 =====================
M(k='x', key='intro17')
sl('Bài 17 · 兄がくれたお守りです <small>Đây là bùa hộ mệnh anh trai tôi tặng · 交際</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Học xong em làm được</h3><ul class="ck"><li>Chào hỏi khi đến thăm nhà người Nhật</li><li>Tặng quà và giải thích món quà</li><li>Nói đồ của mình ai tặng, mua ở đâu</li></ul></div>'
   '<div class="kcd kp"><h3>Đề JFT hay hỏi</h3><ul class="ck"><li>Hội thoại: おじゃまします・おじゃましました・お世話になりました</li><li>Ngữ pháp: もらう / くれる chọn đúng người</li><li>Nghe: món đồ này ai tặng · Đọc: email cảm ơn</li></ul></div></div>')
sec18('Bài 17', 'Từ vựng', 'ことば', 'Câu chào khi thăm nhà · quà tặng · gia đình', 15)
VISIT = [('ごめんください。', 'Xin lỗi, có ai ở nhà không ạ? (đứng ở cửa gọi)', 'khách'), ('いらっしゃい。どうぞ上がってください。', 'Chào bạn. Mời vào nhà.', 'chủ'),
         ('おじゃまします。', 'Xin phép làm phiền ạ. (lúc bước vào)', 'khách'), ('いつも妻がお世話になっています。', 'Cảm ơn bạn luôn giúp đỡ vợ tôi.', 'chủ'),
         ('足をくずしてもいいですか。', 'Tôi ngồi duỗi chân thoải mái được không?', 'khách'), ('ごちそうさまでした。', 'Cảm ơn vì bữa ăn.', 'khách'),
         ('おじゃましました。', 'Tôi xin phép về ạ. (lúc ra về)', 'khách')]
M(k='x', key='visit')
sl('Đến thăm nhà người Nhật <small>【訪問】 · bấm → để hiện</small>',
   '<div class="big2" style="grid-template-columns:330px 1fr;gap:24px"><div><img src="' + LI(17, 1, 330) + '" style="width:100%;border-radius:18px"><img src="' + LI(17, 2, 330) + '" style="width:100%;border-radius:18px;margin-top:10px"></div>'
   '<table class="tb3" style="font-size:22px"><tr><th>Câu</th><th>Nghĩa</th><th>Ai nói</th></tr>' + ''.join(f'<tr class="st"><td class="jpt" style="font-size:26px">{J(a)}</td><td><small style="font-size:19px">{html.escape(v)}</small></td><td class="p">{w}</td></tr>' for a, v, w in VISIT) + '</table></div>'
   '<div class="auR">' + AU('17-01') + '</div>')
M(k='x', key='ojama')
sl('Hai câu dễ lẫn nhất <small>おじゃまします ↔ おじゃましました · tự soạn</small>',
   '<div class="cmp">'
   f'<div class="st"><h3>Lúc bước vào nhà</h3><span class="jpt">{J("おじゃまします")}</span><small>Thể ます hiện tại: "tôi sắp làm phiền".</small><span class="jpt">{J("A：どうぞ、上がってください。")}</span><span class="jpt">{J("B：おじゃまします。")}</span></div>'
   f'<div class="st"><h3>Lúc ra về</h3><span class="jpt">{J("おじゃましました")}</span><small>Thể ました quá khứ: "tôi đã làm phiền".</small><span class="jpt">{J("A：また来てください。")}</span><span class="jpt">{J("B：ありがとうございます。おじゃましました。")}</span></div></div>'
   '<div class="hint st">Rời một nơi ở lâu ngày (chuyển nhà, nghỉ việc, về nước) thì nói <b>お世話になりました</b> — cảm ơn đã giúp đỡ suốt thời gian qua.</div>')
bank('Đề 3', 29, '会話と表現')
bank('Đề 5', 19, '会話と表現')
bank('Đề 16', 17, '会話と表現')
GIFT = ['コーヒー', 'お茶', 'お酒', '調味料', 'お菓子', 'カップ', 'キーホルダー', 'ペン', 'お守り', '絵葉書', '写真集', '飾り', '人形', 'Tシャツ', 'かばん / バッグ']
M(k='x', key='gift')
sl('Quà mang từ nước mình <small>【お土産】 · bấm ô để hiện</small>', dic([dw(w) for w in GIFT], 5, True) + '<div class="auR">' + AU('17-05') + '</div>')
FAM = [('父', 'ちち', 'お父さん', 'おとうさん', 'bố'), ('母', 'はは', 'お母さん', 'おかあさん', 'mẹ'), ('兄', 'あに', 'お兄さん', 'おにいさん', 'anh trai'), ('姉', 'あね', 'お姉さん', 'おねえさん', 'chị gái'),
       ('弟', 'おとうと', '弟さん', 'おとうとさん', 'em trai'), ('妹', 'いもうと', '妹さん', 'いもうとさん', 'em gái'), ('子ども', 'こども', 'お子さん', 'おこさん', 'con'),
       ('息子', 'むすこ', '息子さん', 'むすこさん', 'con trai'), ('娘', 'むすめ', '娘さん', 'むすめさん', 'con gái'), ('夫', 'おっと', 'ご主人', 'ごしゅじん', 'chồng (tự soạn bổ sung)'), ('妻', 'つま', '奥さん', 'おくさん', 'vợ (tự soạn bổ sung)')]
M(k='x', key='fam')
sl('Gia đình <small>【家族】 · trái: nhà mình (自分の家族) · hồng: nhà người khác (ほかの人の家族) · bấm → để hiện</small>',
   '<div class="fam">' + ''.join(
       f'<div class="st"><div class="v">{v}</div><div class="jpt"><ruby>{a}<rt>{ar}</rt></ruby></div><div class="jpt p"><ruby>{b2}<rt>{br}</rt></ruby></div></div>' for a, ar, b2, br, v in FAM) + '</div>'
   + '<div style="display:flex;gap:10px;margin-top:14px">' + AU('17-18', 'nhà mình') + AU('17-19', 'nhà người khác') + '</div>')
M(k='x', key='famuse')
sl('Nói về nhà mình hay nhà người khác? <small>tự soạn</small>',
   '<div class="cmp">'
   f'<div class="st"><h3>Kể với người ngoài về nhà mình</h3><span class="jpt">{J("これは、兄がくれたお守りです。")}</span><span class="jpt">{J("これは、母が作ったんです。")}</span><small>Dùng 兄・母: khiêm tốn, không thêm さん.</small></div>'
   f'<div class="st"><h3>Hỏi về nhà người khác</h3><span class="jpt">{J("お兄さんは、今、インドネシア？")}</span><span class="jpt">{J("お母さんが作ったの？すごいね。")}</span><small>Dùng お兄さん・お母さん: kính trọng.</small></div></div>'
   '<div class="hint st">Đề đọc chữ Hán hay đặt <b>お兄さん・お姉さん・お父さん</b> cạnh cách đọc gần giống: おにいさん ↔ おねえさん ↔ おにさん. Nhớ: お兄さん kéo dài bằng い, お姉さん kéo dài bằng え.</div>')
vq('調味料', 5, 'Từ vựng いろどり 初級1 第17課')
vq('お守り', 6, 'Từ vựng いろどり 初級1 第17課')
bank('Đề 14', 1, '文字と語彙')
bank('Đề 22', 2, '文字と語彙')

kanji_block(17, ['お父さん', 'お母さん', 'お兄さん', 'お姉さん', '兄', '姉', '弟', '妹', '夫', '妻', '両親'], [
    ('夫にプレゼントをもらいました。', 'Tôi nhận quà từ chồng.'), ('お兄さんはお元気ですか？', 'Anh trai bạn có khỏe không?'),
    ('国から、弟と妹が遊びに来ました。', 'Em trai và em gái từ quê sang chơi.'), ('両親は、兄といっしょに住んでいます。', 'Bố mẹ tôi sống cùng anh trai.'),
    ('このお菓子、姉が作ったんです。', 'Bánh này chị gái tôi làm.'), ('お父さん、お母さんによろしくお伝えください。', 'Cho tôi gửi lời hỏi thăm bố mẹ bạn.'),
    ('いつも妻がお世話になっています。', 'Cảm ơn bạn luôn giúp đỡ vợ tôi.')])
bank('Đề 15', 7, '文字と語彙')
kq('弟', 7); kq('両親', 8)

sec18('Bài 17', 'Ngữ pháp', 'ぶんぽう', 'Câu bổ nghĩa cho danh từ · thể タ · もらう · くれる', 30)
gram(17, '❶', 'Câu giải thích đứng TRƯỚC danh từ, dùng thể thường: 母が作った ＋ セーター. Đã làm → thể タ; sắp làm → thể từ điển (明日使うお皿) (tự soạn).',
     (1, 2), [('Đề 17', 17, '文字と語彙')])
p = GPt(17, '◆')
M(k='x', key='ta')
sl('Thể タ = thể thường quá khứ <small>文法ノート 初級1 第17課 ◆ 丁寧形・普通形（動詞：過去）</small>',
   '<table class="tb3"><tr><th>Nhóm</th><th>丁寧形 · V-ました</th><th>普通形 · thể タ</th></tr>'
   + ''.join(f'<tr class="st"><td>{g}</td><td class="jpt">{J(a)}</td><td class="jpt p">{J(b2)}</td></tr>' for g, a, b2 in [
       ('Nhóm 1', '買いました・持ちました・撮りました', '買った・持った・撮った'), ('Nhóm 1', '書きました・行きました', '書いた・行った'), ('Nhóm 1', '飲みました・遊びました', '飲んだ・遊んだ'),
       ('Nhóm 2', '食べました・見ました', '食べた・見た'), ('Nhóm 3', 'しました・来ました', 'した・来た')]) + '</table>'
   '<div class="hint st">Cách nhớ nhanh: lấy <b>thể テ</b> rồi đổi て→た, で→だ (撮って → 撮った, 飲んで → 飲んだ). 行く là ngoại lệ: 行って → 行った (tự soạn).</div>')
gq(17, '◆', 0); gq(17, '◆', 1)
gram(17, '❷', 'Chủ ngữ là người NHẬN (thường là tôi): 私は 友だち<b>に</b>／<b>から</b> 花をもらいました. に ở đây = から (từ ai) (tự soạn).',
     (1, 2), [])
gram(17, '❸', 'Chủ ngữ là người CHO, người nhận luôn là tôi (hoặc người nhà mình): 兄<b>が</b>（私に）お守りをくれました. Thấy 「người + が」 → くれる; thấy 「người + に／から」 → もらう (tự soạn).',
     (1, 2), [('Đề 9', 13, '会話と表現')])

sec18('Bài 17', 'Nghe hiểu', 'ちょうかい', 'Câu nghe trong ngân hàng đề — đúng audio bài 17 (17-07 · 17-09 · 17-10 · 17-13 · 17-14)', 15)
bank('Đề nghe 3', 3, '聴解 · 17-07 · quà là gì')
bank('Đề 4', 35, '聴解 · 17-09 · quà là gì')
bank('Đề 25', 36, '聴解 · 17-10 · quà là gì')
bank('Đề 26', 36, '聴解 · 17-13 · ai tặng')
bank('Đề 1', 36, '聴解 · 17-14 · ai làm')
sec18('Bài 17', 'Đọc hiểu', 'どっかい', 'Email cảm ơn · bài kể chuyện nhận quà', 10)
rskill('rdmail', 'Đọc email cảm ơn', 'tự soạn · Bài 17 phần 4: お礼のメール', [
    ('1', 'Dòng đầu: gửi ai', jt('〜さん') + ' = người nhận · tên cuối thư = người viết'),
    ('2', 'Câu cảm ơn mở đầu', jt('今日はありがとうございました') + ' → biết thư cảm ơn chuyện gì'),
    ('3', 'Chuyện cụ thể', jt('〜がおいしかったです・〜をいただきました') + ' → câu hỏi ' + jt('何のお礼') + ' nằm ở đây'),
    ('4', 'Câu kết', jt('今度〜・また〜・ご家族によろしく') + ' → câu hỏi "người viết sẽ làm gì" nằm ở đây')],
    'Chỗ dễ nhầm: thư có nhắc nhiều thứ (ảnh, món ăn, quà). Hỏi "cảm ơn về gì" thì chọn thứ đi sau ありがとう / đang được nói tới, không chọn thứ hẹn lần sau.')
bank('Đề 9', 37, '読解 · email cảm ơn')
bank('Đề 5', 37, '読解 · もらう')

# ===================== BÀI 18 =====================
M(k='x', key='intro18')
sl('Bài 18 · 何かプレゼントをあげませんか？ <small>Mình tặng quà gì đó không? · お祝い</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Học xong em làm được</h3><ul class="ck"><li>Chúc mừng sinh nhật, kết hôn, sinh con, thi đỗ</li><li>Bàn với bạn tặng quà gì</li><li>Truyền lại điều nghe được: 〜そうです・〜と言っていました</li></ul></div>'
   '<div class="kcd kp"><h3>Đề JFT hay hỏi</h3><ul class="ck"><li>Nghe: chúc mừng chuyện gì · tặng gì</li><li>Ngữ pháp: あげる・くれる・もらう · 〜そうです</li><li>Đọc: bài đăng sinh nhật trên mạng xã hội</li></ul></div></div>')
sec18('Bài 18', 'Từ vựng', 'ことば', 'Dịp chúc mừng · quà tặng · lời chúc', 12)
M(k='x', key='oiwai')
sl('Dịp chúc mừng a–d · Quà tặng a–h <small>【お祝い】【プレゼント】 · bấm ô để hiện từ và nghĩa</small>',
   dic([dw(w) for w in ['誕生日', '結婚 / 結婚する', '出産 / 子どもが生まれる', '合格 / 合格する', 'フォトフレーム', '時計', 'ネクタイ', 'アクセサリー', 'ハンカチ', '花', 'ケーキ', 'ギフトカード']], 6) + AU('18-08'))
WISH = [('お誕生日おめでとうございます。', 'Chúc mừng sinh nhật.'), ('ご結婚おめでとうございます。お幸せに。', 'Chúc mừng kết hôn. Chúc hạnh phúc.'),
        ('お子さんが生まれたそうですね。おめでとうございます。', 'Nghe nói anh mới có em bé. Chúc mừng anh.'), ('合格したそうですね。おめでとうございます。', 'Nghe nói bạn thi đỗ. Chúc mừng.'),
        ('乾杯！', 'Cạn ly! (đầu buổi tiệc)'), ('お世話になりました。', 'Cảm ơn đã giúp đỡ thời gian qua. (người ra đi nói)'),
        ('大切にします。', 'Tôi sẽ giữ gìn cẩn thận. (khi nhận quà)'), ('お元気で。', 'Giữ gìn sức khỏe nhé. (tiễn người đi xa)')]
M(k='x', key='wish')
sl('Lời chúc · tiệc chia tay <small>18-01 → 18-04 · 18-13 · bấm → để hiện từng câu</small>',
   '<div class="kz">' + ''.join(f'<div class="st on"><span class="jpt">{J(a)}</span><small>{html.escape(v)}</small></div>' for a, v in WISH) + '</div>'
   '<div class="hint st">Nhận được quà → <b>大切にします</b>; người sắp đi → <b>お世話になりました</b>; người ở lại tiễn → <b>お元気で</b>. Đề hay trộn 3 câu này với ごめんください để em chọn.</div>')
bank('Đề 16', 3, '文字と語彙')
bank('Đề 21', 4, '文字と語彙')
bank('Đề 15', 21, '会話と表現')

kanji_block(18, ['誕生日', '結婚', '合格する', '男の子', '女の子', '生まれる', 'お祝い', '幸せ', '思う', '選ぶ', '時計'], [
    ('JLPTに合格しました。', 'Tôi đã đỗ JLPT.'), ('ご結婚おめでとうございます。お幸せに。', 'Chúc mừng kết hôn. Chúc hạnh phúc.'),
    ('誕生日プレゼントは、私が選んでもいいですか？', 'Quà sinh nhật để tôi chọn được không?'), ('お祝いには、時計がいいと思います。', 'Tôi nghĩ quà mừng thì đồng hồ là hợp.'),
    ('お子さんが生まれたそうですね。男の子ですか？女の子ですか？', 'Nghe nói anh/chị mới có em bé. Bé trai hay bé gái?')])
bank('Đề 4', 9, '文字と語彙')
bank('Đề 4', 12, '文字と語彙')
bank('Đề 15', 6, '文字と語彙')
bank('Đề 22', 12, '文字と語彙')

sec18('Bài 18', 'Ngữ pháp', 'ぶんぽう', '〜そうです · あげる / くれる / もらう · 〜と言っていました · 〜と思います', 35)
gram(18, '❶', 'Nguồn tin: TV, dự báo thời tiết, người khác kể. Danh từ / tính từ ナ thêm だ: 雨だそうです (tự soạn).',
     (), [])
M(k='x', key='soutb')
sl('Thể thường + そうです <small>文法ノート 初級1 第18課 ❶ · bấm → để hiện từng dòng</small>',
   '<table class="tb3" style="font-size:24px"><tr><th></th><th>Khẳng định (bây giờ / đã qua)</th><th>Phủ định (bây giờ / đã qua)</th></tr>' + ''.join(
       f'<tr class="st"><td>{h}</td><td class="jpt">{J(a)}</td><td class="jpt">{J(n)}</td></tr>' for h, a, n in [
           ('Danh từ', '誕生日だそうです／誕生日だったそうです', '誕生日じゃないそうです／じゃなかったそうです'),
           ('Tính từ ナ', '暇だそうです／暇だったそうです', '暇じゃないそうです／暇じゃなかったそうです'),
           ('Tính từ イ', '暑いそうです／暑かったそうです', '暑くないそうです／暑くなかったそうです'),
           ('Động từ', '行くそうです／行ったそうです', '行かないそうです／行かなかったそうです')]) + '</table>')
M(k='x', key='soucmp')
sl('Nghe nói ↔ Trông có vẻ <small>そうです ↔ 〜そう · tự soạn · Đề 1 câu 20 đặt 2 mẫu này cạnh nhau</small>',
   '<div class="cmp">'
   f'<div class="st"><h3>Nghe nói (Bài 18)</h3><span class="jpt">{J("甘いそうです。")}</span><small>Thể thường + そうです: tôi nghe người khác nói là ngọt.</small><span class="jpt">{J("午後から雨が降るそうですよ。")}</span><small>Nghe dự báo nói chiều mưa.</small></div>'
   f'<div class="st"><h3>Trông có vẻ (đã học Bài 15)</h3><span class="jpt">{J("甘そうですね。")}</span><small>Tính từ bỏ い + そう: nhìn thấy trước mắt, đoán là ngọt.</small><span class="jpt">{J("具合が悪そうですね。")}</span><small>Trông bạn có vẻ không khỏe.</small></div></div>'
   '<div class="hint st">Nhìn tận mắt món đồ / người trước mặt → <b>甘そう</b>. Nghe tin, xem TV, dự báo → <b>甘いそう</b>.</div>')
gq(18, '❶', 1); gq(18, '❶', 2)
bank('Đề 1', 24, '会話と表現'); bank('Đề 4', 24, '会話と表現'); bank('Đề 1', 20, '会話と表現')
gram(18, '❷', 'Chủ ngữ là người CHO, người nhận đi với に: 母に花をあげました. Người nhận là tôi thì KHÔNG dùng あげる (đổi sang くれる). 何かあげませんか = rủ nhau cùng tặng (tự soạn).',
     (2,), [('Đề 4', 23, '会話と表現')])
M(k='x', key='ageru')
sl('あげる · くれる · もらう <small>文法ノート 初級1 第18課 ◆ · sơ đồ trong sách · bấm → để hiện</small>',
   '<div class="big2" style="grid-template-columns:480px 1fr"><img src="' + LI(18, 20, 480) + '" style="width:100%;border-radius:18px;background:#fff">'
   '<table class="tb3"><tr><th>Động từ</th><th>Chủ ngữ</th><th>Ví dụ</th></tr>'
   + ''.join(f'<tr class="st"><td class="jpt p">{a}</td><td>{b2}</td><td class="jpt">{J(c)}</td></tr>' for a, b2, c in [
       ('あげる', 'người cho → người khác', 'ミゲルさんはフエンさんにプレゼントをあげました。'),
       ('くれる', 'người cho → TÔI', 'ミゲルさんは私にプレゼントをくれました。'),
       ('もらう', 'người nhận (に／から người cho)', '私はミゲルさんにプレゼントをもらいました。')]) + '</table></div>'
   '<div class="hint st">Hỏi 1 câu là chọn được: <b>đồ đi về phía tôi?</b> Có → くれる (người cho làm chủ ngữ) hoặc もらう (tôi làm chủ ngữ). Không → あげる (tự soạn).</div>')
gq(18, '◆', 0); gq(18, '◆', 1); gq(18, '◆', 2)
bank('Đề 2', 33, '読解 · あげる')
gram(18, '❸', 'Truyền lại đúng lời một người cụ thể đã nói. Câu trong と dùng thể thường: 休みだ・遅れる・暑い. Đề nghe hỏi 「〜と言っていますか」 → tìm câu chính người đó nói (tự soạn).',
     (2,), [('Đề 25', 29, '聴解 · と言っています')])
gram(18, '❹', 'Ý kiến của mình: thể thường + と思います. Danh từ / tính từ ナ phải có だ: 独身だと思います; tính từ イ giữ nguyên: 使いやすいと思います (tự soạn).',
     (2,), [('Đề 5', 22, '会話と表現'), ('Đề 10', 18, '会話と表現')])

sec18('Bài 18', 'Nghe hiểu', 'ちょうかい', 'Câu nghe trong ngân hàng đề — đúng audio bài 18 (18-01 · 18-02 · 18-03 · 18-10)', 15)
bank('Đề nghe 1', 10, '聴解 · 18-01 · chúc mừng gì')
bank('Đề nghe 2', 4, '聴解 · 18-02 · chúc mừng gì')
bank('Đề nghe 3', 2, '聴解 · 18-03 · chúc mừng gì')
bank('Đề nghe 1', 11, '聴解 · 18-10 · tiệc chia tay')
bank('Đề nghe 1', 12, '聴解 · 18-10 · tặng gì')
sec18('Bài 18', 'Đọc hiểu', 'どっかい', 'Bài đăng mạng xã hội · tập quán tặng quà', 15)
rskill('rdsns', 'Đọc bài đăng mạng xã hội', 'tự soạn · Bài 18 phần 4: bài đăng sinh nhật', [
    ('1', 'Ai viết, khi nào', 'Tên trên cùng = người viết · ' + jt('22時間前') + ' = đăng 22 giờ trước'),
    ('2', 'Câu đầu = chủ đề', jt('誕生日のメッセージありがとうございました') + ' → bài cảm ơn lời chúc sinh nhật'),
    ('3', 'Ai làm gì với ai', jt('〜さん、〜さんといっしょに') + ' → đếm số người · ' + jt('AがBをくれました') + ' → A tặng'),
    ('4', 'Bình luận bên dưới', 'Là của người khác, không phải người viết. Câu hỏi về người viết thì chỉ đọc phần trên')],
    'Chỗ dễ nhầm: 「日本に来て、はじめての誕生日」 = sinh nhật đầu tiên ở Nhật, KHÔNG phải sinh nhật đầu tiên trong đời; ai tặng món nào phải nhìn đúng tên trước が.')
bank('Đề 7', 39, '読解 · bài đăng sinh nhật')
bank('Đề 7', 40, '読解 · bài đăng sinh nhật')
bank('Đề 29', 46, '読解 · bài đăng sinh nhật')
bank('Đề 10', 41, '読解 · tập quán tặng quà')

# ===== Tổng kết
rskill('rdsum', 'Tổng kết kỹ năng đọc', 'tự soạn · 3 loại bài hôm nay', [
    ('ポスター', 'Áp phích, thông báo', 'Nhìn khối có tiêu đề: ' + jt('原因・症状・予防') + ' → hỏi khối nào đọc khối đó'),
    ('メール', 'Email cảm ơn', jt('何のお礼') + ' → câu sau ありがとう · ' + jt('これから') + ' → câu kết'),
    ('SNS', 'Bài đăng mạng xã hội', 'Người viết ở trên, bình luận ở dưới · ai tặng gì: nhìn tên trước ' + jt('が') + ' của ' + jt('くれました')),
    ('全部', 'Mọi bài', 'Đọc câu hỏi trước → tìm từ khóa → so từng phương án → loại cái bài không nói')])
M(k='x', key='summary')
sl('Tổng kết buổi 18', '<div class="kgr g3" style="grid-template-columns:repeat(3,1fr)">'
   '<div class="kcd kb"><h3>Bài 16</h3><ul class="ck"><li>V-るといいですよ</li><li>V-すぎます</li><li>V-たり、V-たりします</li><li>V-る／V-ない ようにしています</li><li>頭・顔・目・耳・口・手・足・体</li></ul></div>'
   '<div class="kcd kp"><h3>Bài 17</h3><ul class="ck"><li>V(thể thường)+N</li><li>V-ました → thể タ</li><li>人に物をもらいます</li><li>人が物をくれます</li><li>おじゃまします／おじゃましました</li></ul></div>'
   '<div class="kcd kb"><h3>Bài 18</h3><ul class="ck"><li>S(thể thường)そうです</li><li>人に物をあげます</li><li>あげる・くれる・もらう</li><li>〜と言っていました · 〜と思います</li><li>おめでとう · お幸せに · 大切にします</li></ul></div></div>')
M(k='x', key='end')
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">おつかれさまでした！</div><h1>Hết いろどり 初級1<br><span>Buổi sau: luyện đề tổng hợp</span></h1><p>Về nhà làm lại các câu đề trong buổi này ở tab Làm đề</p></div>{CR}</section>''')

used = set(''.join(KUSED))
out = (HEAD2.replace('<title>Kính ngữ trong JFT-Basic</title>', '<title>Cấp tốc · Buổi 18 · いろどり 初級1 第16・17・18課</title>').replace('</head>', EXTRA2 + '</head>', 1) + ''.join(S)
       + '<script>window.KVG=' + json.dumps({c: KVG[c] for c in used if c in KVG}, ensure_ascii=False, separators=(',', ':')) + '</script>' + KVGJS + TAIL + VSTEP
       )
open(R + 'public/tailieu/Buoi18_Shokyu1_Bai16_17_18.html', 'w').write(out)
print(len(S), 'slides', len(out) // 1024, 'KB')
