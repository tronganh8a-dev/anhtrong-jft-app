# "Đề mới 1" (jft-n1) — nhóm "Đề cập nhật" — từ video "Đề 1.mp4" (thư mục "Đề test mới tháng 1") anh gửi 25/12/2026.
# 50 câu: 20 từ vựng · 10 hội thoại · 10 nghe · 10 đọc. Đáp án theo khoanh đỏ trong video, đã soát lại từng câu với audio/bài đọc.
# Script nghe = nhận dạng giọng nói (Whisper turbo), đã đối chiếu. Tranh cắt từ khung hình video, bài đọc dựng lại bằng make_n1.js.
# Cần /tmp/n1/out/{img,au}. Chạy: python3 src/jft/youtube/build_n1.py → python3 src/build_data.py
import json, html, shutil, os, sys, re
REPO = '/home/claude/anhtrong-jft-app/'
sys.path.insert(0, REPO + 'src/jft')
from furi import furi
IMG = 'app/media/jft/img/'; AU = 'app/media/jft/au/'
for d, dst in (('img', IMG), ('au', AU)):
    if os.path.isdir('/tmp/n1/out/' + d):
        for f in os.listdir('/tmp/n1/out/' + d): shutil.copy(f'/tmp/n1/out/{d}/{f}', REPO + 'public/' + dst + f)

R_ = lambda w, r: f'<ruby>{w}<rt>{r}</rt></ruby>'
FIXES = [   # furigana tự sinh đọc sai ở vài chỗ
    ('の' + R_('方', 'ほう'), 'の' + R_('方', 'かた')),
    (R_('小島町', 'おじまちょう'), R_('小島町', 'こじまちょう')),
    (R_('通常', 'つうじょう') + R_('通', 'とお'), R_('通常', 'つうじょう') + R_('通', 'どお')),
    (R_('今日', 'きょう') + R_('中', 'ちゅう'), R_('今日', 'きょう') + R_('中', 'じゅう')),
    (R_('間', 'ま') + 'を', R_('間', 'あいだ') + 'を'),
    (R_('材料（えび）', 'ざいりょう'), R_('材料', 'ざいりょう') + '（えび）'),
]
def J(t, fu=True):
    s = furi(html.escape(t)) if fu else html.escape(t)
    for a, b in FIXES: s = s.replace(a, b)
    return s.replace('\n', '<br>')
def EX(ans, dich, gt, script=None, fu=True):
    vi = bool(re.search(r'[A-Za-zÀ-ỹ]', ans))
    s = '<div class="ans">Đáp án đúng: ' + (f'<span>{html.escape(ans)}</span>' if vi else f'<span class="jp">{J(ans, fu)}</span>') + '</div>'
    if script: s += f'<span class="lb">SCRIPT</span><div class="jp">{J(script)}</div>'
    return s + f'<span class="lb">DỊCH</span><div>{J(dich, False)}</div><span class="lb">GIẢI THÍCH</span><div>{J(gt, False)}</div>'
def Q(s, t, o, a, ex, imgs=(), au=None, oimg=None, fu_opt=True):
    oo = [{'t': J(x, fu_opt) if x else ''} for x in o]
    if oimg:
        for d, im in zip(oo, oimg): d['img'] = IMG + im
    return dict(s=s, ins='', gset=None, gimg=None, gau=None, t=t, imgs=[IMG + i for i in imgs],
                img=None, au=au, o=oo, a=[a - 1], ex=ex)

V = '文字と語彙'; K = '会話と表現'; L = '聴解'; R = '読解'
PIC = '絵を見て、正しいことばを選んでください。'
qs = []
def v(t, o, a, dich, gt, img=None, fu_opt=True, raw=None):
    qs.append(Q(V, raw or J(t), o, a, EX(o[a-1], dich, gt, fu=fu_opt), [img] if img else [], fu_opt=fu_opt))
def yomi(before, word, after, o, a, dich, gt):   # đọc chữ Hán: không cho furigana ở từ được hỏi
    q = J(before) + '<u>' + word + '</u>' + J(after)
    qs.append(Q(V, q, o, a, EX(o[a-1], dich, gt), fu_opt=False))

# ---------- 文字と語彙 ----------
v(PIC, ['健康診断', '日本語教室', '交流イベント'], 1,
  'Tranh: bác sĩ đang hỏi khám, y tá đo chiều cao → khám sức khoẻ.',
  '健康診断 (KIỆN KHANG CHẨN ĐOÁN) けんこうしんだん = khám sức khoẻ. 日本語教室 (にほんごきょうしつ) = lớp tiếng Nhật, 交流イベント (GIAO LƯU) こうりゅう = sự kiện giao lưu.', 'n1_v1.jpg')
v(PIC, ['うみ', 'もり', 'さばく'], 3,
  'Tranh: cồn cát, chỉ có vài bụi cây → sa mạc.',
  'さばく (砂漠 – SA MẠC) = sa mạc. うみ (海 – HẢI) = biển, もり (森 – SÂM) = rừng.', 'n1_v2.jpg')
v(PIC, ['まく', 'むく', 'いれる'], 2,
  'Tranh: hai tay đang bóc vỏ chuối → bóc, gọt.',
  'むく = bóc, gọt vỏ (バナナの皮をむく). まく (巻く) = cuộn, quấn; いれる (入れる) = cho vào.', 'n1_v3.jpg')
v(PIC, ['からい', 'あまい', 'すっぱい'], 2,
  'Tranh: cô gái nghĩ tới miếng bánh kem và liếm môi → ngọt.',
  'あまい (甘い – CAM) = ngọt. からい (辛い – TÂN) = cay, すっぱい = chua. Thêm: にがい = đắng, しょっぱい = mặn.', 'n1_v4.jpg')
v(PIC, ['ストーブ', 'ドライヤー', 'アイロン'], 3,
  'Tranh: chiếc bàn là đang phun hơi nước → bàn là.',
  'アイロン = bàn là (アイロンをかける = là quần áo). ストーブ = lò sưởi, ドライヤー = máy sấy tóc.', 'n1_v5.jpg')
v('外にいるときに大きな地震が（　　）どうすればいいですか。', ['来たら', '行ったら', 'できたら'], 1,
  'Khi đang ở ngoài mà có động đất lớn thì nên làm thế nào?',
  '地震 (ĐỊA CHẤN) じしん đi với động từ 来る / 起きる: 地震が来たら = nếu động đất xảy đến. 〜たら = nếu, khi ~. 行ったら (đi), できたら (làm được, hoàn thành) không đi với 地震.')
v('（ウォノソボは）お茶の畑がたくさんあって、（　　）。', ['かいものしています', 'のんびりしています', 'べんきょうしています'], 2,
  '(Wonosobo) có nhiều đồi chè, yên bình thư thả.',
  'のんびりしています = thong thả, yên bình (nói về nơi chốn, cách sống). お茶の畑 (TRÀ – ĐIỀN) はたけ = nương chè. かいもの = mua sắm, べんきょう = học.')
v('今日は自転車で来たので、（　　）んです。', ['たべられない', 'のめない', 'はなせない'], 2,
  'Hôm nay tôi đi xe đạp đến nên không uống được (rượu).',
  'Ở Nhật đi xe đạp sau khi uống rượu cũng bị phạt, nên「自転車で来たので、のめないんです」= không uống được. のめる là thể khả năng của 飲む (ẨM). 〜んです dùng để giải thích lý do.')
v('（自転車は）あっちの駐輪場に（　　）されたかもしれません。', ['買い物', '散歩', '移動'], 3,
  '(Xe đạp) có lẽ đã bị chuyển sang bãi để xe đằng kia.',
  '移動する (DI ĐỘNG) いどう = di chuyển; 移動された = bị chuyển đi (thể bị động). 駐輪場 (TRÚ LUÂN TRƯỜNG) ちゅうりんじょう = bãi để xe đạp. 〜かもしれません = có lẽ.')
v('このお刺身、明日まで（　　）？', ['もちますか', 'つかいますか', 'のみますか'], 1,
  'Món sashimi này để đến mai có được không?',
  'もつ (持つ – TRÌ) ngoài nghĩa "cầm" còn có nghĩa "để được, giữ được (không hỏng)": 明日までもちますか. お刺身 (THÍCH THÂN) おさしみ.', fu_opt=False)
yomi('この近所に', '郵便局', 'がありますか。', ['ゆうべんきょく', 'ゆびんきょく', 'ゆうびんきょく'], 3,
  'Gần đây có bưu điện không?',
  '郵便局 (BƯU TIỆN CỤC) ゆうびんきょく = bưu điện. Chú ý âm dài ゆう và âm びん.')
yomi('お祝いには、', '時計', 'がいいと思います。', ['とけい', 'とっけい', 'とけ'], 1,
  'Tôi nghĩ quà mừng thì đồng hồ là được.',
  '時計 (THỜI KẾ) đọc là とけい (cách đọc đặc biệt). お祝い (CHÚC) おいわい = quà mừng, việc chúc mừng.')
yomi('日本で、好きな', '歌手', 'がいますか。', ['かしゆ', 'かしゅ', 'うたしゅ'], 2,
  'Ở Nhật, bạn có ca sĩ nào yêu thích không?',
  '歌手 (CA THỦ) かしゅ = ca sĩ. しゅ là âm ghép, ゅ viết nhỏ. 歌 đứng một mình đọc うた, trong 歌手 đọc か.')
yomi('この店は、', '女性', 'にも男性にも人気があります。', ['じょせい', 'おんな', 'じょうせい'], 1,
  'Quán này được cả nữ lẫn nam yêu thích.',
  '女性 (NỮ TÍNH) じょせい = phụ nữ, đi cặp với 男性 (NAM TÍNH) だんせい. じょ không kéo dài.')
yomi('この料理、', '豚肉', 'が入っていますか？', ['ぶたにく', 'ぷたにく', 'ぎゅうにく'], 1,
  'Món này có thịt lợn không?',
  '豚肉 (ĐỒN NHỤC) ぶたにく = thịt lợn. 牛肉 (NGƯU NHỤC) ぎゅうにく = thịt bò, 鶏肉 (KÊ NHỤC) とりにく = thịt gà.')
v('割れたコップは、紙に包んで、「（　　）」と書いてください。', ['温度', '危険', '種類'], 2,
  'Cốc vỡ thì gói vào giấy rồi ghi chữ "Nguy hiểm".',
  '危険 (NGUY HIỂM) きけん = nguy hiểm. 温度 (ÔN ĐỘ) おんど = nhiệt độ, 種類 (CHỦNG LOẠI) しゅるい = loại. 割れる = vỡ, 包む (BAO) つつむ = gói.', fu_opt=False)
v('私の名前は「花」という（　　）です。', ['意味', '経験', '観光地'], 1,
  'Tên tôi có nghĩa là "hoa".',
  '〜という意味 (Ý VỊ) いみ = có nghĩa là ~. 経験 (KINH NGHIỆM) けいけん, 観光地 (QUAN QUANG ĐỊA) かんこうち = điểm du lịch.', fu_opt=False)
v('このお菓子は（　　）で揚げて作ります。', ['塩', '油', '量'], 2,
  'Loại bánh này làm bằng cách chiên trong dầu.',
  '油 (DU) あぶら = dầu ăn; 油で揚げる (DƯƠNG) あげる = chiên ngập dầu. 塩 (DIÊM) しお = muối, 量 (LƯỢNG) りょう = lượng.', fu_opt=False)
v('（　　）な本を図書館で借りました。', ['料金', '道具', '必要'], 3,
  'Tôi đã mượn ở thư viện cuốn sách cần thiết.',
  '必要な (TẤT YẾU) ひつよう = cần thiết, là tính từ な. 料金 (LIỆU KIM) りょうきん = phí, 道具 (ĐẠO CỤ) どうぐ = dụng cụ đều là danh từ, không đi với な.', fu_opt=False)
v('お酒は、あそこで（　　）いますよ。', ['売って', '買って', '使って'], 1,
  'Rượu thì đằng kia có bán đấy.',
  '売る (MẠI) うる = bán; 売っています = đang bán, có bán. 買う (MÃI) かう = mua, 使う (SỬ) つかう = dùng.', fu_opt=False)

# ---------- 会話と表現 ----------
def k(script, o, a, dich, gt):
    qs.append(Q(K, J(script), o, a, EX(o[a-1], dich, gt)))
k('A：このトマト、何も（　　）、そのまま食べて。\nB：はい。……あ、甘くておいしい！', ['かけないし', 'かけないで', 'かけません', 'かけて'], 2,
  'A: Quả cà chua này đừng rưới gì cả, cứ ăn luôn đi. / B: Vâng. … A, ngọt và ngon!',
  'Vないで = không làm ~ mà (làm việc khác). 何も + thể phủ định: 何もかけないで = không rưới gì. そのまま = để nguyên.')
k('A：あ、それから、道を（　　）、リスを見ました。\nB：そうなんですか。自然が豊かなんですね。', ['歩くつもりです', '歩いていました', '歩いているとき', '歩こう'], 3,
  'A: À, còn nữa, lúc đang đi trên đường tôi thấy con sóc. / B: Thế à. Thiên nhiên phong phú nhỉ.',
  'Vているとき = trong lúc đang ~. Vế sau là việc xảy ra trong lúc đó (リスを見ました). 道を歩く: trợ từ を chỉ nơi đi qua. 豊か (PHONG) ゆたか = phong phú.')
k('A：焼き鳥も買いますか？塩とたれ、（　　）？\nB：塩のほうがいいです。\nA：じゃあ、塩にしましょう。', ['どうですか', 'どうなりますか', 'どうするんですか', 'どっちがいいですか'], 4,
  'A: Mua cả gà xiên nướng chứ? Muối với nước sốt, cái nào hơn? / B: Vị muối hơn. / A: Vậy chọn muối nhé.',
  'AとB、どっちがいいですか = A và B, cái nào hơn? Câu trả lời「塩のほうがいいです」cho biết đây là câu hỏi so sánh. 〜にしましょう = mình chọn ~ nhé.')
k('A：肉が（　　）よ。食べてください。\nB：いただきます。\nA：次は何を焼きますか？', ['やきました', 'やけました', 'やきます', 'やいてみる'], 2,
  'A: Thịt chín rồi đấy. Ăn đi. / B: Mời mọi người, tôi ăn đây. / A: Tiếp theo nướng gì?',
  '焼ける (THIÊU) やける là tự động từ: 肉が焼けました = thịt đã chín. 焼く là tha động từ: 肉を焼きます. Có が → dùng tự động từ.')
k('A：あれ？ダイエットしてるの？\nB：はい、健康のために、（　　）ようにしています。', ['たべた', 'たべすぎない', 'たべる', 'たべます'], 2,
  'A: Ơ, đang ăn kiêng à? / B: Vâng, để giữ sức khoẻ, tôi cố không ăn quá nhiều.',
  'Vる／Vないようにしています = cố gắng (làm / không làm) ~ thành thói quen. Đang ăn kiêng → 食べすぎない (không ăn quá). 〜すぎる = quá mức.')
k('A：佐藤さん、来るでしょうか？\nB：忙しいと言っていましたから、来ないと（　　）よ。', ['おもいます', 'おもいません', 'いいます', 'いいません'], 1,
  'A: Anh Sato có đến không nhỉ? / B: Anh ấy bảo bận nên tôi nghĩ là không đến đâu.',
  '来ないと思います = tôi nghĩ là (anh ấy) không đến. 〜と思う dùng để nói phỏng đoán của mình; phủ định đặt ở trước と.')
k('A：私の国では、トイレが（　　）ように、紙はごみ箱に捨てます。\nB：へー、そうなの？でも、それじゃあ臭くない？', ['つまった', 'つまります', 'つまって', 'つまらない'], 4,
  'A: Ở nước tôi, để bồn cầu không bị tắc thì giấy bỏ vào thùng rác. / B: Ồ vậy à? Nhưng thế chẳng phải hôi sao?',
  'Vないように = để không ~. つまる = tắc → つまらないように. 臭い (XÚ) くさい = hôi. 捨てる (XẢ) すてる = vứt.')
k('A：だめ。電車に乗るときは、ちゃんと列に（　　）。\nB：えー、そうなの！？', ['並びません', '並ばなきゃ', '並んでいます', '並んでいました'], 2,
  'A: Không được. Khi lên tàu phải xếp hàng đàng hoàng. / B: Ơ, thế á!?',
  'Vなきゃ là cách nói thân mật của Vなければならない = phải ~. 列に並ぶ (LIỆT – TỊNH) れつにならぶ = xếp hàng. Câu「だめ」đứng trước cho thấy đang nhắc nhở.')
k('A：それと、返却は、市内の図書館（　　）、どこに（　　）いいです。\nB：わかりました。ありがとうございます。', ['は・返したら', 'では・返すほうが', 'には・返して', 'なら・返しても'], 4,
  'A: Còn việc trả sách thì miễn là thư viện trong thành phố, trả ở đâu cũng được. / B: Tôi hiểu rồi. Cảm ơn.',
  'Nなら = nếu là N. どこにVてもいい = V ở đâu cũng được. 返却 (PHẢN KHƯỚC) へんきゃく = việc trả lại.')
k('A：あと、ほかにも、外国の方の（　　）、いろいろなサービスがあります。説明しましょうか？\nB：え、そうですか。じゃあ、お願いします。', ['からで', 'それで', 'なのに', 'ために'], 4,
  'A: Ngoài ra còn có nhiều dịch vụ dành cho người nước ngoài. Tôi giải thích nhé? / B: Ồ vậy ạ. Vậy nhờ anh/chị.',
  'Nのために = vì N, dành cho N. 外国の方 là cách nói lịch sự của 外国人.')

# ---------- 聴解 ----------
def l(n, q, vi, o, a, ans, script, dich, gt, oimg=None, imgs=()):
    t = f'<span class="jp">{J(q)}</span><br><span class="vi-q">{html.escape(vi)}</span>'
    qs.append(Q(L, t, o, a, EX(ans, dich, gt, script), imgs, au=AU + f'n1_L{n:02d}.mp3', oimg=oimg))
l(1, 'お祝いを言っています。何のお祝いですか。', 'Đang chúc mừng. Chúc mừng việc gì?',
  ['誕生日', '結婚／結婚する', '出産／子どもが生まれる', '合格／合格する'], 2, '結婚',
  'A：ご結婚おめでとうございます。\nB：ああ、ありがとう。\nA：これ、私たちからのプレゼントです。\nB：ありがとう。うれしい。\nA：相手はどんな人ですか。\nB：うーんと、まあ、普通の人。\nA：かっこいいですか。\nB：全然。でも、すごく面白い人。\nA：いいなあ。お幸せに。',
  'A: Chúc mừng anh/chị kết hôn. / B: A, cảm ơn. / A: Đây là quà của chúng tôi. / B: Cảm ơn, vui quá. / A: Người ấy là người thế nào? / B: Ừm, người bình thường thôi. / A: Có đẹp trai không? / B: Không hề. Nhưng rất vui tính. / A: Thích thế. Chúc hạnh phúc.',
  'Câu đầu đã có đáp án: ご結婚おめでとうございます. お幸せに = chúc hạnh phúc (nói với người mới cưới). 出産 (XUẤT SẢN) しゅっさん, 合格 (HỢP CÁCH) ごうかく.',
  oimg=[f'n1_l1_{i}.jpg' for i in range(1, 5)])
l(2, 'ローさんの家はどこですか。地図のa～dから選びましょう。', 'Nhà anh/chị Lo ở đâu? Chọn từ a–d trên bản đồ.',
  ['a', 'b', 'c', 'd'], 2, 'b',
  'A：ローさん、今帰る？\nロー：はい。\nA：家はどの辺？\nロー：小島町です。小島高校の近くです。\nA：じゃあ、車で家まで送るよ。\nロー：あー、すみません。ありがとうございます。\nA：もうすぐ小島高校だけど。\nロー：次の信号を左に曲がってください。\nA：信号を左ね。\nロー：この先に白くて大きな家があります。その角を右に入ってください。\nA：OK。\nロー：あ、ここでいいです。\nA：え、ここ？\nロー：はい、ここで。今日はありがとうございました。\nA：じゃあ、お疲れ様。おやすみ。\nロー：おやすみなさい。失礼します。',
  'A: Lo, giờ về à? / Lo: Vâng. / A: Nhà ở khoảng nào? / Lo: Phường Kojima, gần trường cấp ba Kojima. / A: Vậy tôi lái xe đưa về nhà. / Lo: A, ngại quá, cảm ơn. / A: Sắp đến trường Kojima rồi. / Lo: Đến đèn giao thông tiếp theo thì rẽ trái. / A: Rẽ trái ở đèn nhé. / Lo: Phía trước có ngôi nhà trắng to, rẽ phải vào góc đó. / A: OK. / Lo: Đến đây là được rồi. / A: Ở đây á? / Lo: Vâng. Hôm nay cảm ơn anh/chị. / A: Vất vả rồi, ngủ ngon. / Lo: Chúc ngủ ngon, tôi xin phép.',
  'Xe đi từ dưới lên: rẽ TRÁI ở đèn giao thông đầu tiên, đến ngôi nhà trắng thì rẽ PHẢI → vị trí b. 信号 (TÍN HIỆU) しんごう = đèn giao thông, 角 (GIÁC) かど = góc phố.',
  imgs=['n1_l2.jpg'])
l(3, '将来なりたい姿はどれですか。ア～エから選びましょう。', 'Hình ảnh mà người này muốn trở thành trong tương lai là cái nào?',
  ['ア', 'イ', 'ウ', 'エ'], 1, 'ア – thợ làm sushi',
  '私はお寿司屋さんで調理を手伝う仕事をしています。将来はもっと技術を覚えて、寿司の職人になりたいです。職人になったら、できればずっと日本で暮らしたいです。日本に住むためにもっと日本語を頑張ろうと思います。寿司職人になって、日本で結婚して、家族を作りたいです。でもカンボジアにもお金を送ります。両親に家を建ててあげるつもりです。',
  'Tôi đang làm công việc phụ bếp ở quán sushi. Sau này tôi muốn học thêm tay nghề và trở thành thợ làm sushi. Khi thành thợ, nếu được tôi muốn sống ở Nhật lâu dài. Để sống ở Nhật, tôi định cố gắng học tiếng Nhật hơn nữa. Tôi muốn thành thợ sushi, kết hôn ở Nhật và lập gia đình. Nhưng tôi cũng sẽ gửi tiền về Campuchia. Tôi định xây nhà cho bố mẹ.',
  '寿司の職人になりたい → hình ア (người đang nắm sushi). 職人 (CHỨC NHÂN) しょくにん = thợ lành nghề, 技術 (KĨ THUẬT) ぎじゅつ, 建てる (KIẾN) たてる = xây.',
  oimg=[f'n1_l3_{i}.jpg' for i in range(1, 5)])
l(4, 'どんなイベントのお知らせですか。a～fから選びましょう。', 'Thông báo về sự kiện gì?',
  ['コンサート', '花火大会', '野菜の販売会', 'カラオケ大会', 'ブラスバンドの演奏', '踊りの練習'], 1, 'コンサート',
  '桜市民センターからお知らせします。7月14日日曜日、桜市民センターの光ホールにおいて、ピアノの夕べ 山田恵美ふるさとコンサートが開催されます。入場券は市役所及び桜市民センターで販売中です。皆様のご来場をお待ちしています。',
  'Trung tâm thị dân Sakura xin thông báo. Chủ nhật ngày 14 tháng 7, tại hội trường Hikari của trung tâm sẽ tổ chức "Đêm piano – buổi hoà nhạc quê hương của Yamada Emi". Vé đang được bán tại toà thị chính và trung tâm. Rất mong được đón tiếp quý vị.',
  'Từ khoá: ピアノの夕べ, コンサート → a. 開催 (KHAI THÔI) かいさい = tổ chức, 入場券 (NHẬP TRƯỜNG KHOÁN) にゅうじょうけん = vé vào cửa, 来場 (LAI TRƯỜNG) らいじょう = đến dự.',
  oimg=[f'n1_l4_{i}.jpg' for i in range(1, 7)])
l(5, 'ラビさんは、日本で暮らすために大切なことは何だと言っていますか。', 'Theo lời khuyên trong bài, điều quan trọng để sống ở Nhật là gì?',
  ['日本語の勉強', '仕事をすること', '日本の文化を知ること'], 1, '日本語の勉強',
  'A：どうしたらいいですか。\nB：そうだなあ。日本で暮らすために、やっぱり大切なのは日本語だね。今も日本語の勉強を続けてる？\nA：えっと、今は忙しくてあまり勉強していません。\nB：最初はとにかく日本語の勉強を頑張るといいよ。日本語ができるようになると、日本の生活は本当に全然違うから。ストレスがすごく少なくなるよ。\nA：わかりました。また日本語の勉強を頑張ります。\nB：あと、仕事以外の人と話すのも大切だよ。趣味を始めたり、国際交流のイベントに行ったりして、いろいろな人と知り合って話すと、生活も楽しくなるし、日本語も上手になるよ。\nA：そうですか。いろいろ考えてみます。',
  'A: Tôi nên làm thế nào? / B: Để xem. Để sống ở Nhật thì quan trọng vẫn là tiếng Nhật. Giờ còn học không? / A: Dạo này bận nên không học mấy. / B: Ban đầu cứ cố học tiếng Nhật đã. Biết tiếng rồi thì cuộc sống ở Nhật khác hẳn, đỡ căng thẳng nhiều. / A: Vâng, tôi sẽ cố học lại. / B: Nói chuyện với người ngoài công việc cũng quan trọng. Bắt đầu một sở thích, đi sự kiện giao lưu quốc tế, quen và nói chuyện với nhiều người thì cuộc sống vui hơn, tiếng Nhật cũng giỏi lên. / A: Vậy ạ. Tôi sẽ suy nghĩ.',
  'やっぱり大切なのは日本語だね → ý chính là học tiếng Nhật. Văn hoá không được nhắc tới. 暮らす (MỘ) くらす = sinh sống.')
l(6, 'どんなことがありましたか。a～dから選びましょう。', 'Đã xảy ra chuyện gì?',
  ['a', 'b', 'c', 'd'], 2, 'b – bị mất xe đạp',
  'A：あの、すみません。\nB：どうしましたか。\nA：自転車を盗まれました。\nB：どこに止めましたか。\nA：ここです。ここに自転車を止めたんですけど、ないんです。\nB：あー、お客さん、ここは止めちゃだめなんですよ。あっちの駐輪場に移動されたかもしれません。行って探してみてください。\nA：わかりました。',
  'A: Xin lỗi ạ. / B: Có chuyện gì vậy? / A: Tôi bị mất trộm xe đạp. / B: Anh/chị để ở đâu? / A: Ở đây. Tôi để xe ở đây mà giờ không thấy. / B: A, chỗ này không được để đâu. Có lẽ xe bị chuyển sang bãi đằng kia, anh/chị qua tìm thử. / A: Vâng.',
  '自転車を盗まれました → hình b (trước trung tâm mua sắm, mất xe đạp). 盗まれる (ĐẠO) ぬすまれる = bị lấy trộm. 止めちゃだめ = 止めてはだめ: không được đỗ.',
  oimg=[f'n1_l6_{i}.jpg' for i in range(1, 5)])
l(7, '何についてのアナウンスですか。', 'Thông báo phát thanh về việc gì?',
  ['落とし物', 'イベントの案内', '人の呼び出し', '営業時間'], 4, '営業時間',
  'お客様に営業時間の変更についてご案内いたします。ただいま冬のセール開催中につき、営業時間を30分延長して、夜9時まで営業しております。ごゆっくりお買い物をお楽しみください。なお、レストラン街は通常通り、夜11時まで営業しております。',
  'Xin thông báo tới quý khách về việc thay đổi giờ mở cửa. Hiện đang có đợt giảm giá mùa đông nên chúng tôi kéo dài giờ mở cửa thêm 30 phút, đến 9 giờ tối. Mời quý khách thong thả mua sắm. Riêng khu nhà hàng vẫn mở đến 11 giờ tối như thường lệ.',
  'Ngay câu đầu: 営業時間の変更について → d. 営業時間 (DOANH NGHIỆP THỜI GIAN) えいぎょうじかん = giờ mở cửa, 延長 (DIÊN TRƯỜNG) えんちょう = kéo dài, 通常通り = như thường lệ.')
l(8, '何について質問していますか。', 'Người này đang hỏi về điều gì?',
  ['材料（えび）', '材料（卵）', '消費期限'], 3, '消費期限',
  'A：すみません、このお刺身、明日まで持ちますか。\nB：あ、お刺身は今日中に食べてください。\nA：そうですか。明日はだめですか。\nB：ちょっと無理ですね。',
  'A: Xin hỏi, sashimi này để đến mai được không? / B: À, sashimi thì ăn trong hôm nay nhé. / A: Vậy ạ. Để mai không được à? / B: Hơi khó đấy.',
  '明日まで持ちますか = để đến mai được không → hỏi hạn sử dụng. 消費期限 (TIÊU PHÍ KÌ HẠN) しょうひきげん = hạn sử dụng (quá hạn không nên ăn), 材料 (TÀI LIỆU) ざいりょう = nguyên liệu, 卵 (NOÃN) たまご.')
l(9, 'マルコさんは、何を持って行きますか。', 'Anh Marco sẽ mang gì đi?',
  ['ビール・ワイン・お茶', 'リンゴ・バナナ・お菓子', 'ジュース・日本酒・焼酎'], 1, 'ビール・ワイン・お茶',
  'A：じゃあ、マルコさんは飲み物をお願いします。\nマルコ：いいですよ。ビールとワインでいいですか。\nB：あの、すみません、私はお酒がだめですから。\nマルコ：あ、じゃあ、お茶も買っていきますね。\nB：ありがとうございます。',
  'A: Vậy Marco lo đồ uống nhé. / Marco: Được. Bia và rượu vang được không? / B: Xin lỗi, tôi không uống được rượu. / Marco: A, vậy tôi mua thêm trà. / B: Cảm ơn.',
  'Cộng cả hai lượt nói: ビールとワイン + お茶も → a. Trợ từ も cho biết mua THÊM, không phải đổi. 焼酎 (THIÊU TRỬU) しょうちゅう = rượu shochu.')
l(10, '何の薬ですか。a～dから選びましょう。', 'Đây là thuốc gì?',
  ['熱を下げる', 'せきを抑える', '痛み止め', 'くしゃみ、鼻水を抑える'], 1, '熱を下げる',
  'A：こちらは解熱剤です。熱を下げるお薬です。熱が高くてつらい時、飲んでください。38度5分以上ですね。\nB：わかりました。\nA：薬を飲むときは、6時間ぐらい間を空けてください。',
  'A: Đây là thuốc hạ sốt, thuốc làm giảm nhiệt độ. Khi sốt cao, khó chịu thì uống, tức là từ 38,5 độ trở lên. / B: Tôi hiểu rồi. / A: Khi uống thuốc, hãy cách nhau khoảng 6 tiếng.',
  '解熱剤 (GIẢI NHIỆT TỄ) げねつざい = thuốc hạ sốt. 熱を下げる (NHIỆT – HẠ) = hạ sốt. 痛み止め = thuốc giảm đau. 間を空ける = để cách một khoảng thời gian.',
  oimg=[f'n1_l10_{i}.jpg' for i in range(1, 5)])

# ---------- 読解 ----------
def r(q, o, a, img, dich, gt):
    qs.append(Q(R, J(q), o, a, EX(o[a-1], dich, gt), [img]))
D1 = 'Sáng nay lúc 7:20 có động đất lớn. Bây giờ tôi đang ở trước ga. Lúc động đất, tôi ở trong nhà vệ sinh của ga, sợ quá không cử động được. Khi hết rung tôi mới ra ngoài. Đồng hồ ở cửa soát vé chỉ 7:20 và đứng im. Tàu không chạy. Mọi người xung quanh đều có vẻ lo lắng. Toà nhà cũ ở ga bị đổ. Những toà không đổ thì cũng vỡ kính, tường nứt. Nhìn vào trong thấy nhiều đồ bị hỏng, nguy hiểm nên không vào được. Giờ nhân viên ga đang gọi mọi người tập trung ở quảng trường.'
r('（1）地震があったとき、何をしましたか。', ['駅のかいさつにいて、こわくなかった。', '駅のトイレの中で、動けなかった。', '外に出て、駅の前に行った。'], 2, 'n1_r1.jpg', D1,
  'Câu trong bài: 地震があったとき、駅のトイレにいました。こわくて、動くことができなかった → b. 動くことができない = 動けない. Ra ngoài là việc làm SAU khi hết rung (地震がおさまった後).')
r('（2）駅前はどうなっていますか。', ['広場にビルがたおれて危ないので、入れない', 'ビルの中のいろいろなものはこわれている', 'ビルはたおれていないですが、ガラスが割れている'], 2, 'n1_r1.jpg', D1,
  'ビルの中を見ると、いろいろなものがこわれています → b. Quảng trường (広場) là chỗ mọi người tập trung, không bị nhà đổ vào; và có toà nhà cũ ĐÃ đổ nên c sai. かべ = tường, ひび = vết nứt.')
D3 = 'Chủ nhật tuần trước có tiệc ở trung tâm quốc tế khu vực. Buổi sáng có sân khấu ca múa các nước, sau đó có góc dạy khách múa. Ở quảng trường ngoài trời có bán món ăn, phụ kiện, quần áo… của nhiều nước. Buổi chiều có cuộc thi hùng biện với nhiều chủ đề, rất thú vị. Người nước ngoài đều nói bằng tiếng Nhật. Bạn tôi là Kumara, người Indonesia, đã kể về trải nghiệm thú vị ở Nhật. Nói xong, bạn ấy bảo: "Lần đầu tiên nhưng nói trôi chảy hơn mình nghĩ, mọi người lại cười nên mừng quá".'
r('（3）こくさいパーティーに行った人は、何ができましたか。', ['アクセサリーを作ること。', 'ステージで歌うこと。', '食べ物を買うこと。'], 3, 'n1_r3.jpg', D3,
  '外の広場では、いろいろな国の料理や、アクセサリー、服などが売られていました → mua được đồ ăn. Phụ kiện được BÁN chứ không phải tự làm; khách được dạy múa, không được hát trên sân khấu.')
r('（4）クマラさんはスピーチ大会に参加して、どう思いましたか。', ['けいけんがなかったけど、うまくいってよかった。', 'いろいろなスピーチがあって、おもしろかった。', '自分のスピーチがわらわれて、かなしかった。'], 1, 'n1_r3.jpg', D3,
  '「はじめてだったけれど、思ったよりうまく話せた」 → a. はじめて = chưa có kinh nghiệm (けいけん). Ý b là cảm nhận của người viết, không phải của Kumara. Mọi người cười khiến bạn ấy vui chứ không buồn.')
D5 = 'Bản hướng dẫn thuốc: ① Kosen (kháng khuẩn, chống viêm): tối 2 viên, ngày 1 lần sau bữa tối. ② Sekinakunaru (giảm ho, long đờm): sáng – trưa – tối mỗi lần 1 viên, sau ăn; dễ buồn ngủ nên tránh lái xe. ③ Ittonoe (bảo vệ dạ dày): sáng và tối, mỗi lần 1 viên. ④ Hirogekku (giãn phế quản, chống hen): 1 viên trước khi ngủ. Tất cả cấp cho 5 ngày.'
r('（5）朝はどの薬を飲みますか。', ['セキナクナール、ヒロゲック', 'コーセン、セキナクナール', 'セキナクナール、イトトノエ'], 3, 'n1_r5.jpg', D5,
  'Nhìn cột 朝: chỉ có số ở dòng セキナクナール và イトトノエ. コーセン chỉ uống buổi tối (夕), ヒロゲック uống trước khi ngủ (寝前). 昼 (TRÚ) ひる, 夕 (TỊCH) ゆう.')
r('（6）イトトノエは1日に何回飲みますか。', ['1回', '2回', '3回'], 2, 'n1_r5.jpg', D5,
  'Dòng イトトノエ ghi 1日2回 朝/夕食後 = ngày 2 lần, sau bữa sáng và tối. 食後 (THỰC HẬU) しょくご = sau bữa ăn.')
D7 = 'Chuyên mục "Hàng xóm trong phố" – chị Moe Moe Aung (Myanmar). Tôi đến từ Yangon, mới sang Nhật tháng trước, làm việc chăm sóc người già. Yangon là thành phố lớn nhất Myanmar. Đồ ăn Nhật rất ngon; tôi ngạc nhiên vì phố ban đêm rất sáng. Trước khi sang tôi học tiếng Nhật 1 năm, giờ học ở lớp của hội giao lưu 2 buổi một tuần. Tôi thích đi bộ. Ở Nhật, trước hết tôi muốn mau quen việc, rồi kết thật nhiều bạn. Ngày nghỉ muốn đi nhiều nơi, nếu được muốn leo núi Phú Sĩ.'
r('（7）モウさんは、日本にいつ来ましたか。', ['先月', '先週', '去年'], 1, 'n1_r7.jpg', D7,
  '先月、日本に来たばかりです → tháng trước. Vたばかり = vừa mới ~. 先月 (TIÊN NGUYỆT) せんげつ, 先週 (TIÊN CHU) せんしゅう, 去年 (KHỨ NIÊN) きょねん.')
r('（8）モウさんは、日本でどんなことがしたいですか。', ['キャンプをしたい', '友だちを作りたい', 'ハイキングをしたい'], 2, 'n1_r7.jpg', D7,
  'Mục「日本では、どんなことがしたいですか」: たくさん、友だちを作りたいです. Cắm trại và đi bộ đường dài là việc chị đã làm ở Myanmar.')
r('（9）何のお知らせですか。', ['おみこしをかつぎます', '海岸でごみを拾います', '水が出ません', '地震や火事の訓練があります'], 3, 'n1_r9.jpg',
  'Thông báo cắt nước: do sửa đường ống nên cắt nước theo lịch: thứ Năm ngày 9 tháng 4, 14:30 – 16:30. Sau khi có nước lại có thể bị đục, hãy xả một lúc rồi mới dùng.',
  '断水 (ĐOẠN THUỶ) だんすい = cắt nước → nước không chảy (水が出ません). 工事 (CÔNG SỰ) こうじ = thi công, にごる = bị đục.')
r('（10）何のお知らせですか。', ['おみこしをかつぎます', '海岸でごみを拾います', '水が出ません', '地震や火事の訓練があります'], 4, 'n1_r10.jpg',
  'Thông báo diễn tập phòng chống thiên tai: 10 giờ Chủ nhật ngày 10 tháng 3, tại sân trường tiểu học Sakura (mưa thì ở nhà thể chất). Nội dung: tập báo tin, sơ tán, chữa cháy, dùng máy AED.',
  '防災訓練 (PHÒNG TAI HUẤN LUYỆN) ぼうさいくんれん = diễn tập phòng thiên tai → có tập ứng phó động đất, hoả hoạn. 避難 (TỊ NẠN) ひなん = sơ tán, 消火 (TIÊU HOẢ) しょうか = dập lửa.')

ex = dict(id='jft-n1', group='Đề cập nhật', title='Đề mới 1', name='mới 1', sub='Có phần nghe', time=60, tag='Tháng 1', qs=qs)
P = REPO + 'src/raw/jft_exams.json'
E = [e for e in json.load(open(P)) if e['id'] != 'jft-n1'] + [ex]
json.dump(E, open(P, 'w'), ensure_ascii=False, indent=1)
print(len(qs), [sum(q['s'] == x for q in qs) for x in (V, K, L, R)])
