import re
R = '/home/claude/anhtrong-jft-app/'
_src = open(R + 'src/tailieu_src/tongon_nhapmon_build.py').read()
exec(_src[:_src.index('# ---------------- BUỔI 1')])
exec(_src[_src.index('def exq('):_src.index('RDSKILL = {')])
A = R + 'src/tailieu_src/s1b02/'

def fimg(path, w=640):
    im = Image.open(path).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=82, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
L = lambda i: fimg(A + f'l{i:02d}.jpg')
Y = lambda i: fimg(R + f'public/app/media/gimg/Y_image{i}.jpg')
def au(t):
    return 'data:audio/mpeg;base64,' + base64.b64encode(open(A + t + '.mp3', 'rb').read()).decode()
AUD = lambda t, lab='': f'<div class="aud"><span>🔊 {t}{(" · " + lab) if lab else ""}</span><audio controls preload="none" src="{au(t)}"></audio></div>'

EXTRA = '''
.aud{display:inline-flex;align-items:center;gap:12px;background:#fff;border-radius:99px;padding:6px 8px 6px 20px;box-shadow:0 6px 18px #0d2b4014;margin:0 12px 12px 0}.aud span{font:700 22px Quicksand,sans-serif;color:#0d5a8c}.aud audio{height:44px;width:330px}
.big2{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:start}
.pic{background:#fff;border-radius:22px;padding:12px;box-shadow:0 8px 24px #0d2b4012;text-align:center}.pic img{width:100%;max-height:300px;object-fit:contain;display:block}.pic figcaption{font-size:24px;font-weight:700;color:#0d5a8c;margin-top:6px}
.pic .jpt{font-size:30px;line-height:1.6;margin-top:6px}.pic .jpt rt{font-size:.5em}.pic .vi{font-size:22px;color:#47647a}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.g5{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.g3 .pic img{max-height:260px}.g4 .pic img{max-height:210px}
.lbl{display:inline-block;border-radius:99px;padding:4px 16px;font:800 22px Quicksand,sans-serif;color:#fff;background:#0d5a8c;margin-top:8px}.lbl.p{background:#c42f66}
.pat{background:#0d5a8c;color:#fff;border-radius:22px;padding:22px 30px;font-family:"Klee One",serif;font-weight:600;font-size:48px;line-height:1.5;display:inline-block}.pat rt{font-size:.45em}.pat em{font-style:normal;color:#ffd166}
.pmean{font-size:32px;font-weight:700;color:#0d5a8c;margin:10px 0 16px}
.exl{background:#fff;border-radius:18px;padding:16px 24px;box-shadow:0 6px 18px #0d2b4010;font-size:36px;line-height:1.75;margin-top:14px}.exl rt{font-size:.45em}.exl small{display:block;font-size:24px;color:#47647a;line-height:1.4}
.exp{font-size:28px;line-height:1.6;background:#fff;border-radius:18px;padding:18px 24px;box-shadow:0 6px 18px #0d2b4010;margin-top:14px}.exp b{color:#c42f66}.exp .jpt{font-size:30px}.exp rt{font-size:.5em}
.tline{position:relative;height:150px;margin:20px 10px 10px}.tline .ln{position:absolute;left:0;right:0;top:70px;height:6px;background:#9fb6c8;border-radius:3px}
.tline .pt{position:absolute;top:56px;width:34px;height:34px;border-radius:50%;background:#c42f66;border:6px solid #fff;box-shadow:0 2px 8px #0003;transform:translateX(-50%)}
.tline .tx{position:absolute;top:0;transform:translateX(-50%);font:800 26px Quicksand,"Klee One",sans-serif;white-space:nowrap;color:#0d2b40}.tline .bx{position:absolute;top:104px;transform:translateX(-50%);font:700 24px Quicksand,"Klee One",sans-serif;white-space:nowrap;color:#47647a}
.tline .span{position:absolute;top:62px;height:22px;border-radius:11px;background:#ffd16699;border:3px solid #f2a93b}
.tf{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:10px}.tf>div{background:#fff;border-radius:16px;padding:8px 10px;text-align:center;box-shadow:0 6px 18px #0d2b4010}
.tf .v{font-family:"Klee One",serif;font-weight:600;font-size:36px}.tf .a{font-family:"Klee One",serif;font-weight:600;font-size:36px;color:#c42f66}.tf rt{font-size:.45em}
.fill{font-size:34px;line-height:2;background:#fff;border-radius:18px;padding:14px 26px;box-shadow:0 6px 18px #0d2b4010}.fill rt{font-size:.45em}.fill .bl{display:inline-block;min-width:150px;border-bottom:4px solid #c42f66;text-align:center}.fill .bl span{color:#c42f66}
.dlg{font-size:34px;line-height:1.85;background:#fff;border-radius:20px;padding:18px 28px;box-shadow:0 6px 18px #0d2b4010}.dlg rt{font-size:.45em}.dlg b{display:inline-block;width:44px;color:#0d5a8c}.dlg .sw{background:#fff0f5;color:#c42f66;border-radius:10px;padding:0 10px}.dlg small{display:block;font-size:22px;color:#47647a;line-height:1.3;margin:-4px 0 6px 44px}
.ktb2 td{font-size:30px}
.qz h2.q.qlong{font-size:30px!important;line-height:1.8!important}
.te1{display:grid;grid-template-columns:1fr 1fr;gap:16px 22px}.tg{background:#fff;border-radius:18px;border:3px solid;overflow:hidden;box-shadow:0 6px 18px #0d2b4010}
.tr{color:#fff;font:800 26px Quicksand,"Klee One",sans-serif;padding:6px 16px}
.mr{display:grid;grid-template-columns:1fr 50px 1fr;align-items:center;padding:6px 18px;font-family:"Klee One",serif;font-weight:600;font-size:40px;line-height:1.1;border-top:1px dashed #e3ebf2}.mr:first-of-type{border-top:0}
.mr small{display:block;font-size:20px;color:#6b8296;font-family:Quicksand,"Klee One",sans-serif;margin-top:2px}.mr s{color:#9fb3c4;text-decoration-thickness:3px}.mr .ma{color:#9fb3c4;font-family:Quicksand;font-size:34px}
.te3 .kcd{font-size:30px}.te3 .kex b,.te3 .kcd>b{color:#c42f66;font-weight:800}.te3 .kex{font-size:34px!important;line-height:1.7}.tr{font-size:30px!important}
.clw{display:flex;flex-wrap:wrap;gap:22px 26px;justify-content:center;align-content:center;flex:1;padding:6px 10px}
.cld{position:relative;border:0;cursor:pointer;background:#fff;min-width:200px;height:132px;padding:10px 30px;border-radius:80px 90px 70px 85px/70px 60px 80px 65px;box-shadow:0 10px 26px #0d5a8c26,inset 0 -8px 0 #e6f1fb;display:flex;flex-direction:column;align-items:center;justify-content:center;transition:transform .2s}
.cld:nth-child(3n){transform:rotate(-2deg)}.cld:nth-child(3n+1){transform:rotate(2deg) translateY(8px)}.cld:hover{transform:scale(1.06)}
.cld i{position:absolute;left:-10px;top:-12px;width:46px;height:46px;border-radius:50%;background:#c42f66;color:#fff;font:800 24px Quicksand,sans-serif;font-style:normal;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px #c42f6655}
.cld .cw{font-family:"Klee One",serif;font-weight:600;font-size:52px;line-height:1.1;color:#0d2b40}
.cld .cr2{display:none;font:800 24px Quicksand,"Klee One",sans-serif;color:#0d5a8c;margin-top:4px}.cld .cr2 small{display:block;font-size:16px;color:#c42f66;letter-spacing:1px}
.cld.on .cr2{display:block}.cld.ck{visibility:hidden;opacity:0;transition:opacity .4s,transform .2s}.cld.ck.sh{visibility:visible;opacity:1}.cld.on{background:#fff8e6}
.shf{margin-left:auto;border:0;border-radius:99px;background:#0d5a8c;color:#fff;font:700 22px Quicksand,sans-serif;padding:8px 22px;cursor:pointer}
.ck{font-size:28px!important;line-height:1.6!important}.kdh{margin-top:-8px}
.kdt{font-size:25px!important}.kdt td{padding:8px 12px!important}.kdt .kk{font-size:44px!important}.kdw{font-size:90px!important}.kdv{font-size:34px!important}.kdm{font-size:34px!important;margin:2px 0 12px!important}
.kdn{font-size:24px!important;padding:10px 16px!important;margin-top:10px!important}.kde{font-size:30px!important;padding:8px 16px!important;margin-top:10px!important;line-height:1.6!important}.kde small{font-size:22px!important}
.qbig.sm{font-size:64px}.aud audio{width:230px}.pic .aud{margin:8px 0 0}.pic .aud span{font-size:18px}.pic .aud audio{width:200px;height:38px}
.tline{height:128px;margin:6px 10px 4px;flex-shrink:0}.tline .ln{top:52px}.tline .pt{top:38px}.tline .span{top:44px}.tline .bx{top:84px}
.ktb2 td{padding:8px 18px!important}.exl.c{font-size:30px;padding:10px 20px;margin-top:10px}.pat{font-size:42px;padding:14px 26px}.g4 .pic img{max-height:290px}.ktb2 .jpt{font-size:34px}
'''
HEAD2 = HEAD.replace('</style></head>', EXTRA + '</style></head>', 1)

S = []
CR = '<div class="cr">いろどり 初級1 第2課 · Anh Trọng Dạy JFT · 出典：いろどり 生活の日本語 初級1 (Quỹ Giao lưu Quốc tế Nhật Bản), 文法ノート いろどり · nét viết: KanjiVG (CC BY-SA 3.0) · bảng tóm tắt, sơ đồ, câu hỏi đánh dấu tự soạn</div>'
def sl(t, body, cls=''):
    S.append(f'<section class="slide{(" " + cls) if cls else ""}">{("<h2>" + t + "</h2>") if t else ""}{body}{CR}</section>')
NQ = [0]
def quiz(qhtml, opts, a, expl, src, pic=None, big=None, extra=''):
    NQ[0] += 1; ks = 'abcd'
    ob = ''.join(f'<button class="o" data-k="{ks[i]}"><b>{ks[i]}</b><span class="jp ot">{o}</span><i></i><em></em></button>' for i, o in enumerate(opts))
    op = f'<div class="opts list" data-a="{ks[a]}">{ob}</div>'
    if pic: body = f'<div class="qi"><img src="{pic}">{op}</div>'
    elif big: body = f'<div class="qi"><div class="qbig">{big}</div>{op}</div>'
    else: body = op
    S.append(f'<section class="slide qz{" ls" if extra else ""}"><div class="kk2">Luyện tập {NQ[0]} <span class="src">{src}</span></div><h2 class="jp q">{qhtml}</h2>{extra}{body}<div class="ex{" lex" if extra else ""}"><b>Đáp án: {ks[a]}</b> — {expl}</div>{"<button class=lsb onclick=" + chr(34) + "this.previousElementSibling.classList.toggle(&quot;open&quot;)" + chr(34) + ">📄 Script</button>" if extra else ""}{CR}</section>')

DICSS = ('<style>.dic{display:grid;grid-template-columns:repeat(5,1fr);gap:16px 18px}.dic>div{background:#fff;border-radius:18px;padding:10px 12px 12px;box-shadow:0 6px 18px #0d2b4012;position:relative}'
         '.dic img{width:100%;height:112px;object-fit:cover;border-radius:12px;display:block}.dic .dl{position:absolute;left:4px;top:4px;width:38px;height:38px;border-radius:50%;background:#c42f66;color:#fff;font:800 22px Quicksand,sans-serif;display:flex;align-items:center;justify-content:center}'
         '.dic .dp{position:absolute;right:8px;top:80px;width:42px;height:42px;border-radius:50%;border:0;background:#0d5a8c;color:#fff;font-size:18px;cursor:pointer;box-shadow:0 3px 8px #0003}'
         '.dic .wl{min-height:86px;border-bottom:3px dashed #c3d3e0;margin-top:6px;text-align:center;display:flex;flex-direction:column;justify-content:flex-end}'
         '.dic .wl .w{font-family:"Klee One",serif;font-weight:600;font-size:23px;line-height:1.45;color:#0d2b40}.dic .wl .w rt{font-size:.5em}.dic .wl .m{font-size:17px;font-weight:700;color:#c42f66;line-height:1.3;margin-bottom:4px}</style>')

def shuf(right, wrong, seed):
    opts = [right] + wrong[:3]; k = seed % len(opts); opts = opts[k:] + opts[:k]; return opts, opts.index(right)

import os, html, json, base64, io
# ===== DỮ LIỆU BÀI 3 & 4 (いろどり 初級1 第3課 · 第4課) — chủ đề 季節と天気
import json as _json
B = {3: R + 'src/tailieu_src/s1b03/', 4: R + 'src/tailieu_src/s1b04/'}
def au_of(bai, t):
    return 'data:audio/mpeg;base64,' + base64.b64encode(open(B[bai] + t + '.mp3', 'rb').read()).decode()
def AU(bai, t, lab=''):
    return f'<div class="aud"><span>🔊 {t}{(" · " + lab) if lab else ""}</span><audio controls preload="none" src="{au_of(bai, t)}"></audio></div>'
def LS(bai, t):
    return f'<div class="lsn"><audio controls preload="none" src="{au_of(bai, t)}"></audio></div>'
def IMG(path, w=520):
    return fimg(path, w) if path and os.path.exists(path) else ''
DOCIMG = lambda w: IMG(R + 'public/app/media/doc/' + w['img']) if w.get('img') else ''
GR = {g['bai']: g for g in GRAM if g['lv'] == '初級1' and g['bai'] in (3, 4)}
GP = {b: {p['no']: p for p in GR[b]['points'] if 'quiz' in p and p.get('quiz')} for b in GR}
V = {b: [w for w in DOCS['vocab']['初級1'] if w['b'] == b] for b in (3, 4)}
K1 = {k['w']: k for k in DOCS['kanji']['初級1']}
LET = 'abcdefghijkl'
def BL(x): return f'<span class="bl"><span class="st">{J(x)}</span></span>'
def gq(b, no, i):
    q = GP[b][no]['quiz'][i]
    quiz(RB(q['q']).replace('（　）', '<u>（　　）</u>'), [RB(o) for o in q['o']], q['a'], RB(q.get('ex_vi', '')), f'文法ノート いろどり 初級1 第{b}課')
def sec(n, t, j, d, m):
    sl('', f'<div class="sec"><div class="n">{n}</div><div class="t">{t}</div><div class="j">{j}</div><div class="d">{d}</div><div class="tm">{m} phút</div></div>')
KW = ['季節', '天気', '雨', '雪']

# ===== 0. Bìa + kế hoạch
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">LỚP CƠ BẢN · BUỔI 8 · いろどり 初級1 · 第3課・第4課</div>
<h1>冬はとても<span>寒くなります</span><br><span>昨日はすごい雨でしたね</span></h1><p>Mùa đông trở nên rất lạnh · Hôm qua mưa to quá nhỉ · Chủ đề: 季節と天気</p></div>{CR}</section>''')
plan = [(12, 'Từ vựng', '12 từ mùa · 6 từ thời tiết'), (16, 'Chữ Hán', '季節・春・夏・秋・冬・天気・雨・雪 …'), (30, 'Ngữ pháp', 'Bài 3: ❶〜❼ · Bài 4: ❶〜❹'),
        (20, 'Nghe hiểu', 'Bài 3: 03-03 → 03-13 · Bài 4: 04-03 → 04-11'), (12, 'Đọc · Nói', 'Bài 4: bài đăng SNS · tự chào hỏi về thời tiết'), (10, 'Đề JFT', 'Câu đề dùng đúng chủ đề mùa và thời tiết')]
sl('Nội dung buổi 8 <small>120–150 phút · 2 bài: いろどり 初級1 第3課 + 第4課</small>',
   '<div class="plan" style="grid-template-columns:repeat(3,1fr)">' + ''.join(f'<div><b>{m}′</b><h3>{h}</h3><p>{p}</p></div>' for m, h, p in plan) + '</div>')

# =================== BÀI 3 ===================
sl('Bài 3 · 冬はとても寒くなります <small>Mùa đông trở nên rất lạnh · 季節の話</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Có thể</h3><ul class="ck"><li>Nói về đặc điểm các mùa và thời tiết ở nước mình</li><li>Nói mùa mình thích và lý do</li></ul></div>'
   '<div class="kcd kp"><h3>Mẫu ngữ pháp</h3><ul class="ck"><li><span class="jp">〜になります／〜くなります</span></li><li><span class="jp">いちばん</span> · <span class="jp">〜のが好きです／苦手です</span></li><li><span class="jp">〜から · 〜や〜 · 〜とか</span></li></ul></div></div>')
sec('Bài 3', 'Từ vựng 季節', '季節のことば', 'Nghe · chép · đọc theo · bấm ô để hiện đáp án', 12)
dcards3 = ''.join(
    f'<div><img src="{DOCIMG(w)}"><span class="dl">{LET[i]}</span>'
    f'<div class="wl" onclick="this.firstChild.style.visibility=&quot;visible&quot;"><div class="st" style="visibility:hidden"><div class="w">{w["wr"]}</div><div class="m">{html.escape(w["vi"])}</div></div></div></div>'
    for i, w in enumerate(V[3]))
sl('Nghe và chép <small>【季節のことば】 · nghe 03-01 (vừa nhìn tranh vừa nghe) · bấm ô để hiện đáp án</small>',
   DICSS + AU(3, '03-01', 'vừa nhìn vừa nghe') + f'<div class="dic" style="grid-template-columns:repeat(5,1fr)">{dcards3}</div>')
sl('Nghe chọn từ <small>03-02 · nghe và chọn từ a–j (tranh đã hiện ở slide trước)</small>',
   AU(3, '03-02', 'chọn từ a–j') + '<div class="exp st">Sách không in script 03-02: nghe cùng lớp rồi chữa.</div>')
KANJI3 = ['季節', '春', '夏', '秋', '冬', '花', '同じ', '暑い', '寒い']
sl('Chữ Hán · Bài 3 <small>漢字 · đọc · Hán Việt · nghĩa</small>',
   '<table class="tb2 ktb2"><tr><th>Chữ</th><th>Cách đọc</th><th>Hán Việt</th><th>Nghĩa</th></tr>' + ''.join(
       f'<tr><td class="jp" style="font-size:52px">{w}</td><td>{html.escape(K1[w]["r"])}</td><td>{html.escape(K1[w]["hv"])}</td><td>{html.escape(K1[w]["vi"])}</td></tr>' for w in KANJI3) + '</table>')
for n, w in enumerate(['季節', '夏', '寒い']):
    k = K1[w]; o, a = shuf(k['r'], k['rd'], n + 1)
    quiz('Chữ Hán này đọc thế nào?', o, a, f'{w} đọc là <b>{k["r"]}</b> ({k["hv"]}) – {k["vi"]}', 'Chữ Hán いろどり 初級1 第3課', big=w)

# ngữ pháp Bài 3 — mỗi mẫu: 1 slide mẫu + ví dụ, 1 slide lưu ý, 2 câu luyện
def gslides(b, no):
    p = GR[b]['points'][[x['no'] for x in GR[b]['points']].index(no)]
    exs = [p['examples'][0]] + p.get('more_examples', [])[:2]
    cards = ''.join(f'<figure class="pic"><div class="jpt">{RB(e["jp"])}</div><div class="vi st">{html.escape(e["vi"])}</div></figure>' for e in exs)
    sl(f'Ngữ pháp {no} <small>{html.escape(p["meaning_vi"])} · 文法ノート 初級1 第{b}課</small>',
       f'<div class="pat">{RB(p["pattern"])}</div><div class="pmean">{html.escape(p["meaning_vi"])}</div><div class="g3">{cards}</div>')
    sl(f'Ngữ pháp {no} <small>Cách dùng</small>',
       '<div class="exp st">' + '<br>'.join(html.escape(x) for x in p.get('explain_vi', [])[:3]) + '</div>')
    if len(GP[b].get(no, {}).get('quiz', [])) >= 2:
        gq(b, no, 0); gq(b, no, 1)
for no in ['❶', '❷', '❸', '❹', '❺', '❻', '❼']:
    gslides(3, no)

sec('Bài 3', 'Nghe hiểu', 'ちょうかい', 'Đặc điểm từng mùa · mùa ở nước 4 người · điền từ', 15)
sl('Đặc điểm các mùa <small>03-03 · nghe, chọn đặc điểm a–j của từng mùa (mỗi mùa 2 đáp án)</small>',
   AU(3, '03-03', 'đặc điểm 4 mùa') +
   '<table class="tb2 ktb2" style="margin-top:12px"><tr><th>Mùa</th><th>Đáp án</th></tr>'
   '<tr><td class="jp">春</td><td>h・d</td></tr><tr><td class="jp">梅雨</td><td>f・e</td></tr><tr><td class="jp">夏</td><td>a・j</td></tr><tr><td class="jp">秋</td><td>b・i</td></tr><tr><td class="jp">冬</td><td>c・g</td></tr></table>')
sl('Điền từ <small>形に注目 · nghe 03-04 rồi điền vào chỗ trống</small>', AU(3, '03-04', 'điền từ') +
   '<div class="fill" style="font-size:31px;line-height:1.95">' + '<br>'.join([
       J('春は桜の花が咲きます。暖かく') + BL('なります'), J('夏は暑いです。学校が休みに') + BL('なります'), J('秋はすずしく') + BL('なります') + J('。')]) + '</div>'
   '<div class="exp st" style="margin-top:14px">Khi nói về sự thay đổi, dùng 「〜になります／〜くなります」 (文法ノート ❶).</div>')
ANS3 = [('03-05', 'c', 'Hè quanh năm, bãi biển'), ('03-06', 'd', 'Mùa mưa và mùa khô'), ('03-07', 'b', 'Hè 40 độ, đông −40 độ'), ('03-08', 'a', 'Mùa đông dài, tuyết nhiều')]
rowsN = ''.join(f'<figure class="pic" style="padding:8px 12px"><figcaption>Người {"①②③④"[i]}</figcaption>{LS(3, t)}'
                f'<details style="font-size:24px;margin-top:6px"><summary style="cursor:pointer;color:#c42f66;font-weight:800">Đáp án</summary><div class="jp" style="font-size:34px;color:#0d5a8c;margin-top:4px">{a}</div><div class="st" style="font-size:20px">{v}</div></details></figure>'
                for i, (t, a, v) in enumerate(ANS3))
sl('Mùa ở nước 4 người <small>03-05 → 03-08 · chọn tranh a–d · đáp án bấm xem</small>', '<div class="g4" style="grid-template-columns:repeat(4,1fr)">' + rowsN + '</div>')
sl('Đặc điểm mùa ở nước 4 người <small>ア–キ · nghe lại 03-05 → 03-08</small>',
   '<table class="tb2 ktb2"><tr><th>ア</th><th>イ</th><th>ウ</th><th>エ</th><th>オ</th><th>カ</th><th>キ</th></tr><tr>'
   '<td>夏はとても暑い・冬はとても寒い</td><td>一年中夏</td><td>冬が長い</td><td>ずっと暑い</td><td>雨季と乾季がある</td><td>四季がある</td><td>雪がたくさん降る</td></tr></table>'
   '<div class="exp st" style="margin-top:14px">Đáp án: ① イ・エ　② オ　③ カ・ア　④ カ・ウ・キ</div>')
sl('Mùa thích của 3 người <small>03-12 · nghe không nhìn script · chọn mùa thích a–d</small>', AU(3, '03-12', 'mùa thích') +
   '<div class="exp st">Đáp án: アラムさん <b>c（秋）</b> · メリさん <b>b（夏）</b> · 川野さん <b>c（秋）</b></div>'
   '<div class="exp st" style="margin-top:12px">Lý do: アラム カ（暑いのが苦手）・ア（すずしい）／ メリ オ（暑いのが好き）・エ（海や山で遊ぶのが好き）／ 川野 ウ（もみじの景色がきれい）・イ（果物がおいしい）</div>')
sl('Điền từ · hội thoại 03-13 <small>いちばん · の · から · や · とか</small>', AU(3, '03-13', 'điền từ') +
   '<div class="fill" style="font-size:30px;line-height:1.9">' + '<br>'.join([
       J('好きな季節はいつですか？ — 秋が') + BL('いちばん') + J('好きです。'),
       J('暑い') + BL('の') + J('が苦手です') + BL('から') + J('、秋は涼しいです') + BL('から') + J('好きです。'),
       J('海') + BL('や') + J('山で遊ぶのも楽しいです。果物もおいしいですよね。ぶどう') + BL('とか') + J('梨') + BL('とか') + J('。')]) + '</div>'
   '<div class="exp st" style="margin-top:12px">Đáp án: いちばん ／ の ／ から ／ から ／ や ／ とか ／ とか</div>')

sec('Bài 3', 'Nói', 'はなす', 'Mùa mình thích và lý do · shadowing 03-09 → 03-11, 03-14', 12)
sl('Hỏi – đáp về mùa <small>Hội thoại · 03-14 · shadowing</small>', AU(3, '03-14', 'shadowing') +
   '<div class="dlg" style="margin-top:12px">' + ''.join(f'<div><b>{x}</b>{J(t)}<small>{v}</small></div>' for x, t, v in [
       ('A', '好きな季節は、いつですか？', 'Bạn thích mùa nào?'), ('B', '秋がいちばん好きです。', 'Tôi thích mùa thu nhất.'),
       ('A', 'どうしてですか？', 'Tại sao vậy?'), ('B', '暑いのが苦手ですから。それに、果物がおいしいですから。', 'Vì tôi không chịu được nóng. Thêm nữa trái cây ngon.'),
       ('A', 'そうですか。', 'Vậy à.')]) + '</div>')
sl('Nói về mùa ở nước bạn <small>Mẫu 1: giống Nhật Bản (bốn mùa) · Mẫu 2: mùa mưa và mùa khô</small>',
   '<div class="big2"><div class="dlg">' + ''.join(f'<div><b>{x}</b>{J(t)}<small>{v}</small></div>' for x, t, v in [
       ('A', '〜の国には、どんな季節がありますか？', 'Nước anh có những mùa nào?'), ('B', '日本と同じです。四季があります。', 'Giống Nhật Bản. Có bốn mùa.'),
       ('B', '雨季と乾季があります。乾季はとても暑いです。', 'Có mùa mưa và mùa khô. Mùa khô rất nóng.')]) + '</div>'
   '<div class="exp st">Gợi ý cho học viên Việt Nam: miền Bắc có bốn mùa, miền Nam có mùa mưa và mùa khô.</div></div>')
# =================== BÀI 4 ===================
sl('Bài 4 · 昨日はすごい雨でしたね <small>Hôm qua mưa to quá nhỉ · 天気の話</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Có thể</h3><ul class="ck"><li>Chào hỏi kèm câu nói về thời tiết</li><li>Hiểu dự báo thời tiết đơn giản</li><li>Đọc bài đăng SNS về thời tiết</li></ul></div>'
   '<div class="kcd kp"><h3>Mẫu ngữ pháp</h3><ul class="ck"><li><span class="jp">〜ね（đồng cảm）</span></li><li><span class="jp">quá khứ: 〜でした／〜かったです</span></li><li><span class="jp">〜ています（thời tiết hiện tại）</span></li><li><span class="jp">〜でしょう（dự báo）</span></li></ul></div></div>')
sec('Bài 4', 'Từ vựng 天気', '天気のことば', 'Nghe · chép · đọc theo · bấm ô để hiện đáp án', 8)
dcards4 = ''.join(
    f'<div><img src="{DOCIMG(w)}"><span class="dl">{LET[i]}</span>'
    f'<div class="wl" onclick="this.firstChild.style.visibility=&quot;visible&quot;"><div class="st" style="visibility:hidden"><div class="w">{w["wr"]}</div><div class="m">{html.escape(w["vi"])}</div></div></div></div>'
    for i, w in enumerate(V[4]))
sl('Nghe và chép <small>【天気】 · nghe 04-01 (vừa nhìn tranh vừa nghe) · bấm ô để hiện đáp án</small>',
   DICSS + AU(4, '04-01', 'vừa nhìn vừa nghe') + f'<div class="dic" style="grid-template-columns:repeat(6,1fr)">{dcards4}</div>')
sl('Nghe chọn từ <small>04-02 · nghe và chọn từ a–f</small>', AU(4, '04-02', 'chọn từ a–f') + '<div class="exp st">Sách không in script 04-02: nghe cùng lớp rồi chữa.</div>')
KANJI4 = ['天気', '晴れ', '雨', '雪', '風', '今', '昨日', '明日', '毎日', '強い']
sl('Chữ Hán · Bài 4 <small>漢字 · đọc · Hán Việt · nghĩa</small>',
   '<table class="tb2 ktb2"><tr><th>Chữ</th><th>Cách đọc</th><th>Hán Việt</th><th>Nghĩa</th></tr>' + ''.join(
       f'<tr><td class="jp" style="font-size:44px">{w}</td><td>{html.escape(K1[w]["r"])}</td><td>{html.escape(K1[w]["hv"])}</td><td>{html.escape(K1[w]["vi"])}</td></tr>' for w in KANJI4) + '</table>')
for n, w in enumerate(['昨日', '明日', '強い']):
    k = K1[w]; o, a = shuf(k['r'], k['rd'], n + 2)
    quiz('Chữ Hán này đọc thế nào?', o, a, f'{w} đọc là <b>{k["r"]}</b> ({k["hv"]}) – {k["vi"]}', 'Chữ Hán いろどり 初級1 第4課', big=w)

for no in ['❶', '❷', '❸', '❹']:
    gslides(4, no)

sec('Bài 4', 'Chào hỏi kèm thời tiết', 'あいさつ', 'Hội thoại 04-03 → 04-06 · đoán thời tiết và thời gian', 10)
sl('Thời tiết lúc nào? <small>04-03 → 04-06 · chọn tranh a–d · đáp án bấm xem</small>',
   '<div class="g4" style="grid-template-columns:repeat(4,1fr)">' + ''.join(
       f'<figure class="pic" style="padding:8px 12px"><figcaption>Hội thoại {"①②③④"[i]}</figcaption>{LS(4, t)}'
       f'<details style="font-size:24px;margin-top:6px"><summary style="cursor:pointer;color:#c42f66;font-weight:800">Đáp án</summary><div class="jp" style="font-size:34px;color:#0d5a8c;margin-top:4px">{a}</div><div class="st" style="font-size:20px">{v}</div></details></figure>'
       for i, (t, a, v) in enumerate([('04-03', 'b', 'Trời đẹp, ấm lên'), ('04-04', 'a', 'Ngày nào cũng mưa'), ('04-05', 'd', 'Từ sáng đã nóng'), ('04-06', 'c', 'Hôm qua mưa to, gió mạnh')])) + '</div>')
sl('Thời gian của thời tiết <small>ア 今 · イ 昨日 · ウ 毎日 · nghe lại 04-03 → 04-06</small>',
   '<table class="tb2 ktb2"><tr><th>①</th><th>②</th><th>③</th><th>④</th></tr><tr><td>ア</td><td>ウ</td><td>ア・イ</td><td>イ</td></tr></table>'
   '<div class="exp st" style="margin-top:14px">③ có 2 đáp án: 「朝から暑いですね」 (bây giờ) và 「ゆうべも暑かったですね」 (tối qua).</div>')
sl('Điền từ · hội thoại 04-07 <small>文末の「ね」· 今と過去の形</small>', AU(4, '04-07', 'điền từ') +
   '<div class="fill" style="font-size:31px;line-height:2">' + '<br>'.join([
       J('今日はいい天気です') + BL('ね') + J('。毎日、よく降ります') + BL('ね') + J('。'),
       J('昨日はすごい雨') + BL('でした') + J('ね。風も') + BL('すごかったです') + J('ね。大変ね。')]) + '</div>'
   '<div class="exp st" style="margin-top:14px">Đáp án: ね ／ ね ／ でした ／ すごかったです ／ でした · 「ね」 = đồng cảm với người nghe.</div>')
sl('Chào hỏi về thời tiết <small>Mẫu 1 · Mẫu 2 · Mẫu 3 · shadowing 04-08 → 04-10</small>', AU(4, '04-08', 'shadowing') + AU(4, '04-09', 'shadowing') + AU(4, '04-10', 'shadowing') +
   '<div class="dlg" style="margin-top:12px">' + ''.join(f'<div><b>{x}</b>{J(t)}<small>{v}</small></div>' for x, t, v in [
       ('A', '今日はいい天気ですね。', 'Hôm nay trời đẹp nhỉ.'), ('B', 'そうですね。いい天気ですね。', 'Đúng vậy. Trời đẹp nhỉ.'),
       ('A', 'だいぶ暖かくなりましたね。', 'Trời ấm lên nhiều rồi nhỉ.'), ('B', '毎日、よく降りますね。嫌になりますね。', 'Ngày nào cũng mưa nhiều nhỉ. Phát chán nhỉ.'),
       ('A', '昨日はすごい雨でしたね。', 'Hôm qua mưa to quá nhỉ.'), ('B', '風もすごかったですね。', 'Gió cũng mạnh ghê nhỉ.')]) + '</div>')

sec('Bài 4', 'Nghe dự báo thời tiết', 'てんきよほう', 'Thời tiết thay đổi thế nào · ngày mai · 04-11', 10)
sl('Dự báo thời tiết <small>04-11 · Bây giờ · Nửa đêm · Ngày mai · chọn a–i</small>', AU(4, '04-11', 'dự báo') +
   '<table class="tb2 ktb2" style="margin-top:12px"><tr><th>Thời điểm</th><th>Đáp án</th><th>Ghi chú</th></tr>'
   '<tr><td class="jp">今</td><td>c</td><td>Vẫn mưa</td></tr><tr><td class="jp">夜中</td><td>d</td><td>Mưa tạnh</td></tr><tr><td class="jp">明日</td><td>a・e・i</td><td>Nắng, gió mạnh, lạnh</td></tr></table>')
sl('Điền từ · dự báo <small>形に注目 · nghe lại 04-12</small>', AU(4, '04-12', 'điền từ') +
   '<div class="fill" style="font-size:30px;line-height:1.9">' + '<br>'.join([
       J('今も少し') + BL('降って') + J('います。明日は晴れ') + BL('るでしょう') + J('。'),
       J('明日は1日、風が強') + BL('くなります') + J('。寒い1日') + BL('になります') + J('。')]) + '</div>'
   '<div class="exp st" style="margin-top:12px">Đáp án: います ／ でしょう · 「でしょう」 = có lẽ (dự báo, đoán).</div>')

sec('Bài 4', 'Đọc · SNS', 'よむ', 'Bài đăng về thời tiết · đọc, chọn tranh, đúng / sai', 12)
SNS = [('山田拓也', '台風が来てます。今日は学校が休みになりました。今、外はすごい雨がふっています。風もつよいです。夜はうちでコロッケを食べます。', 'Bão đang đến. Hôm nay trường nghỉ. Bây giờ ngoài trời mưa rất to. Gió cũng mạnh. Tối nay ăn croquette ở nhà.'),
       ('海いちご', '今の気温、37度。あっっっっつーー！死ぬー！アイス食べたい！', 'Nhiệt độ bây giờ 37 độ. Nóng quá! Chết mất! Muốn ăn kem quá!'),
       ('ナディア・アマンダ', '雪がふりました。はじめて雪を見ました。まちがまっしろになりました。とってもきれい！', 'Tuyết rơi rồi. Lần đầu tiên tôi thấy tuyết. Cả phố trắng xóa. Đẹp lắm!')]
sl('Bài đăng SNS <small>読む · đọc trước, đoán nghĩa, rồi xem dịch</small>',
   '<div class="big2" style="grid-template-columns:repeat(3,1fr)">' + ''.join(
       f'<div class="exl" style="margin-top:0"><b class="lbl">{n}</b><div class="jpt" style="margin-top:10px">{J(j)}</div><details style="margin-top:8px"><summary style="cursor:pointer;color:#c42f66;font-weight:800">Dịch</summary><div class="vi st" style="font-size:23px;color:#47647a">{v}</div></details></div>' for n, j, v in SNS) + '</div>')
sl('Đúng hay sai? <small>内容と合っているものには〇、違っているものには× · đáp án bấm xem</small>',
   '<table class="tb2 ktb2"><tr><th>Câu</th><th>Đáp án</th></tr>'
   '<tr><td>①-1 今日は学校に行きました。</td><td>×</td></tr><tr><td>①-2 レストランでコロッケを食べます。</td><td>×</td></tr>'
   '<tr><td>②-1 今の気温は37度です。</td><td>〇</td></tr><tr><td>②-2 アイスを食べました。</td><td>×</td></tr>'
   '<tr><td>③-1 雪をはじめて見ました。</td><td>〇</td></tr><tr><td>③-2 雪はすぐにやみました。</td><td>×</td></tr></table>')
sl('Viết bài đăng <small>SNSに天気の話題を書き込みましょう · Can-do 13</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Bước 1 · Hôm nay thế nào?</h3><ul class="ck"><li><span class="jp">今日は〜です。</span></li><li><span class="jp">今、外は〜ています。</span></li></ul></div>'
   '<div class="kcd kp"><h3>Bước 2 · Cảm nghĩ</h3><ul class="ck"><li><span class="jp">〜ですね。</span></li><li><span class="jp">〜になりますね。</span></li><li><span class="jp">それに、〜もおいしいです。</span></li></ul></div></div>')

sec('Bài 4', 'Kết nối đề JFT', 'しけんにでる', 'Chủ đề mùa và thời tiết trong đề thi thật', 10)
for i, (eid, qi) in enumerate([('jft-f6', 24), ('jft-f6', 30), ('jft-f6', 35), ('jft-y1', 25), ('jft-f1', 25), ('jft-ln1', 8)]):
    q = EXAMS[eid]['qs'][qi]
    exq(S, CR, eid, qi, f'Đề JFT {i + 1}', 'Nghe · đọc trong đề', bool(q.get('au')))

# ===== Tổng kết
sl('Tổng kết buổi 8', '<div class="kgr g2"><div class="kcd kb"><h3>Bài 3</h3><ul class="ck"><li>〜になります／〜くなります · いちばん</li><li>〜のが好きです／苦手です</li><li>〜から · 〜や〜 · 〜とか</li><li>12 từ mùa · 9 chữ Hán</li></ul></div>'
   '<div class="kcd kp"><h3>Bài 4</h3><ul class="ck"><li>〜ね（đồng cảm）· quá khứ</li><li>〜ています（thời tiết hiện tại）</li><li>〜でしょう（dự báo）</li><li>6 từ thời tiết · bài đăng SNS</li></ul></div></div>')
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">おつかれさまでした！</div><h1>Hết buổi 8<br><span>Buổi sau: 初級1 第5課</span></h1><p>冬はとても寒くなります · 昨日はすごい雨でしたね</p></div>{CR}</section>''')

used = set(''.join(KW))
out = (HEAD2.replace('<title>Kính ngữ trong JFT-Basic</title>', '<title>Lớp cơ bản · Buổi 8 · いろどり 初級1 第3課・第4課</title>') + ''.join(S)
       + '<script>window.KVG=' + json.dumps({c: KVG[c] for c in used if c in KVG}, ensure_ascii=False, separators=(',', ':')) + '</script>' + KVGJS + TAIL + VSTEP + '''<script>window.cloudMix=s=>{const w=s.querySelector('.clw');const a=[...w.children];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}a.forEach(x=>{x.classList.remove('on','sh');w.appendChild(x)});
const n=a.map((_,i)=>i+1);for(let i=n.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[n[i],n[j]]=[n[j],n[i]]}a.forEach((x,i)=>x.querySelector('i').textContent=n[i])};
(()=>{const _st=step;step=function(){const s=S[cur];const w=s&&s.querySelector('.clw.ckv');if(w){const h=w.querySelector('.cld:not(.sh)');if(h){h.classList.add('sh');return}}_st()}})();
(()=>{const _st2=step;step=function(){const s=S[cur];const w=s&&s.querySelector('.rvw');if(w){const h=w.querySelector('.rv:not(.sh)');if(h){h.classList.add('sh');return}}_st2()}})();
document.querySelectorAll('.clw').forEach(w=>{cloudMix(w.closest('.slide'));w.querySelectorAll('.cld').forEach(c=>c.onclick=e=>{e.stopPropagation();c.classList.toggle('on')})});</script>''')
open(R + 'public/tailieu/Buoi08_Shokyu1_Bai03_04.html', 'w').write(out)
print(len(S), 'slides', len(out) // 1024, 'KB')

