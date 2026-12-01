"""Giáo án giáo viên · Lớp cơ bản Buổi 6 (いろどり 初級1 第1課) — 29/11/2026.
Bước 1 (thư mục có playwright): node src/tailieu_src/giaoan_extract2.js Buoi06_Shokyu1_Bai01.html /tmp/ga/b6.json
Bước 2: python3 src/tailieu_src/giaoan_buoi06.py → /tmp/ga/GiaoAn_LopCoBan_Buoi06.html → PDF (playwright page.pdf A4)
Lời giảng, nhấn mạnh, cách dạy: tự soạn. Từ vựng, chữ Hán, câu ví dụ: いろどり 初級1 第1課 + 文法ノート いろどり. Câu đề JFT: bộ đề trong app."""
import json, html, re, os
R = '/home/claude/anhtrong-jft-app/'
_src = open(R + 'src/tailieu_src/tongon_nhapmon_build.py').read()
exec(_src[:_src.index('# ---------------- BUỔI 1')])
_old = open(R + 'src/tailieu_src/giaoan_tongon_nhapmon.py').read()
CSS = re.search(r"CSS = '''(.*?)'''", _old, re.S).group(1)
CSS = CSS.replace('</style>', '.sc{background:#eef7ee;border-left:4px solid #2f9e5b;padding:6px 10px;border-radius:6px;margin:5px 0}.sc b{color:#2f7a48}.pl{margin:4px 0 4px 18px;padding:0}'
                  '.ls{font-size:9.5pt;background:#f6f8fa;border-radius:6px;padding:6px 10px;margin-top:4px}.ls .lb{display:block;font-weight:700;color:#0d5a8c;margin-top:4px}</style>')
_FD = next((d for d in ('/home/claude/jftlich/f/node_modules/@fontsource/', '/tmp/fs/node_modules/@fontsource/') if os.path.isdir(d + 'm-plus-rounded-1c')), '/tmp/fs/node_modules/@fontsource/')
FONT = ''.join(f'<link rel="stylesheet" href="file://{_FD}m-plus-rounded-1c/{w}.css">' for w in (500, 700, 800))
E = html.escape
K1 = {k['w']: k for k in DOCS['kanji']['初級1']}
V1 = [w for w in DOCS['vocab']['初級1'] if w['b'] == 1]
J = lambda s: f'<span class="jp">{RB(s)}</span>'

# ---------- lời giảng tự soạn ----------
JOBX = {
 'レストランで働く': 'Trợ từ <b>で</b> chỉ nơi làm việc. 働く (ĐỘNG) là đi làm có lương. Hỏi nhanh: “Ai từng làm nhà hàng?” để lớp nói theo: レストランで働いていました (chỉ cần nghe, chưa dạy).',
 'ホテルで働く': 'Cùng mẫu <b>[nơi] で 働く</b>, chỉ thay nơi chốn. Gợi ý: ngành khách sạn cũng là một ngành đặc định kỹ năng.',
 '工場で働く': '工場 đọc <b>こうじょう</b> (CÔNG TRƯỜNG — “trường” là nơi chốn), có trường âm ở cả hai chữ. Học viên hay đọc thiếu thành こじょう.',
 '介護の仕事をする': '介護 (GIỚI HỘ) là chăm sóc người già, người bệnh. Mẫu <b>〜の仕事をする</b> = làm công việc ~. Không nói 介護で働く vì 介護 không phải nơi chốn.',
 '建設の仕事をする': '建設 (KIẾN THIẾT) là xây dựng. Cùng mẫu 〜の仕事をする như từ trước — cho lớp tự ghép: 農業の仕事をする, 食品の仕事をする.',
 '野菜を作る': 'Người Nhật không có động từ riêng cho “trồng rau”, họ nói <b>làm ra rau</b>: 野菜を作る (TÁC). Dùng cho công việc nông nghiệp.',
 '日本語学校で勉強する': '日本語学校 (trường tiếng Nhật) + で + 勉強する. Nhắc: で đi với nơi diễn ra hành động.',
 '専門学校に通う': '専門学校 (CHUYÊN MÔN HỌC HIỆU) là trường dạy nghề. 通う (THÔNG) = đi đi về về đều đặn, đi với trợ từ <b>に</b> chứ không phải で — học viên rất hay nhầm.',
 '主婦 / 主夫': 'Hai chữ cùng đọc <b>しゅふ</b>: 主婦 (婦 = phụ nữ) là vợ nội trợ, 主夫 (夫 = chồng) là chồng nội trợ. Nghe giống hệt, chỉ nhìn chữ mới phân biệt được.'}
FEEL = {
 '忙しい': ('いそがしい', 'bận', 'Tính từ い. Hỏi lớp: 仕事は忙しいですか？ — trả lời はい、とても忙しいです。'),
 '大変': ('たいへん', 'vất vả', 'Tính từ な. Ngoài nghĩa vất vả, người Nhật còn nói 大変ですね để cảm thông với người khác.'),
 '疲れる': ('つかれる', 'mệt', 'Động từ. Khi nói đang mệt thì dùng <b>疲れました</b> (dạng quá khứ), không nói 疲れます.'),
 'まあまあ': ('まあまあ', 'tàm tạm', 'Câu trả lời an toàn khi được hỏi 仕事はどうですか. Hay đi cùng でも ở câu sau.'),
 '楽しい': ('たのしい', 'vui', 'Tính từ い. Vui khi tham gia, trải nghiệm việc gì đó.'),
 'おもしろい': ('おもしろい', 'thú vị', 'Phân biệt với 楽しい: おもしろい là thấy hay, thú vị (công việc, phim); 楽しい là cảm giác vui của mình.'),
 'みんな親切': ('みんなしんせつ', 'mọi người tốt bụng', '親切 (THÂN THIẾT) là tính từ な: みんな親切です.'),
 '勉強になる': ('べんきょうになる', 'học hỏi được nhiều', 'Không có nghĩa là “đi học”. Dùng khi công việc vất vả nhưng mình học được nhiều điều: 大変です。でも、勉強になります。 — câu này có trong đề JFT.'),
 '生活': ('せいかつ', 'cuộc sống', 'Từ Hán Việt “sinh hoạt” nhưng nghĩa là cuộc sống: 日本の生活はどうですか？'),
 '慣れる': ('なれる', 'quen', 'Đi với trợ từ <b>に</b>: 日本の生活に慣れました. Câu hỏi 日本に慣れましたか？ rất hay gặp trong phần nghe.')}

# ---------- 17 slide chữ Hán (mỗi chữ 1 slide, theo thứ tự slide 19–35) ----------
KSEQ = [('学生','学'),('学生','生'),('仕事','仕'),('仕事','事'),('学校','学'),('学校','校'),('元気','元'),('元気','気'),
        ('生活','生'),('生活','活'),('忙しい','忙'),('去年','去'),('去年','年'),('働く','働'),('先週','先'),('先週','週'),('作る','作')]
KC = {
 19: 'Bộ 冖 (mái nhà) ở trên, 子 (con trẻ) ở dưới: con trẻ học dưới mái nhà. Âm On ガク, Kun まな.ぶ (học). Trong 学生 đọc がく.',
 20: 'Chữ dưới mái nhà là 生 (SINH): cây non vừa mọc khỏi mặt đất. Trong 学生 đọc せい. Đừng đọc nhầm しょう (đọc khác trong 一年生).',
 21: 'Bộ nhân 亻 (người) bên trái + 士 bên phải: người phục vụ việc. Âm On シ・ジ, Kun つか.える (phục vụ). Nhớ bộ 亻 là chữ này liên quan đến người làm việc.',
 22: 'Lưu ý quan trọng: 仕事 đọc しごと, 事 đọc ごと (cách đọc Kun), không đọc じ. Học viên hay đọc thành しじ, phải sửa ngay. Âm On ジ・ズ, Kun こと.',
 23: 'Trong 学校 chữ 学 đọc がっ (có っ) vì đứng trước こう. Đặt cạnh 学生 để so: cùng một chữ nhưng cách đọc đổi theo từ ghép.',
 24: 'Bộ 木 (mộc) bên trái: trường học xưa làm bằng gỗ. Âm On コウ. Ghép với がっ thành がっこう. Học viên hay đọc thành こう một mình, phải nhớ là đi với 学.',
 25: 'Chữ 元 (NGUYÊN) nghĩa là gốc, nguồn. Âm On ゲン・ガン, Kun もと (gốc, trước). Trong 元気 đọc げん.',
 26: 'Khí lực (気) là gốc của sức khoẻ, nên 元気 = khoẻ mạnh. Âm On キ・ケ. Trong 元気 đọc き (thành げんき). Nhắc lại TIPS: お元気ですか chỉ hỏi khi lâu ngày mới gặp.',
 27: 'Lại gặp 生 nhưng ở 生活 vẫn đọc せい như trong 学生. Nghĩa: sống (生) + hoạt động (活) = cuộc sống hằng ngày.',
 28: 'Bộ 氵 (nước) bên trái: nước chảy là sống động → hoạt động, sinh hoạt. Âm On カツ. Trong 生活 đọc かつ (thành せいかつ).',
 29: 'Bộ tâm 忄 (lòng) + 亡 (mất): bận đến mất cả tâm trí. Âm On ボウ, Kun いそが.しい. Chữ 忙 đi với phần kana しい viết sau: 忙しい.',
 30: 'Đi qua, đã qua (khứ). Âm On キョ・コ, Kun さ.る (rời đi). Trong 去年 đọc きょ. Đừng nhầm với きょう (hôm nay).',
 31: 'Năm (NIÊN). Âm On ネン, Kun とし. Trong 去年 đọc ねん. Lưu ý: 4年 đọc よねん, không đọc よんねん (xem slide Cách đọc か月・年).',
 32: 'Bộ 亻 (người) + 動 (ĐỘNG, chuyển động): người chuyển động = làm việc. Âm On ドウ, Kun はたら.く. Chỉ viết thêm く sau chữ Hán: 働く, không viết 働らく.',
 33: 'Trước, đi trước (TIÊN). Âm On セン, Kun さき. Nhớ bộ ba: 先週・今週・来週 (tuần trước, tuần này, tuần sau) cùng chữ 週.',
 34: 'Tuần (CHU). Âm On シュウ. Bộ 辶 (đi) + 周 (vòng quanh): đi một vòng là một tuần. Trong 先週 đọc しゅう (thành せんしゅう).',
 35: 'Bộ 亻 (người) + 乍: người làm ra đồ vật. Âm On サク・サ, Kun つく.る. 作る = làm ra, nấu (料理を作る), trồng (野菜を作る).',
}

KX = {
 '学生': '学 (HỌC) có mái nhà và chữ 子 (con) bên dưới — trẻ con học dưới mái nhà. 生 (SINH) là cây mọc lên từ đất. Đọc がくせい, dùng cho cả sinh viên đại học.',
 '仕事': '仕 (SĨ) có bộ nhân 亻: người phục vụ. 事 (SỰ) là việc. 仕事 = công việc. Câu hay gặp nhất của bài: 仕事はどうですか？',
 '学校': 'Đặt cạnh 学生 để so: 学 trong 学校 đọc <b>がっ</b> (có っ) vì đứng trước こう. 校 (HIỆU) có bộ mộc 木 — trường học xưa làm bằng gỗ.',
 '元気': '元 (NGUYÊN) = gốc, 気 (KHÍ) = khí lực → khoẻ. Nhắc lại TIPS: お元気ですか chỉ dùng khi lâu ngày mới gặp.',
 '生活': 'Giống từ Hán Việt “sinh hoạt” nhưng nghĩa là cuộc sống. 生 ở đây đọc せい như trong 学生.',
 '忙しい': '忙 (MANG) = bộ tâm 忄 + 亡 (vong = mất): bận đến mất cả tâm trí. Viết しい sau chữ Hán.',
 '去年': '去 (KHỨ) như trong “quá khứ” = đã qua. 去年 = năm ngoái, đọc きょねん. Dùng ngay ở ngữ pháp ❸: 去年の9月に来ました。',
 '働く': '働 = bộ nhân 亻 + 動 (ĐỘNG = chuyển động): người chuyển động = làm việc. Chỉ viết thêm く: 働く, không viết 働らく — đề hay cho phương án sai này.',
 '先週': '先 (TIÊN) = trước, 週 (CHU) = tuần. Cho lớp đọc cả bộ: 先週・今週・来週.',
 '作る': '作 (TÁC) có bộ nhân 亻: người làm ra đồ vật. 作る = làm ra, nấu (料理を作る), trồng (野菜を作る).'}
SEC = {'Từ vựng': 'Phần từ vựng có 3 slide: nghe và chép từ chỉ công việc, từ nói cảm nghĩ, cách đọc か月・年. Sau đó là 10 câu luyện.',
       'Chữ Hán': 'Mỗi chữ 1 slide: nét viết tự chạy khi mở slide, học viên viết theo ra giấy. Giảng theo thứ tự: cách đọc → từng chữ (Hán Việt, On, Kun) → cách nhớ → ví dụ.',
       'Ngữ pháp': 'Bắt đầu bằng 3 câu nghe đoán quan hệ (dẫn vào ❶), sau đó ❷ ❸, thể テ, rồi ❹. Mỗi phần có câu luyện ngay sau.',
       'Nghe hiểu': 'Nghe đủ 3 phần của sách. Mỗi câu: đọc câu hỏi và phương án trước → nghe lần 1, bình chọn → nghe lần 2 → Đáp án → mở 📄 Script.',
       'Kết nối đề JFT': 'Cho học viên thấy những gì vừa học xuất hiện trong đề thật thế nào. Làm như thi: tự làm, bình chọn, rồi chữa bằng 📄 Dịch · giải thích.'}
OTHER = {
 3: ('Khởi động', 'Hỏi cả lớp câu trên slide: 日本に行ったら、したい仕事がありますか？ Cho 3–4 bạn trả lời bằng tiếng Việt cũng được. Từ câu trả lời, dẫn vào bài: hôm nay mình học cách nói “ở Nhật mình đang làm việc gì”.', ''),
 5: ('Nghe và chép · từ chỉ công việc', 'Thao tác: (1) Học viên chuẩn bị giấy, ghi a–i. (2) Bấm ▶ trên từng tranh, mỗi từ phát 2 lần, học viên chép bằng hiragana/katakana. (3) Xong cả 9 từ, bấm → để hiện đáp án lần lượt a, b, c…, học viên tự chấm. (4) Cả lớp đọc to từng từ, anh giảng theo phần dưới.', 'JOB'),
 7: ('Từ vựng · 【期間】 khoảng thời gian', 'Bật 01-11 (か月), 01-12 (年), 01-13 (mốc quá khứ), cả lớp đọc theo. Ô hồng là cách đọc đặc biệt, phải thuộc: <b>いっかげつ・ろっかげつ・じゅっかげつ</b>, <b>よねん</b> (không phải よんねん), <b>半年 はんとし</b> = nửa năm. Hỏi nhanh: “3 tháng” → さんかげつ, “4 năm” → よねん.', ''),
 42: ('Ngữ pháp ❶ · 丁寧体・普通体', 'Cho nghe lại 3 đoạn vừa làm (bấm 🔊 dưới từng tranh). Hỏi lớp: ai nói です・ます? Kết luận: <b>丁寧体</b> (です・ます) dùng với người chưa thân, người trên, khách; <b>普通体</b> (thể thông thường) dùng với bạn thân, gia đình, người dưới. Tranh 3: một người nói thông thường, một người đáp lịch sự → quan hệ trên – dưới.', 'Phần nghe JFT có nhiều hội thoại bạn bè nói 普通体 (元気？ うん。). Học viên phải nghe hiểu cả hai thể, dù khi nói chỉ cần dùng です・ます.'),
 44: ('Đời sống ở Nhật · TIPS', 'Đọc từng ý. Hỏi: “Khách hàng nhỏ tuổi hơn mình thì nói thể nào?” → vẫn là 丁寧体, vì khách luôn là người trên. Ý thứ hai: お元気ですか không dùng để chào mỗi ngày, chỉ khi lâu ngày mới gặp; trả lời はい、おかげさまで。', ''),
 49: ('Ngữ pháp ❷ · 【期間】になります', '<b>どのぐらいになりますか</b> hỏi “được bao lâu rồi”. Trả lời: 【khoảng thời gian】＋になります. Mốc bắt đầu nói bằng thể テ: 日本に来て・仕事を始めて. Đọc 2 câu ví dụ, cho lớp thay thời gian của bản thân: 日本語を勉強して、3か月になります。', 'Câu trả lời 1年になります có trong đề JFT (Đề 26 câu 13). Câu hỏi どのぐらい → chọn đáp án là khoảng thời gian, không phải mốc.'),
 51: ('So sánh ❷ và ❸', 'Bật 01-10, học viên điền. Chốt bảng: hỏi <b>どのぐらい</b> → khoảng thời gian (1年・半年・3か月) ＋になります; hỏi <b>いつ</b> → mốc (去年の9月・先月) ＋（に）来ました. Hỏi ngược: “2か月前に来ました” trả lời cho câu hỏi nào? → いつ.', ''),
 55: ('Thể テ · Bước 1: nhận nhóm', 'Dạy từ thể ます vì học viên đã quen thể này. Nhìn âm ngay trước ます: hàng い → nhóm 1, hàng え → nhóm 2, します・きます → nhóm 3. Đọc to từng ví dụ, hỏi “nhóm mấy?”.', 'Ngoại lệ phải thuộc: みます・おきます・います có âm hàng い nhưng là nhóm 2.'),
 56: ('Thể テ · Bước 2: nhóm 1', 'Bỏ ます, đổi âm cuối theo 4 quy tắc. Dạy theo vần cho dễ nhớ: <b>い・ち・り → って</b>; <b>み・び・に → んで</b>; <b>き → いて, ぎ → いで</b>; <b>し → して</b>. Mỗi quy tắc cho lớp đọc to 2 ví dụ trên slide.', 'Ngoại lệ duy nhất: いきます → いって (không phải いいて).'),
 57: ('Thể テ · Bước 2: nhóm 2, nhóm 3', 'Nhóm 2: ます → て, không đổi gì khác. Nhóm 3: thuộc lòng して・きて; 勉強します → 勉強して.', ''),
 58: ('Thể テ · chia nhanh', 'Anh chỉ từng thẻ, cả lớp đọc to thể テ trước khi bấm. Sau 1 vòng, gọi từng bạn chia 2–3 từ.', 'Hay sai: 脱ぎます → 脱いで (ぎ → いで), 貸します → 貸して, 行きます → 行って.'),
 64: ('Ngữ pháp ❹ · V-ています', '<b>Vて＋います</b> ở bài này dùng để nói việc mình <b>đang làm thường xuyên</b> (nghề nghiệp, việc học), không chỉ hành động đang xảy ra lúc nói. Câu hỏi: 日本では、何をしていますか？ Đọc 4 câu ví dụ, mỗi câu chỉ vào tranh từ vựng tương ứng ở đầu buổi.', ''),
 65: ('Ngữ pháp ❹ · lưu ý khi nói', 'Đọc đoạn hội thoại, rồi chỉ ra: trả lời chung là 働いています, nói rõ hơn là 介護の仕事をしています. Văn nói hay bỏ い: 働いてます, 通ってます — nghe thấy vẫn phải hiểu.', ''),
 66: ('Ngữ pháp ❹ · nhìn tranh nói câu', 'Che câu, cho học viên nhìn tranh tự nói câu với 〜ています, rồi bấm để hiện câu đúng.', ''),
 67: ('Nghe và điền · 形に注目', 'Bật 01-24, học viên điền vào chỗ trống trên giấy, nghe 2 lần. Bấm → hiện đáp án từng chỗ. Chốt: việc đang làm → V-ています; cảm nghĩ → tính từ＋です.', ''),
 76: ('Nghe lại · 慣れましたか？', 'Bật từng người, học viên đoán người nào chưa quen. Bấm hiện câu trả lời. Giảng 3 mức: はい (rồi) · はい、なんとか (cũng tạm) · はい、おかげさまで (nhờ trời, lịch sự) · まだ、ちょっと…… (chưa).', 'Người Nhật không nói hết câu khi trả lời “chưa, không”. Nghe thấy <b>ちょっと……</b> là hiểu câu trả lời là chưa / không — điểm này ra trong phần nghe JFT.'),
 83: ('Nghe lại · công việc, cuộc sống thế nào?', 'Bật lần lượt 6 người (đã nghe ở các câu trước), học viên chọn ア–ク. Bấm hiện đáp án từng người. Có người chọn 2 ý (ví dụ ウ・キ), nhắc học viên nghe hết câu, đừng dừng ở ý đầu.', ''),
 85: ('Bài 1 có trong đề JFT', 'Đọc 2 cột để học viên biết sắp làm gì: từ vựng – hội thoại (đọc chữ Hán, đáp lại câu chào, になります, 勉強になります) và nghe – đọc (sang Nhật bao lâu, quen chưa, bài tự giới thiệu).', '')}

def opts_html(s):
    ks = 'abcd'
    return '<ul class="op2">' + ''.join(f'<li class="{"ok" if ks[i] == s["a"] else ""}">{ks[i]}. {E(o)}</li>' for i, o in enumerate(s['opts'])) + '</ul>'

def build():
    SL = json.load(open('/tmp/ga/b6.json'))
    B = []
    def blk(n, title, body, kind=''):
        B.append(f'<section class="b {kind}"><div class="hd"><span class="sn">{n}</span><span class="tt">{title}</span></div>{body}</section>')
    plan = []
    for s in SL:
        i, t = s['i'], s['t']; n = f'Slide {i}'
        if t == 'cover':
            if i == 1: continue
            blk(n, 'Kết thúc buổi', '<p class="op">Slide chào kết. Nhắc buổi sau học 初級1 第2課 và bài tập về nhà.</p>', 'sec')
        elif t == 'plan':
            plan = s['items']
            blk(n, 'Nội dung buổi học', '<p class="op">Mở đầu (2 phút): nói với lớp hôm nay là buổi đầu tiên của sách 初級1 — sau 5 buổi ôn 入門, giờ bắt đầu học bài mới. Đọc nhanh các phần và thời lượng.</p><ul class="pl">' + ''.join(f'<li>{E(x)}</li>' for x in s['items']) + '</ul>')
        elif t == 'sec':
            blk(n, E(s['txt']) + f' <small>{E(s.get("d", ""))}</small>', f'<p class="op">{SEC.get(s["txt"], "")}</p>', 'sec')
        elif i in OTHER:
            ttl, op, nb = OTHER[i]
            body = f'<div class="sc"><b>Cách dạy:</b> {op}</div>' + (f'<div class="nh"><b>Nhấn mạnh:</b> {nb}</div>' if nb and nb != 'JOB' else '')
            if nb == 'JOB':
                body += ''.join(f'<div class="wi"><div class="wh"><span class="jw">{v["wr"]}</span> <span class="rd">{E(v["r"])}</span> — <b>{E(v["vi"])}</b> · <span class="hv">{E(v.get("hv", ""))}</span></div><div class="we">{JOBX.get(v["w"], "")}</div></div>' for v in V1)
            blk(n, ttl, body)
        elif t == 'vocab':
            items = ''.join(f'<div class="wi"><div class="wh"><span class="jw">{E(w)}</span> <span class="rd">{E(FEEL[w][0])}</span> — <b>{E(FEEL[w][1])}</b></div><div class="we">{FEEL[w][2]}</div></div>' for w in s['w'] if w in FEEL)
            blk(n, 'Từ vựng · nói cảm nghĩ về công việc, cuộc sống', '<div class="sc"><b>Cách dạy:</b> mở slide chỉ thấy tranh → học viên đoán → bấm lần 1 hiện tiếng Nhật (cả lớp đọc to 2 lần) → bấm lần 2 hiện nghĩa. Cuối slide hỏi từng bạn: 仕事はどうですか？ — trả lời bằng 1 từ trong slide.</div>' + items)
        elif t == 'kanji':
            wd, ch = KSEQ[i - 19]
            k = K1.get(wd)
            ce = next((c for c in k['chars'] if c['k'] == ch), None) if k else None
            ex = (k or {}).get('ex') or {}
            info = (f' <span class="hv">{E(ce["hv"])}</span> · On: {E(ce.get("on") or "–")} · Kun: {E(ce.get("kun") or "–")} · nghĩa: {E(ce.get("vi") or "")}' if ce else '')
            blk(n, f'Chữ Hán · <span class="jbig">{E(ch)}</span> <small>trong <span class="jp">{RB(wd)}</span></small>{info}',
                '<p class="op">Thao tác: nét viết tự chạy khi mở slide — học viên viết theo ra giấy (bấm “Chậm” nếu chữ nhiều nét). Sau đó bấm: cách đọc → Hán Việt, On/Kun → cách nhớ → ví dụ.</p>'
                f'<div class="sc"><b>Lời giảng:</b> {KC[i]}</div>'
                + (f'<div class="lg"><p><b>Ví dụ của từ:</b> <span class="jp">{ex["jp"]}</span> — {E(ex.get("vi", ""))}</p></div>' if ce and ex.get('jp') else ''))
        elif t == 'gram' and 'Chữ Hán' in s['h2']:
            blk(n, 'Chữ Hán · đọc câu', '<p class="op">Học viên tự đọc từng câu trong 20 giây, gọi 1 bạn đọc to, rồi bấm để hiện cách đọc. Chữ nào đọc sai thì quay lại slide chữ đó.</p>')
        elif t == 'cloud':
            blk(n, 'Chữ Hán · đám mây chữ', '<p class="op">Trò chơi ôn nhanh: anh chỉ một ô bất kỳ, cả lớp (hoặc bạn được gọi) đọc to; bấm ô để kiểm tra. Bấm “Đảo lại” để chơi vòng 2. Khoảng 3 phút.</p><p>' + ' · '.join(E(w) for w in s.get('w', [])) + '</p>')
        elif t == 'table':
            rows = ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in r) + '</tr>' for r in s['rows'])
            if '❶' in s['h2']:
                body = ('<div class="sc"><b>Cách dạy:</b> đi từng hàng: danh từ, tính từ な bỏ です; tính từ い bỏ です; động từ đổi sang thể từ điển (飲みますか → 飲む？, sẽ học kỹ ở bài sau); câu hỏi bỏ か, lên giọng cuối câu.</div>'
                        '<div class="nh"><b>Nhấn mạnh:</b> 普通体 câu hỏi không có か, chỉ lên giọng: 元気？ 忙しい？</div>')
            else:
                body = ('<div class="sc"><b>Cách dạy:</b> hỏi <b>いつ来ましたか？</b> → trả lời mốc thời gian. Mốc có số (9月・20日・去年の9月) thì có <b>に</b>; từ chỉ thời gian tương đối (先月・去年・先週) thì không có に.</div>'
                        '<div class="nh"><b>Nhấn mạnh:</b> 去年に来ました là sai — học viên hay thêm に theo thói quen.</div>')
            blk(n, E(s['h2']), body + f'<table class="vt">{rows}</table>')
        elif t in ('quiz', 'listen', 'read'):
            src = s.get('src', '')
            if src.startswith('Đề JFT'):
                how = 'Làm như thi thật: học viên tự làm (nghe thì bật audio 1 lần), bình chọn, rồi bấm Đáp án và mở 📄 Dịch · giải thích. Nối lại với phần vừa học trong buổi.'
            elif t == 'listen':
                how = 'Đọc câu hỏi và phương án trước → nghe lần 1, học viên bình chọn → nghe lần 2 → bấm Đáp án → mở 📄 Script, chỉ ra câu chứa đáp án.'
            else:
                how = 'Học viên bấm chọn để bình chọn → anh bấm Đáp án và đọc giải thích.'
            body = f'<p class="op">{how}</p>' + (f'<p class="qq"><b>{E(s["big"])}</b></p>' if s.get('big') else '') + f'<p class="qq">{E(s["q"])}</p>' + opts_html(s)
            body += f'<div class="ls">{s["exh"]}</div>' if (t != 'quiz' and s.get('exh')) else f'<div class="nh">{E(s["ex"])}</div>'
            blk(n, f'{"Đề JFT" if src.startswith("Đề JFT") else "Nghe" if t == "listen" else "Đọc" if t == "read" else "Luyện tập"} · {E(src)}', body, 'qz')
        elif t == 'gram' and 'Tự đánh giá' in s['h2']:
            blk(n, 'Tự đánh giá (Can-do)', '<p class="op">Học viên tự tô sao cho 3 mục tiêu của bài. Ai tô dưới 2 sao mục nào thì ôn lại phần đó trên app (Tài liệu → Ngữ pháp 初級1 Bài 1).</p>')
        else:
            blk(n, E(s.get('h2') or 'Tổng kết').replace('\n', ' '), '<p class="op">Chốt lại kiến thức đã học (cột “Đã học”) và giao bài tập về nhà. Nhắc: chia thể テ là nền tảng cho cả sách 初級1, phải thuộc trước buổi sau.</p>')
    intro = ('<h1>Giáo án · Lớp cơ bản · Buổi 6</h1><div class="sub">いろどり 初級1 第1課 · レストランで働いています · Anh Trọng Dạy JFT</div>'
             f'<div class="intro"><b>Slide:</b> app → Tài liệu → Theo buổi học → Lớp cơ bản · Buổi 6 (file Buoi06_Shokyu1_Bai01.html, {len(SL)} slide). Giáo án đi theo đúng số slide.<br>'
             '<b>Thời lượng 90 phút:</b> ' + ' · '.join(E(x).replace('\n', ' ') for x in plan) + '<br>'
             '<b>Phím tắt trên slide:</b> → / Space: hiện từng phần · Enter: đáp án · A: hiện hết · P: bút · T: gõ chữ · M: memo · F: cỡ chữ · <b>G: thanh xem nhanh các slide</b>.<br>'
             '<b>Cách đọc giáo án:</b> khung xanh lá là phần anh nói với lớp; khung vàng “Nhấn mạnh” là chỗ học viên hay sai; khung xám là nội dung có sẵn trên slide.<br>'
             '<b>Nguồn:</b> từ vựng, chữ Hán, câu ví dụ, audio theo いろどり 初級1 và 文法ノート いろどり (Quỹ Giao lưu Quốc tế Nhật Bản); lời giảng, nhấn mạnh, cách dạy là tự soạn; câu đề JFT lấy từ bộ đề trong app.</div>')
    out = '/tmp/ga/GiaoAn_LopCoBan_Buoi06.html'
    open(out, 'w').write('<!doctype html><html><head><meta charset="utf-8">' + FONT + CSS + '</head><body>' + intro + ''.join(B) + '</body></html>')
    print(out, len(B), 'khối')

build()
