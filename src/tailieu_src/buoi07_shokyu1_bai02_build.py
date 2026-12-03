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

# ===== DỮ LIỆU BÀI 2 (いろどり 初級1 第2課)
D2 = A  # thư mục ảnh + audio của bài 2 (s1b02): l00–l11 = 12 tranh sở thích a–l, 02-01…02-17.mp3
def au2(t):
    return 'data:audio/mpeg;base64,' + base64.b64encode(open(D2 + t + '.mp3', 'rb').read()).decode()
AUD2 = lambda t, lab='': f'<div class="aud"><span>🔊 {t}{(" · " + lab) if lab else ""}</span><audio controls preload="none" src="{au2(t)}"></audio></div>'
LSN2 = lambda t: f'<div class="lsn"><audio controls preload="none" src="{au2(t)}"></audio></div>'
GB2 = next(g for g in GRAM if g['lv'] == '初級1' and g['bai'] == 2)
P2 = {p['no']: p for p in GB2['points']}
V2 = [w for w in DOCS['vocab']['初級1'] if w['b'] == 2]          # 12 từ 【趣味】, theo thứ tự a–l
K1 = {k['w']: k for k in DOCS['kanji']['初級1']}
LET = 'abcdefghijkl'
BL = lambda x: f'<span class="bl"><span class="st">{J(x)}</span></span>'
def gq2(no, i, src='文法ノート いろどり 初級1 第2課'):
    q = P2[no]['quiz'][i]
    quiz(RB(q['q']).replace('（　）', '<u>（　　）</u>'), [RB(o) for o in q['o']], q['a'], RB(q.get('ex_vi', '')), src)
def sec(n, t, j, d, m):
    sl('', f'<div class="sec"><div class="n">{n}</div><div class="t">{t}</div><div class="j">{j}</div><div class="d">{d}</div><div class="tm">{m} phút</div></div>')
KW = ['料理', '音楽', '家族', '犬', '夕方', '英語', '習う', '出かける']
NQ = [0]

# ===== 0. Bìa + nội dung buổi
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">LỚP CƠ BẢN · BUỔI 7 · いろどり 初級1 · 第2課</div>
<h1>趣味は<br><span>料理をすることです</span></h1><p>Sở thích của tôi là nấu ăn · Chủ đề: 今の私（2）</p></div>{CR}</section>''')
# ===== Ôn lại buổi trước (Buổi 6): bảng, hiện từng dòng
V6 = [w for w in DOCS['vocab']['初級1'] if w['b'] == 1]
KW6 = ['学生', '仕事', '学校', '元気', '生活', '忙しい', '去年', '働く', '先週', '作る']
def _kr(w): return f'{html.escape(w)}<small>{html.escape(K1[w]["r"])} · {html.escape(K1[w]["hv"])}</small>' if w in K1 else html.escape(w)
RECAP_ROWS = [
 ('Từ vựng 【仕事】', '<div style="font-size:21px;line-height:1.7">' + ' · '.join(f'{w["wr"]} <small>{html.escape(w["vi"])}</small>' for w in V6) + '</div>'),
 ('Từ vựng 【感想】', '忙しい bận · 大変 vất vả · 疲れる mệt · まあまあ tàm tạm · 楽しい vui · おもしろい thú vị · みんな親切 mọi người tốt bụng · 勉強になる học hỏi được nhiều · 生活 cuộc sống · 慣れる quen'),
 ('Từ vựng 【期間】', '1か月 · 2か月 … 10か月 · 1年 · 4年（よねん） · 7年（ななねん／しちねん） · 9年（きゅうねん） · 半年 · 先月 · 去年'),
 ('Chữ Hán', ' · '.join(_kr(w) for w in KW6)),
 ('❶ 丁寧体・普通体', 'です・ます (lịch sự) ↔ だ・る (thông thường): chọn theo người nghe'),
 ('❷ 【期間】になります', 'Khoảng thời gian + になります = đã được bao lâu: 1年になります'),
 ('❸ 【時点】（に）来ました', 'Mốc thời gian + （に）来ました = đã đến vào lúc…: 去年（に）来ました'),
 ('❹ V-ています', 'Đang làm việc hiện tại: 働いています'),
 ('Thể テ', 'い・ち・り→って · み・び・に→んで · き→いて · ぎ→いで · し→して'),
]
RECAP_CSS = ('<style>.rvw{margin-top:6px}.rtb{width:100%;border-collapse:collapse;font-family:"Klee One",serif;font-size:25px;color:#0d2b40}'
             '.rtb th{width:27%;background:#0d5a8c;color:#fff;font:700 22px Quicksand,"Klee One",sans-serif;padding:9px 14px;text-align:left;border-radius:10px;vertical-align:top}'
             '.rtb td{padding:9px 16px;border-bottom:2px dashed #c3d3e0;line-height:1.5;vertical-align:middle}.rtb td small{font-size:17px;color:#6b8296;font-family:Quicksand,sans-serif}'
             '.rtb .rv{visibility:hidden;opacity:0;transition:opacity .45s}.rtb .rv.sh{visibility:visible;opacity:1}</style>')
recap_tb = '<div class="rvw"><table class="rtb">' + ''.join(f'<tr class="rv"><th>{html.escape(a)}</th><td>{b}</td></tr>' for a, b in RECAP_ROWS) + '</table></div>'
sl('Ôn lại buổi trước · Buổi 6 <small>Từ vựng · Chữ Hán · Ngữ pháp · bấm → để hiện từng dòng</small>', RECAP_CSS + recap_tb)
plan = [(12, 'Từ vựng', '12 từ 【趣味】 · ことば'), (38, 'Ngữ pháp', '❶〜❻: ことです · のが好き · と・で · て、 · ています · ができます'),
        (13, 'Nghe hiểu', '7 người nói về sở thích · hội thoại 3 người · điền từ'), (10, 'Chữ Hán', '8 chữ Hán trong bài + nét viết'), (7, 'Đọc · Nói', 'Giới thiệu nhân viên · nói về sở thích'), (10, 'Đề JFT', '10 câu trong đề dùng đúng bài này')]
sl('Nội dung buổi 7 <small>90 phút · いろどり 初級1 第2課 · 4 hoạt động (話す ×2 · 読む · 書く)</small>',
   '<div class="plan" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div><b>{m}′</b><h3>{h}</h3><p>{p}</p></div>' for m, h, p in plan) + '</div>')

# ===== 2. Từ vựng
sec('01', 'Từ vựng', 'ことば', 'Nghe · chép · đọc theo · nhìn tranh chọn cách đọc', 12)
dcards = ''.join(
    f'<div><img src="{L(i)}"><span class="dl">{LET[i]}</span>'
    f'<div class="wl" onclick="this.firstChild.style.visibility=&quot;visible&quot;"><div class="st" style="visibility:hidden"><div class="w">{w["wr"]}</div><div class="m">{html.escape(w["vi"])}</div></div></div></div>'
    for i, w in enumerate(V2))
sl('Nghe và chép <small>【趣味】Sở thích · nghe cả bài (02-01), viết ra giấy · bấm ô để hiện đáp án</small>',
   DICSS + AUD2('02-01', 'cả bài') + f'<div class="dic" style="grid-template-columns:repeat(6,1fr)">{dcards}</div>')
sl('Từ vựng <small>Đọc lại theo nhịp · nghe 02-02 rồi đọc theo</small>', AUD2('02-02', 'đọc theo') +
   '<div class="vg">' + ''.join(f'<div class="kc kv noimg"><div class="nw"><div class="w">{w["wr"]}</div></div><div class="st g2"><div class="m">{html.escape(w["vi"])}</div></div></div>' for w in V2) + '</div>')
sl('Từ vựng <small>Ghi nhớ cách dùng · 〜をする và 〜を＋động từ</small>',
   '<div class="big2"><div class="exp st"><b>〜をする</b> — làm (việc gì)<br>'
   f'<span class="jpt">{J("料理をする")}</span> · <span class="jpt">{J("旅行をする")}</span> · <span class="jpt">{J("テニスをする")}</span> · <span class="jpt">{J("ゲームをする")}</span><br>'
   f'<span class="jpt">{J("おしゃべりをする")}</span> · <span class="jpt">{J("写真を撮る")}</span> (ngoại lệ: không có する)</div>'
   f'<div class="exp st"><b>Tân ngữ đi với を</b><br><span class="jpt">{J("映画を見る")}</span> · <span class="jpt">{J("音楽を聞く")}</span> · <span class="jpt">{J("本を読む")}</span><br>'
   f'<span class="jpt">{J("おいしいものを食べる")}</span> · <span class="jpt">{J("ピアノ／ギターを弾く")}</span><br>'
   '<small>ピアノ・ギター đi với 弾く (chơi đàn), không đi với する.</small></div></div>')
sl('Từ vựng <small>Từ khác trong bài · ことばを確認</small>',
   '<div class="kgr g3">' + ''.join(f'<div class="kcd kb" style="text-align:center"><div class="jp" style="font-size:44px">{J(w)}</div><div class="st" style="font-size:28px;color:#c42f66;font-weight:800">{v}</div></div>' for w, v in
                                   [('いろいろ（な）', 'nhiều, đủ loại'), ('話す', 'nói chuyện'), ('特にない', 'không có gì đặc biệt')]) + '</div>'
   + '<div class="exp st" style="margin-top:18px">Đây là câu trả lời thường gặp khi hỏi 好きなことは？ → <span class="jpt">' + J('特にないですね。') + '</span> (không có gì đặc biệt).</div>')
def shuf(right, wrong, seed):
    opts = [right] + wrong[:3]; k = seed % len(opts); opts = opts[k:] + opts[:k]; return opts, opts.index(right)
RDQ = {2: ('ほん', ['ほね', 'もと', 'ぽん']), 7: ('りょうり', ['りょうい', 'りょり', 'りよおり']), 11: ('ねる', ['ぬる', 'ねむ', 'いる'])}
for n, idx in enumerate([2, 7, 11]):
    w = V2[idx]; right, wrong = RDQ[idx]; o, a = shuf(right, wrong, n + 1)
    quiz('Nhìn tranh, chọn cách đọc đúng.', [html.escape(x) for x in o], a, f'<span class="jp">{w["wr"]}</span> – {html.escape(w["vi"])}', 'Từ vựng いろどり 初級1 第2課', pic=L(idx))

# ===== 3. Ngữ pháp ❶–❻
GP = [
    ('❶', 'V-ることです', 'Sở thích là (làm) V', [(0, '映画を見ることです。', 'Sở thích của tôi là xem phim.'), (2, '本を読むことです。', 'Là đọc sách.'), (7, '料理をすることです。', 'Là nấu ăn.')],
     'Thể từ điển + こと → biến động từ thành danh từ. 「する」 → 「料理をすること」.'),
    ('❷', 'V-るのが好きです', 'Thích (việc) V', [(1, '音楽を聞くのが好きです。', 'Tôi thích nghe nhạc.'), (10, 'ゲームをするのが好きです。', 'Tôi thích chơi game.'), (3, 'おいしいものを食べるのが好きです。', 'Tôi thích ăn đồ ngon.')],
     'Thể từ điển + の + が好きです. Ở đây の thay cho こと, dùng khi nói việc mình thích.'),
    ('❸', '【人】と【場所】でV-ます', 'Làm V cùng 【người】 ở 【nơi】', [(9, '友だちと体育館でテニスをします。', 'Tôi chơi tennis với bạn ở nhà thi đấu.'), (7, '家族と家で料理をします。', 'Tôi nấu ăn ở nhà với gia đình.'), (6, '友だちとカフェでおしゃべりをします。', 'Tôi nói chuyện ở quán cà phê với bạn.')],
     'と = cùng với ai · で = làm ở đâu. Thứ tự: người → nơi → việc.'),
    ('❹', 'V1-て、V2', 'Làm V1, rồi (sau đó) làm V2', [(7, '料理をして、食べます。', 'Nấu ăn, rồi ăn.'), (0, '映画を見て、ご飯を食べます。', 'Xem phim, rồi ăn cơm.'), (1, '音楽を聞いて、寝ます。', 'Nghe nhạc, rồi đi ngủ.')],
     'Động từ 1 chuyển về thể て, nối với động từ 2 theo thứ tự thời gian.'),
    ('❺', 'V-ています②', 'Việc làm thường xuyên, lặp lại (thói quen)', [(9, '毎週、テニスをしています。', 'Hằng tuần tôi chơi tennis.'), (10, '毎晩、ゲームをしています。', 'Tối nào tôi cũng chơi game.'), (2, '休みの日は、本を読んでいます。', 'Ngày nghỉ tôi hay đọc sách.')],
     'Khác với ❹ ở 初級1 Bài 1 (đang làm ngay lúc nói): ở đây là thói quen, việc hay làm.'),
    ('❻', 'Nができます', 'Có thể / biết (làm) N', [(None, '日本語ができます。', 'Tôi nói được tiếng Nhật.'), (None, '英語ができます。', 'Tôi nói được tiếng Anh.'), (None, 'ピアノができます。', 'Tôi chơi được piano.')],
     'Dùng khi nói năng lực về một ngôn ngữ hoặc kỹ năng: 「～ができます」.'),
]
for no, pat, mean, exs, note in GP:
    p = P2[no]
    items = ''.join(f'<figure class="pic">' + (f'<img src="{L(i)}">' if i is not None else '') + f'<div class="jpt">{RB(jp_)}</div><div class="vi st">{html.escape(vi_)}</div></figure>' for i, jp_, vi_ in exs)
    sl(f'Ngữ pháp {no} <small>{html.escape(mean)} · いろどり 初級1 第2課</small>',
       f'<div class="pat">{html.escape(pat).replace("V", "V<em>").replace("N", "N</em>") if False else html.escape(pat)}</div><div class="pmean">{html.escape(p["meaning_vi"])}</div>'
       f'<div class="g3">{items}</div>')
    ex2 = ''.join(f'<div class="exl">{RB(e["jp"])}<small>{html.escape(e["vi"])}</small></div>' for e in p.get('more_examples', [])[:3])
    sl(f'Ngữ pháp {no} <small>Lưu ý · cách dùng</small>', ex2 + f'<div class="exp st">{html.escape(note)}</div>')
    gq2(no, 0)
    gq2(no, 1)

# ===== 4. Nghe hiểu
sec('04', 'Nghe hiểu', 'ちょうかい', 'Nghe 7 người nói về sở thích · hội thoại 3 người · điền từ', 13)
ANS7 = [('02-03', 'a・c', 'Xem phim · nghe nhạc'), ('02-04', 'b・k', 'Nghe nhạc · chơi game'), ('02-05', 'i', 'Du lịch'), ('02-06', 'h・d', 'Nấu ăn · ăn đồ ngon'),
        ('02-07', 'g', 'Tán gẫu'), ('02-08', 'j', 'Chơi tennis'), ('02-09', 'l', 'Ngủ')]
rows7 = ''.join(f'<figure class="pic" style="padding:8px 12px"><figcaption>Người {"①②③④⑤⑥⑦"[i]}</figcaption>{LSN2(t)}'
                f'<details style="font-size:24px;margin-top:6px"><summary style="cursor:pointer;color:#c42f66;font-weight:800">Đáp án</summary><div class="jp" style="font-size:34px;color:#0d5a8c;margin-top:4px">{a}</div><div class="st" style="font-size:20px">{v}</div></details></figure>'
                for i, (t, a, v) in enumerate(ANS7))
sl('Nghe 7 người <small>Nghe 02-03 → 02-09 · chọn tranh a–l (có người chọn 2) · đáp án bấm xem</small>',
   f'<div class="exl" style="margin:0 0 14px;font-size:30px;padding:10px 22px">{J("趣味や好きなことは何ですか。")}<small class="st">Sở thích, việc thích là gì? Chọn từ a–l ở phần 1.</small></div><div class="g4" style="grid-template-columns:repeat(4,1fr)">{rows7}</div>')
for n, (t, right, wr, vi_) in enumerate([('02-05', '旅行', ['映画', '料理', '寝る'], 'đi du lịch'), ('02-09', '寝る', ['テニス', 'ゲーム', '料理'], 'ngủ')]):
    o, a = shuf(right, wr, n + 1)
    quiz(f'Người {"①②"[n]} {J("趣味は何ですか？")} <span class="vi-q">Sở thích của người này là gì?</span>', [J(x) for x in o], a,
         f'{J(right)} – {vi_}', 'いろどり 初級1 第2課 · 聴解', extra=LSN2(t))
sl('Điền từ <small>形に注目 · nghe 02-10 rồi điền vào chỗ trống</small>', AUD2('02-10', 'điền từ') +
   '<div class="fill" style="font-size:31px;line-height:1.95">' + '<br>'.join([
       J('趣味は何ですか？') + '<br>' + J('映画を見る') + BL('こと') + J('です。'),
       J('音楽を聞く') + BL('こと') + J('です。'),
       J('ゲームをする') + BL('の') + J('が好きです。'),
       J('人と話す') + BL('の') + J('が大好きです。')]) + '</div>'
   '<div class="big2" style="margin-top:14px"><div class="exp st">Trước ＿＿ là thể từ điển → <b>こと</b> để biến thành danh từ</div><div class="exp st">Mẫu 「〜のが好きです」 → <b>の</b>（không dùng こと）</div></div>')
sl('Hội thoại 3 người <small>02-13 · Ai làm gì, ở đâu, với ai? Chọn tranh a–c</small>', AUD2('02-13', 'hội thoại 3 người') +
   '<table class="tb2 ktb2" style="margin-top:12px"><tr><th>Người</th><th>何を？</th><th>どこで？</th><th>だれと？</th><th>何が好き？</th></tr>'
   '<tr><td>フオン</td><td>バドミントン</td><td>市の体育館</td><td>友だち</td><td>スポーツ</td></tr>'
   '<tr><td>エコ</td><td>アニメを見る</td><td>うち</td><td>――</td><td>うちでゆっくりすること・ジブリの映画</td></tr>'
   '<tr><td>石川</td><td>キャッチボール</td><td>公園</td><td>子ども</td><td>野球</td></tr></table>'
   '<div class="exp st" style="margin-top:14px">Đáp án tranh: <b>フオン b · エコ c · 石川 a</b>. Muốn xem script: nhìn lại hội thoại trong giáo trình (có furigana).</div>')
sl('Điền từ · hội thoại 02-14 <small>いっしょにする・場所・順番 · điền trợ từ và động từ</small>', AUD2('02-14', 'điền từ') +
   '<div class="fill" style="font-size:31px;line-height:1.95">' + '<br>'.join([
       J('友だち') + BL('と') + J('いっしょにバドミントンをします。'),
       J('市の体育館') + BL('で') + J('します。'),
       J('毎週、夕方までバドミントンを') + BL('して') + J('、そのあと、みんなでご飯を') + BL('食べます') + J('。')]) + '</div>'
   '<div class="big2" style="margin-top:14px"><div class="exp st">Người cùng làm → <b>と</b> · Nơi làm → <b>で</b></div><div class="exp st">Kể việc theo thứ tự → động từ dạng <b>て</b> (V1-て、V2)</div></div>')

# ===== 5. Chữ Hán
sec('02', 'Chữ Hán', 'かんじ', 'Nét viết · Hán Việt · On/Kun · ví dụ', 10)
CH = [(w, c, ci) for w in KW for ci, c in enumerate(K1[w]['chars']) if c.get('k')]
for ii, (w, c, ci) in enumerate(CH):
    k = K1[w]; ch = c['k']; kj = ch if ch in KVG else ''
    ex = k.get('ex') or {}
    sl(f'Chữ Hán <small>漢字のことば · {ii + 1}/{len(CH)}</small>',
       f'<div class="kd"><div class="kdl"><div class="kvi" data-w="{kj}"></div><button class="kvr" onclick="kvPlay(this.parentNode.querySelector(&quot;.kvi&quot;),1)">▶ Viết lại</button><button class="kvr" onclick="kvPlay(this.parentNode.querySelector(&quot;.kvi&quot;),.45)">Chậm</button></div>'
       f'<div class="kdr"><div class="kdh"><span class="kdw">{html.escape(ch)}</span><span class="kdv">{html.escape(c.get("hv") or "")}</span></div>'
       f'<div class="st kdm"><span class="jp">On: {html.escape(c.get("on") or "–")}　Kun: {html.escape(c.get("kun") or "–")}</span></div>'
       f'<div class="st kdm">Nghĩa: {html.escape(c.get("vi") or "")}</div>'
       f'<div class="st kdm">Từ: <span class="jp">{html.escape(w)}</span> ({html.escape(k["r"])}) – {html.escape(k["vi"])}</div>'
       + (f'<div class="kde st"><div class="jp">{ex["jp"]}</div><small>{html.escape(ex.get("vi", ""))}</small></div>' if ex.get('jp') and ch in w else '')
       + '</div></div>')
for n, w in enumerate(['料理', '家族', '夕方']):
    k = K1[w]; o, a = shuf(k['r'], k['rd'], n + 1)
    quiz('Chữ Hán này đọc thế nào?', o, a, f'{w} đọc là <b>{k["r"]}</b> ({k["hv"]}) – {k["vi"]}', 'Chữ Hán いろどり 初級1 第2課', big=w)
for n, w in enumerate(['英語', '音楽', '出かける']):
    k = K1[w]
    if not k.get('wk'): continue
    o, a = shuf(w, k['wk'], n + 2)
    quiz('Chọn chữ Hán đúng.', o, a, f'<b>{w}</b> ({k["hv"]}) – {k["vi"]}', 'Chữ Hán いろどり 初級1 第2課', big=k['r'] if len(k['r']) <= 4 else f'<span style="font-size:60px">{k["r"]}</span>')
def _rd2(w):
    return K1[w]['r'], K1[w]['hv']
clouds = ''.join(f'<button class="cld ck" data-r="{html.escape(_rd2(w)[0])}"><i></i><span class="cw">{html.escape(w)}</span><span class="cr2">{html.escape(_rd2(w)[0])}<small>{html.escape(_rd2(w)[1])}</small></span></button>' for w in KW)
sl('Chữ Hán <small>Chỉ ô nào – đọc ô đó · bấm ô để xem cách đọc</small> <button class="shf" onclick="cloudMix(this.closest(&quot;.slide&quot;))">🔀 Đảo lại</button>', f'<div class="clw ckv">{clouds}</div>')

# ===== 6. Đọc hiểu: giới thiệu nhân viên
sec('03', 'Đọc hiểu', 'よむ', 'Giới thiệu nhân viên · đọc trước, đoán nghĩa, rồi đối chiếu', 7)
CARDS = [('フローリ', 'フィリピン人です。趣味は料理です。いけばなを習っています。', 'Người Philippines. Sở thích là nấu ăn. Đang học cắm hoa.'),
         ('たかし', '趣味はサイクリング、キャンプ、つり。休みの日は、よく海や山に行きます。', 'Sở thích: đạp xe, cắm trại, câu cá. Ngày nghỉ hay đi biển, đi núi.'),
         ('あき', '夫と娘の3人家族です。休みの日は、たいてい犬のジローと公園にいます。', 'Gia đình 3 người: chồng và con gái. Ngày nghỉ thường ở công viên với chú chó Jiro.')]
sl('Giới thiệu nhân viên <small>読む · 国際交流協会の掲示板</small>',
   '<div class="big2" style="grid-template-columns:repeat(3,1fr)">' + ''.join(
       f'<div class="exl" style="margin-top:0"><b class="lbl">{n}</b><div class="jpt" style="margin-top:10px">{J(j)}</div><div class="vi st" style="margin-top:8px;font-size:24px;color:#47647a">{v}</div></div>' for n, j, v in CARDS) + '</div>')
for n, (q, right, wr) in enumerate([('フローリさんの趣味は何ですか。', '料理', ['旅行', 'いけばな', '中国語']),
                                   ('たかしさんは休みの日に、何をしますか。', '海や山に行きます', ['犬と公園にいます', 'アニメを見ます', '料理をします']),
                                   ('フローリさんは何を習っていますか。', 'いけばな', ['中国語', '英語', 'ピアノ'])]):
    o, a = shuf(right, wr, n + 1)
    quiz(J(q), [J(x) for x in o], a, f'Đọc đoạn giới thiệu {"フローリ たかし フローリ".split()[n]} · {html.escape(right)}', 'いろどり 初級1 第2課 · 読む')

# ===== 7. Nói
sec('04', 'Nói', 'はなす', 'Nói về sở thích và ngày nghỉ · Can-do 04, 05', 7)
sl('Hỏi – đáp về sở thích <small>Mẫu hội thoại · 話す</small>',
   '<div class="big2"><div class="dlg">' + ''.join(f'<div><b>{x}</b>{J(t)}<small>{v}</small></div>' for x, t, v in [
       ('A', '趣味は何ですか？', 'Sở thích của bạn là gì?'), ('B', '料理をすることです。', 'Là nấu ăn.'),
       ('A', '好きなことは何ですか？', 'Việc bạn thích là gì?'), ('B', '音楽を聞くことです。あと、ゲームをするのが好きです。', 'Là nghe nhạc. Ngoài ra tôi thích chơi game.'),
       ('A', 'そうですか。', 'Vậy à.')]) + '</div>'
   '<div class="exp st">Gợi ý nói: <span class="jpt">趣味は〜です。</span> <span class="jpt">〜ことです。</span> <span class="jpt">〜のが好きです。</span><br>Đáp lại người nghe: <span class="jpt">そうですか。／私もです。</span></div></div>')
sl('Ngày nghỉ bạn làm gì? <small>Mẫu 1 · shadowing 02-11, 02-12</small>', AUD2('02-11', 'shadowing') + AUD2('02-12', 'shadowing') +
   '<div class="dlg" style="margin-top:12px">' + ''.join(f'<div><b>{x}</b>{J(t)}<small>{v}</small></div>' for x, t, v in [
       ('A', '休みの日は、何をしますか？', 'Ngày nghỉ bạn làm gì?'), ('B', 'たいてい、バドミントンをします。スポーツが好きです。', 'Tôi thường chơi cầu lông. Tôi thích thể thao.'),
       ('A', 'どこでしますか？', 'Chơi ở đâu?'), ('B', '市の体育館でします。', 'Ở nhà thi đấu thành phố.'),
       ('A', 'だれとしますか？', 'Chơi với ai?'), ('B', '友だちとします。夕方までバドミントンをして、そのあと、みんなでご飯を食べます。本当に楽しいです。', 'Với bạn. Chơi đến chiều tối, rồi cả nhóm đi ăn. Vui lắm.')]) + '</div>')
sl('Tự nói về mình <small>自分のことを話しましょう · Can-do 04–05</small>',
   '<div class="kgr g2"><div class="kcd kb"><h3>Bước 1 · Ghi chú</h3><ul class="ck"><li>趣味・好きなこと（例：料理）</li><li>休みの日（何を・どこで・だれと）</li><li>勉強していること／習っていること</li></ul></div>'
   '<div class="kcd kp"><h3>Bước 2 · Nói 2–3 câu</h3><ul class="ck"><li><span class="jp">趣味は〜です。</span></li><li><span class="jp">休みの日は、〜で〜をします。</span></li><li><span class="jp">〜のが好きです。</span></li></ul></div></div>')

# ===== 8. Đề JFT
sec('05', 'Kết nối đề JFT', 'しけんにでる', 'Những gì vừa học xuất hiện trong đề thế nào', 10)
def exq_t(eid, qi, lab, src):
    e = EXAMS[eid]; q = e['qs'][qi]
    if q.get('au') or q.get('img') or q.get('imgs'):
        return exq(S, CR, eid, qi, lab, src, bool(q.get('au')))
    ks = 'abcd'; a = q['a'][0]
    ob = ''.join(f'<button class="o" data-k="{ks[i]}"><b>{ks[i]}</b><span class="jp ot">{o["t"]}</span><i></i><em></em></button>' for i, o in enumerate(q['o']))
    S.append(f'<section class="slide qz ls"><div class="kk2">{lab} <span class="src">{src} · {html.escape(e["title"])} câu {qi + 1} trong app</span></div><h2 class="jp q{" qlong" if len(re.sub("<[^>]+>", "", q["t"])) > 60 else ""}">{q["t"]}</h2>'
             f'<div class="opts list" data-a="{ks[a]}">{ob}</div><div class="ex lex">{q.get("ex", "")}</div><button class="lsb" onclick="this.previousElementSibling.classList.toggle(&quot;open&quot;)">📄 Dịch · giải thích</button>{CR}</section>')
JFT2 = [('jft-y5', 8, '文字と語彙'), ('jft-f9', 12, '文字と語彙'), ('jft-f10', 11, '文字と語彙'), ('jft-f1', 10, '文字と語彙'), ('jft-y5', 13, '会話と表現'),
        ('jft-y1', 14, '会話と表現'), ('jft-f5', 23, '会話と表現'), ('jft-g21', 4, '文字と語彙'), ('jft-f9', 38, '読解'), ('jft-g24', 35, '読解')]
for i, (eid, qi, part) in enumerate(JFT2):
    exq_t(eid, qi, f'Đề JFT {i + 1}', part)

# ===== 9. Kết
sl('Tổng kết buổi 7', '<div class="kgr g2"><div class="kcd kb"><h3>Đã học</h3><ul class="ck"><li>〜ことです · 〜のが好きです</li><li>【人】と【場所】でV-ます</li><li>V1-て、V2 · V-ています②</li><li>Nができます</li><li>8 chữ Hán · 12 từ 【趣味】</li><li>10 câu đề JFT dùng đúng bài này</li></ul></div>'
   '<div class="kcd kp"><h3>Bài tập về nhà</h3><ul class="ck"><li>Chia 〜ことです / 〜のが好きです với 10 động từ</li><li>Viết 3–5 câu về sở thích và ngày nghỉ của bạn</li><li>Làm lại 10 câu đề JFT trong app</li></ul></div></div>')
S.append(f'''<section class="slide dark"><div class="cover"><img class="lg" src="{LOGO}"><div class="kk">おつかれさまでした！</div><h1>Hết buổi 7<br><span>Buổi sau: 初級1 第3課</span></h1><p>趣味は料理をすることです</p></div>{CR}</section>''')


used = set(''.join(KW))
out = (HEAD2.replace('<title>Kính ngữ trong JFT-Basic</title>', '<title>Lớp cơ bản · Buổi 7 · いろどり 初級1 第2課</title>') + ''.join(S)
       + '<script>window.KVG=' + json.dumps({c: KVG[c] for c in used if c in KVG}, ensure_ascii=False, separators=(',', ':')) + '</script>' + KVGJS + TAIL + VSTEP + '''<script>window.cloudMix=s=>{const w=s.querySelector('.clw');const a=[...w.children];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}a.forEach(x=>{x.classList.remove('on','sh');w.appendChild(x)});
const n=a.map((_,i)=>i+1);for(let i=n.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[n[i],n[j]]=[n[j],n[i]]}a.forEach((x,i)=>x.querySelector('i').textContent=n[i])};
(()=>{const _st=step;step=function(){const s=S[cur];const w=s&&s.querySelector('.clw.ckv');if(w){const h=w.querySelector('.cld:not(.sh)');if(h){h.classList.add('sh');return}}_st()}})();
(()=>{const _st2=step;step=function(){const s=S[cur];const w=s&&s.querySelector('.rvw');if(w){const h=w.querySelector('.rv:not(.sh)');if(h){h.classList.add('sh');return}}_st2()}})();
document.querySelectorAll('.clw').forEach(w=>{cloudMix(w.closest('.slide'));w.querySelectorAll('.cld').forEach(c=>c.onclick=e=>{e.stopPropagation();c.classList.toggle('on')})});</script>''')
open(R + 'public/tailieu/Buoi07_Shokyu1_Bai02.html', 'w').write(out)
print(len(S), 'slides', len(out) // 1024, 'KB')

