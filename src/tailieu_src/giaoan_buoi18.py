# Giáo án giáo viên · Cấp tốc Buổi 18 (いろどり 初級1 第16・17・18課)
# Chạy: python3 src/tailieu_src/giaoan_buoi18.py /tmp/ga18/GiaoAn.html  → in PDF: node src/tailieu_src/giaoan_buoi18_pdf.js <html> <pdf>
# Đi theo đúng thứ tự slide của Buoi18_Shokyu1_Bai16_17_18.html (dựng lại slide trước, script này tự dựng lại).
import sys, os, re, html as H
R = '/home/claude/anhtrong-jft-app/'
exec(open(R + 'src/tailieu_src/buoi18_captoc_shokyu1_bai16_18_build.py').read())
exec(open(R + 'src/tailieu_src/giaoan_buoi18_notes.py').read())
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ga18/GiaoAn_CapToc_Buoi18.html'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
E = H.escape
FD = '/tmp/fs/node_modules/@fontsource/'
FONT = ''.join(f'<link rel="stylesheet" href="file://{FD}m-plus-rounded-1c/{w}.css">' for w in (500, 700, 800)) + f'<link rel="stylesheet" href="file://{FD}klee-one/600.css">'
CSS = '''<style>@page{size:A4;margin:14mm 13mm 14mm}
body{font-family:"M PLUS Rounded 1c","Noto Sans CJK JP",sans-serif;font-size:10.6pt;color:#1d2b36;line-height:1.55}
.jp,.ja{font-family:"Klee One","Noto Serif CJK JP",serif;font-weight:600}rt{font-size:.55em}
h1{font-size:19pt;color:#0d5a8c;margin:0 0 2mm}h2.sec{font-size:13.5pt;color:#fff;background:#0d5a8c;border-radius:6px;padding:2mm 4mm;margin:6mm 0 3mm;break-after:avoid}
.meta{color:#5a6f80;font-size:9.5pt}
.s{border:1px solid #d6e1ea;border-radius:7px;padding:2.4mm 3.4mm;margin:0 0 3mm}.s.sm{break-inside:avoid}.s .hd{break-after:avoid}
.s .hd{display:flex;gap:3mm;align-items:baseline;border-bottom:1px dashed #d6e1ea;padding-bottom:1mm;margin-bottom:1.5mm}
.s .no{background:#c42f66;color:#fff;border-radius:5px;padding:0 2mm;font-weight:800;font-size:9.5pt;white-space:nowrap}
.s .tt{font-weight:800;color:#0d2b40}.s .tm{margin-left:auto;color:#5a6f80;font-size:9pt;white-space:nowrap}
.l{margin:1mm 0}.l b.k{display:inline-block;min-width:22mm;color:#0d5a8c}
.bx{background:#f4f8fb;border-radius:5px;padding:1.5mm 3mm;margin:1mm 0;white-space:pre-line}
.de{background:#fff6e0;border-left:3px solid #f2a93b;border-radius:4px;padding:1.2mm 3mm;margin:1.2mm 0}
.ask{background:#eef7ee;border-left:3px solid #2f9e5b;border-radius:4px;padding:1.2mm 3mm;margin:1.2mm 0}
.proc{background:#fdeef4;border:1px solid #f1b9cf;border-radius:6px;padding:2mm 3.5mm;margin:2mm 0;break-inside:avoid}
table.v{width:100%;border-collapse:collapse;margin:1mm 0;font-size:9.8pt}table.v td{border-top:1px solid #e3ebf2;padding:.8mm 1.5mm;vertical-align:top}table.v td:first-child{width:36%}
.ex .ans{font-weight:800;color:#2f7a48}.ex .lb{display:inline-block;margin-top:1mm;font-size:8.5pt;font-weight:800;color:#fff;background:#6b8296;border-radius:3px;padding:0 1.5mm}.ex div{margin:.5mm 0}
.opt{margin:.5mm 0 .5mm 3mm}.opt.ok{color:#2f7a48;font-weight:800}
.toc td{padding:.6mm 2mm;border-top:1px solid #e3ebf2}
</style>'''

plain = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<rt>.*?</rt>', '', h))).strip()
def title_of(sh):
    m = re.search(r'<h2(?![^>]*class="jp q)[^>]*>(.*?)</h2>', sh, re.S)
    if m: return plain(re.sub(r'<small>.*?</small>', '', m.group(1)))
    m = re.search(r'<div class="kk2">(.*?)</div>', sh, re.S)
    return plain(m.group(1)) if m else ''

def vtable(words):
    rows = ''.join(f'<tr><td class="jp">{E(w)}</td><td>{E(VX.get(w, ""))}</td></tr>' for w in words if VX.get(w))
    return f'<table class="v">{rows}</table>' if rows else ''

def exparts(ex):
    """Tách khung giải thích của câu trong ngân hàng đề."""
    ex = re.sub(r'<span class="lb">\s*TỪ VỰNG.*$', '', ex, flags=re.S)
    return f'<div class="ex">{ex}</div>'

PROC_L = ('<div class="proc"><b>Quy trình chữa 1 câu nghe (~2 phút)</b>: ① Cho lớp đọc câu hỏi + phương án (10 giây) ② Nghe lần 1, không nhìn chữ, mỗi em tự chọn '
          '③ Lớp giơ tay a/b/c ④ Nghe lần 2 (thi thật được nghe tối đa 2 lần) ⑤ Bấm "Script", chỉ đúng câu chứa đáp án, cả lớp đọc lại câu đó ⑥ Gọi tên mẫu ngữ pháp có trong câu.</div>')
PROC_R = ('<div class="proc"><b>Quy trình chữa 1 câu đọc (~2 phút)</b>: ① Cho lớp tự làm 1 phút theo 4 bước ② Hỏi: từ khóa trong câu hỏi là gì? ③ Chỉ câu trong bài chứa đáp án (khoanh bằng bút dạ) '
          '④ Nói vì sao từng phương án sai: trái ý bài hay bài không nói ⑤ Bấm "Dịch · giải thích" nếu lớp chưa hiểu bài.</div>')
PROC_Q = '<div class="proc"><b>Câu đề trong app</b>: cho lớp chọn trong 30 giây, bấm phương án để hiện đúng/sai, bấm "Dịch · giải thích" khi cần.</div>'

def opts_html(o, a):
    return ''.join(f'<div class="opt{" ok" if i == a else ""}">{"abcd"[i]}. {x}</div>' for i, x in enumerate(o))

parts, toc, cur_sec, seen_proc = [], [], None, set()
for i, (sh, m) in enumerate(zip(S, META)):
    n = i + 1; k = m.get('k'); tt = title_of(sh); body = ''; tm = ''
    if k == 'sec':
        cur_sec = f'{m["n"]} · {m["t"]}'
        toc.append((n, cur_sec, m.get('m')))
        parts.append(f'<h2 class="sec">{E(cur_sec)}{f" · {m[chr(109)]} phút" if m.get("m") else ""}</h2>')
        body = f'<div class="l">Chuyển phần: {E(m["d"])}.</div>'
        if m['t'] == 'Nghe hiểu' and 'L' not in seen_proc: body += PROC_L; seen_proc.add('L')
        if m['t'] == 'Đọc hiểu' and 'R' not in seen_proc: body += PROC_R; seen_proc.add('R')
        tt = cur_sec
    elif k == 'x':
        g = GX.get(m['key'])
        if g:
            tt2, tmin, talk, ask, de = g; tt = tt or tt2; tm = f'{tmin} phút'
            body = f'<div class="l"><b class="k">Lời giảng</b>{E(talk)}</div>'
            if ask: body += f'<div class="ask"><b>Hỏi lớp:</b> {E(ask)}</div>'
            if de: body += f'<div class="de"><b>Hướng ra đề:</b> {E(de)}</div>'
            key = m['key']
            if key == 'body': body += vtable([w for w, _, _ in BODY])
            if key == 'sym': body += vtable(SYM + ADV)
            if key == 'health': body += vtable([w for _, w, _ in HL])
            if key == 'visit': body += vtable([a for a, _, _ in VISIT])
            if key == 'gift': body += vtable(GIFT)
            if key == 'fam': body += f'<div class="bx">{E(VX["FAM"])}</div>'
            if key == 'oiwai': body += vtable(['誕生日', '結婚 / 結婚する', '出産 / 子どもが生まれる', '合格 / 合格する', 'フォトフレーム', '時計', 'ネクタイ', 'アクセサリー', 'ハンカチ', '花', 'ケーキ', 'ギフトカード'])
            if key == 'wish': body += vtable([a for a, _ in WISH])
    elif k == 'kanji':
        tm = '3 phút'
        body = '<div class="l"><b class="k">Lời giảng</b>Bấm ✍ Nét để lớp xem cách viết; bấm → hiện cách đọc, Hán Việt, cách nhớ, ví dụ. Mỗi chữ: đọc Hán Việt → nói cách nhớ → lớp đọc câu ví dụ.</div><table class="v">'
        for w in m['words']:
            kk = K1[w]; ex = kk.get('ex') or {}
            rd = '、'.join(kk.get('rd') or [])
            body += (f'<tr><td><span class="jp" style="font-size:13pt">{E(w)}</span> · {E(kk["r"])} · <b>{E(kk["hv"])}</b><br>{E(kk["vi"])}</td><td>{E(kk.get("tip", ""))}'
                     + (f'<br><span class="jp">{ex["jp"]}</span> – {E(ex.get("vi", ""))}' if ex.get('jp') else '')
                     + (f'<br><i>Cách đọc dễ nhầm: {E(rd)}</i>' if rd else '') + (f'<br><b>{E(KX[w])}</b>' if w in KX else '') + '</td></tr>')
        body += '</table>'
    elif k == 'ksent':
        tm = '3 phút'
        body = '<div class="l"><b class="k">Lời giảng</b>Lớp tự đọc trong 1 phút, gọi từng em đọc 1 câu, bấm câu để hiện cách đọc và nghĩa.</div>' + ''.join(
            f'<div class="l">{"①②③④⑤⑥⑦⑧"[j]} <span class="jp">{J(s)}</span> – {E(v)}</div>' for j, (s, v) in enumerate(m['sents']))
    elif k == 'gram':
        p = GPt(m['b'], m['no']); talk, board, ask, de = GS[(m['b'], m['no'])]; tm = '5 phút'
        exs = (p.get('examples') or []) + (p.get('more_examples') or [])
        body = (f'<div class="l"><b class="k">Mẫu</b><span class="jp">{RB(p["pattern"])}</span> – {E(p["meaning_vi"])}</div>'
                f'<div class="l"><b class="k">Lời giảng</b>{E(talk)}</div><div class="bx"><b>Viết bảng:</b>\n<span class="jp">{E(board)}</span></div>'
                + ''.join(f'<div class="l">· {E(x)}</div>' for x in p.get('explain_vi', [])[:4])
                + '<div class="l"><b class="k">Câu ví dụ</b></div>' + ''.join(f'<div class="l" style="margin-left:4mm"><span class="jp">{RB(e["jp"])}</span> – {E(e["vi"])}</div>' for e in exs[:4])
                + f'<div class="ask"><b>Hỏi lớp:</b> {E(ask)}</div><div class="de"><b>Hướng ra đề:</b> {E(de)}</div>')
    elif k == 'gq':
        q = GPt(m['b'], m['no'])['quiz'][m['i']]; tm = '1 phút'
        body = (f'<div class="l"><span class="jp">{RB(q["q"])}</span></div>' + opts_html([f'<span class="jp">{RB(o)}</span>' for o in q['o']], q['a'])
                + f'<div class="l"><b class="k">Chữa</b>{RB(q.get("ex_vi", ""))}</div>')
    elif k in ('vq', 'kq'):
        tm = '1 phút'
        src = VW[m['w']] if k == 'vq' else K1[m['w']]
        body = (f'<div class="l">{E(m["w"])}</div>' + opts_html([E(o) for o in m['o']], m['a'])
                + f'<div class="l"><b class="k">Chữa</b>Đúng: {E(src["r"])} – {E(src["vi"])}. Các phương án còn lại là cách đọc gần giống (sai trường âm, sai âm đục, sai ngắt âm) — đúng kiểu đề chữ Hán JFT.</div>')
    elif k == 'bank':
        q = EXAMS[m['eid']]['qs'][m['qi']]; a = q['a'][0]; listen = bool(q.get('au'))
        tm = '2 phút'
        tt = f'{m["lab"]} · {m["part"]} · {m["title"]} câu {m["no"]}'
        body = (f'<div class="l"><span class="jp">{q["t"]}</span></div>' + opts_html([f'<span class="jp">{o["t"]}</span>' if o.get('t') else '(tranh)' for o in q['o']], a)
                + exparts(q.get('ex', '')))
        if not listen and m['part'].startswith('読解') and 'R' not in seen_proc: body = PROC_R + body; seen_proc.add('R')
        if not listen and not m['part'].startswith(('読解', '聴解')) and 'Q' not in seen_proc: body = PROC_Q + body; seen_proc.add('Q')
        body += f'<div class="de"><b>Gắn với:</b> {E(m["ctx"])}</div>'
    else:
        body = ''
    parts.append(f'<div class="s{" sm" if len(body) < 2500 else ""}"><div class="hd"><span class="no">Slide {n}</span><span class="tt">{E(tt)}</span><span class="tm">{tm}</span></div>{body}</div>')

intro = (f'<h1>Giáo án · Khoá cấp tốc · Buổi 18</h1><div class="meta">いろどり 生活の日本語 初級1 第16・17・18課 · {len(S)} slide · khoảng 3 giờ (có thể tách 2 buổi: Bài 16–17 / Bài 18) · '
         'file slide: Buoi18_Shokyu1_Bai16_17_18.html</div>'
         '<div class="proc"><b>Mục tiêu</b>: học xong 3 bài cuối 初級1 (từ vựng, chữ Hán, 11 mẫu ngữ pháp); làm câu đề thật trong app ngay sau từng mẫu; luyện nghe bằng câu trong ngân hàng đề (audio đúng bản thu sách いろどり); '
         'học kỹ năng đọc hiểu: 4 bước làm bài đọc, đọc áp phích, email cảm ơn, bài đăng mạng xã hội.</div>'
         '<table class="toc" style="width:100%;border-collapse:collapse;font-size:9.8pt">' + ''.join(f'<tr><td>Slide {n}</td><td>{E(t)}</td><td>{f"{mm} phút" if mm else ""}</td></tr>' for n, t, mm in toc) + '</table>')
foot = ('<div class="meta" style="margin-top:6mm">出典：いろどり 生活の日本語 初級1 (Quỹ Giao lưu Quốc tế Nhật Bản) · 文法ノート いろどり · câu đề: ngân hàng đề trong app Anh Trọng Dạy JFT · '
        'lời giảng, cách viết bảng, câu hỏi lớp, hướng ra đề là tự soạn.</div>')
open(OUT, 'w').write('<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Giáo án Cấp tốc Buổi 18</title>' + FONT + CSS + '</head><body>' + intro + ''.join(parts) + foot + '</body></html>')
print(OUT, len(S), 'slides')
