# 入稿シート生成：python3 _src/gen_sheet.py（7ple-ladies-under30k フォルダで実行）
import html, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '入稿シート.html')
SHOP = 'https://item.rakuten.co.jp/7ple/'
IMG = json.load(open(os.path.join(HERE, 'images.json')))

# (商品管理番号, 表示名, 価格(税込), ひとこと)
P = {
 'kp1-110-11': ('シチズン レグノ ソーラー ブレスレット KP1-110-11 ホワイト', 12320, '白い文字盤×シルバー。通勤の定番にしやすい一本'),
 'fra36-2432': ('シチズン コレクション エコ・ドライブ FRA36-2432 ホワイト', 16940, '小ぶりなケースにゴールドのアクセント。袖口にすっきり'),
 'ew1580-50b': ('シチズン コレクション エコ・ドライブ EW1580-50B ホワイト', 18480, '白文字盤にはっきりした数字。会議中もさっと時間を確認'),
 'em0404-51a': ('シチズン コレクション エコ・ドライブ EM0404-51A シルバー×ピンクゴールド', 24640, '日本製。コンビカラーで、きちんと感にやわらかさを'),
 'ahjk468':    ('セイコー アルバ アンジェーヌ ブレスレット AHJK468 ホワイト', 13200, 'ブレスレットのように細いベルトで、手元を華奢に'),
 'p427c938':   ('ピエールラニエ ノバ 26mm P427C938 ピンクゴールド', 22000, 'フランス製。小さな文字盤とピンクゴールドのメッシュベルト'),
 'ck-25100062':('カルバンクライン パルス メッシュ 25100062 ゴールド', 19250, '文字盤まで同じ色でまとめた、アクセサリーのような一本'),
 'eg7040-58a': ('シチズン キー エコ・ドライブ EG7040-58A シルバー', 29700, '細長いスクエアと細いメッシュ。ソーラーで電池交換いらず'),
 'eg2790-12a': ('シチズン キー Classic Square エコ・ドライブ EG2790-12A シルバー×ブラック', 27500, 'ローマ数字のスクエアに黒の革ベルト。長く使えるクラシック'),
 'ahjd413':    ('セイコー アルバ アンジェーヌ トノー ソーラー AHJD413 ホワイト×レッド', 18700, 'たる型の白い文字盤に赤の革ベルト。ソーラーで電池交換いらず'),
 'akqk461':    ('セイコー アルバ リキ クラシック AKQK461 落栗色', 16500, 'ベージュの文字盤にライトブラウンの革。約22gの軽い着け心地'),
 '14504719':   ('コーチ グレタ 革ベルト 14504719 シルバー×ブラック', 29700, 'すっきりした黒革に、ブランドらしい上品さ'),
 'kh9-914-15': ('シチズン ウィッカ ソーラーテック KH9-914-15 シルバー', 13090, '光で充電するソーラー。はじめての一本にも'),
 'ahjd405':    ('セイコー アルバ アンジェーヌ ソーラー AHJD405 ホワイト', 18700, '白い文字盤に細いブレス。ソーラーできれいめに'),
 'kp5-166-13': ('シチズン ウィッカ ソーラーテック KP5-166-13 シルバー×ピンクゴールド', 18480, 'コンビカラーで、オンにもオフにも合わせやすい'),
 'ks1-813-91': ('シチズン ウィッカ ソーラーテック電波時計 KS1-813-91 ピンク', 27720, '電波で時刻も自動で合う、手間いらずの一本'),
 'kh8-713-11': ('シチズン ウィッカ ソーラーテック KH8-713-11 ホワイト×ピンクゴールド', 13860, '程よい華やかさで、オン・オフどちらにも'),
 '14503795':   ('コーチ ペリー 28mm 14503795 シルバー', 16980, 'シンプルな28mm。休日のカジュアルにもなじみます'),
 'p057h925bt': ('ピエールラニエ アリアン 革ベルト P057H925BT シルバー×ピンク', 24200, 'シルバーの文字盤にやさしいピンクの革。素材感を楽しめる一本'),
 'eg2799-18w': ('シチズン キー Classic Square エコ・ドライブ EG2799-18W シルバー×グレー', 28600, 'ローマ数字のスクエアに型押しの革。仕上げの美しさも魅力'),
 'ew3252-07a': ('シチズン コレクション エコ・ドライブ デイデイト EW3252-07A ホワイト', 19250, '曜日と日付がひと目でわかるソーラー。サファイアガラス採用'),
 'ks4-014-11': ('シチズン ウィッカ ソーラーテック電波時計 KS4-014-11', 29260, '電波ソーラーで時刻合わせも電池交換も不要'),
 'aqhk439':    ('セイコー アルバ AQHK439 ホワイト×シルバー', 9900, '1万円以内で選べる、セイコーのシンプルな一本'),
 'km4-112-91': ('シチズン レグノ ソーラー KM4-112-91 シルバー', 9600, 'ソーラーでこの価格。毎日気軽に使えます'),
 'aqqk407':    ('セイコー アルバ AQQK407 ホワイト', 7700, '白い文字盤にシルバーのブレス。気軽に使えるセイコー'),
 'kp3-619-11': ('シチズン ウィッカ ソーラーテック KP3-619-11 シルバー', 14630, '国内メーカーのソーラー。デザインと実用性のバランス'),
 '25200270':   ('カルバンクライン 25200270 ホワイト×ピンクゴールド', 14800, 'ファッションブランドらしい、すっきりしたデザイン'),
 '14504383':   ('コーチ エリオット 14504383 シルバー×ゴールド', 18090, 'コンビカラーで手元がほんのり華やかに'),
 'eg2981-57a': ('シチズン キー エコ・ドライブ EG2981-57A シルバー', 29700, '約20×18mmの小さなケース。長く愛用する一本に'),
 'p089j615':   ('ピエールラニエ シンフォニー 33mm P089J615', 22000, 'フランス製。ほどよい33mmで品のある手元に'),
 'sseh011':    ('セイコーセレクション ナノ・ユニバース コラボ SSEH011 ブラック', 25300, '流通限定のコラボモデル。黒の文字盤と革でシックに'),
 'ny0w007':    ('イッセイ ミヤケ O（オー） NY0W007 ブラック', 25300, 'デザイナーズウオッチ。贈りものにも印象的な一本'),
 'vw-3415':    ('ヴェアホイ プチ 3415 ブラウン', 29700, '天然の桜材と本革のケース・ベルト。木のぬくもりを贈りものに'),
 'hfh003p':    ('セイコーセレクション S Series HFH003P ブルー', 29920, 'ブルーの文字盤にサファイアガラス。大切な方へのギフトにも'),
}

def items(*ids):
    return [('item', i) for i in ids]

# ブロック定義（原稿の文言はそのまま）
B = [
 ('cover', None),
 ('title', '3万円以内で買える上品なレディース腕時計｜大人の女性におすすめ'),
 ('text', '毎日身に着ける腕時計だからこそ、デザインにも品質にもこだわりたいもの。\n\n3万円以内でも、上品なデザインや実用的な機能を備えた腕時計はたくさんあります。\n\n今回は腕時計専門店のななぷれが、仕事にも休日にも使いやすい、大人の女性におすすめの腕時計と選び方をご紹介します。'),

 ('h', '3万円でどんな時計が買える？'),
 ('text', '予算3万円以内なら、セイコーやシチズンなどの国内メーカーから、ファッションブランドのおしゃれな腕時計まで、幅広い選択肢があります。\n\n定期的な電池交換が不要なソーラー腕時計や、アクセサリー感覚で楽しめる華奢な腕時計も選べる価格帯です。'),

 ('h', '上品に見える腕時計の選び方'),
 ('text', '■ シンプルな文字盤\n装飾を抑えた白やシルバーの文字盤は、服装を選ばず、清潔感のある印象を与えてくれます。\n\n■ 華奢なベルト\n細身のメタルベルトや革ベルトは、手元をすっきりと見せてくれます。\n\n■ 肌になじむカラー\nシルバーは知的で洗練された印象に。ゴールドは華やかに、ピンクゴールドは柔らかく女性らしい印象に仕上がります。\n\n■ 自分の手首に合うサイズ\nケースの直径だけでなく、厚みやベルトの幅にも注目しましょう。実際の手首に対して大きすぎないものを選ぶと、バランスよく着用できます。'),

 ('h', '仕事にも使えるきれいめ腕時計'),
 ('text', 'オフィスやビジネスシーンには、シンプルな文字盤と落ち着いたカラーの腕時計がおすすめです。\n\nジャケットやブラウスにも合わせやすいシルバーのメタルベルトは、毎日の通勤にも活躍します。'),
 *items('kp1-110-11', 'fra36-2432', 'ew1580-50b', 'em0404-51a'),

 ('h', 'アクセサリー感覚の華奢な時計'),
 ('text', 'ブレスレットのような細身の腕時計は、休日のお出かけや食事会にもぴったり。\n\n小ぶりな文字盤やゴールドカラーを選べば、さりげなく手元を華やかに演出できます。'),
 *items('ahjk468', 'p427c938', 'ck-25100062', 'eg7040-58a'),

 ('h', '大人に似合う革ベルトの腕時計'),
 ('text', '落ち着いた雰囲気を楽しみたい方には、革ベルトの腕時計がおすすめです。\n\nブラックやブラウンの革ベルトに、スクエア型の文字盤を組み合わせたクラシカルなデザインは、流行に左右されにくく、長く愛用できます。'),
 *items('eg2790-12a', 'ahjd413', 'akqk461', '14504719'),

 ('h', '電池交換不要のソーラー腕時計'),
 ('text', 'デザインだけでなく実用性も重視したい方には、ソーラー腕時計がおすすめです。\n\n太陽光や室内の光で充電するため、定期的な電池交換が基本的に不要。日常使いしやすく、忙しい女性にもぴったりです。'),
 *items('kh9-914-15', 'ahjd405', 'kp5-166-13', 'ks1-813-91'),

 ('h', '年代別おすすめの腕時計'),
 ('h2', '30代女性'),
 ('text', '仕事にも休日にも使える、シンプルで程よく華やかなデザインがおすすめ。オン・オフを問わず使える一本があると便利です。'),
 *items('kh8-713-11', '14503795'),
 ('h2', '40代女性'),
 ('text', '落ち着いたカラーや、クラシカルなスクエア型の腕時計がおすすめ。素材の質感や仕上げにも注目して選びましょう。'),
 *items('p057h925bt', 'eg2799-18w'),
 ('h2', '50代女性'),
 ('text', '上品さに加えて、文字盤の見やすさや着け心地も大切に。視認性のよい文字盤や、軽量なモデルもおすすめです。'),
 *items('ew3252-07a', 'ks4-014-11'),

 ('h', '予算別おすすめの腕時計'),
 ('h2', '1万円以内'),
 ('text', '気軽に楽しめるシンプルな腕時計。服装に合わせて複数本を使い分けたい方にもおすすめです。'),
 *items('aqqk407', 'aqhk439', 'km4-112-91'),
 ('h2', '1万円〜2万円'),
 ('text', 'デザインと実用性のバランスを重視したい方に。国内メーカーやファッションブランドからも選べます。'),
 *items('kp3-619-11', '25200270', '14504383'),
 ('h2', '2万円〜3万円'),
 ('text', 'ソーラー機能を備えたモデルや、細部のデザインにこだわった腕時計も選べる価格帯。長く愛用する一本や、大切な方へのプレゼントにもおすすめです。'),
 *items('eg2981-57a', 'p089j615', 'sseh011'),

 ('h', 'プレゼントにもおすすめ'),
 ('text', '3万円以内の腕時計は、誕生日や就職祝い、記念日など、大切な女性へのプレゼントにもおすすめです。\n\n相手が普段身に着けているアクセサリーの色や、服装のテイストを参考に選んでみましょう。'),
 *items('ny0w007', 'vw-3415', 'hfh003p'),

 ('h', 'よくある質問'),
 ('text', 'Q. 3万円以内でも高級感のある腕時計は買えますか？\nはい。文字盤やケースの仕上げが美しく、シンプルなデザインの腕時計を選ぶことで、価格以上に上品な印象を楽しめます。\n\nQ. 40代・50代でも3万円以内の腕時計は使えますか？\nもちろんです。腕時計は価格だけでなく、服装との相性やデザイン、着け心地も大切です。落ち着いたデザインなら年代を問わず愛用できます。\n\nQ. 仕事用の腕時計は何色がおすすめですか？\nシルバーや白、ブラックなど、落ち着いたカラーがおすすめです。さまざまな服装に合わせやすく、ビジネスシーンにも自然になじみます。\n\nQ. ソーラー腕時計は一生電池交換が不要ですか？\n定期的な電池交換は基本的に不要ですが、長期間使用すると充電池の交換やメンテナンスが必要になる場合があります。'),

 ('h', 'お気に入りの一本を見つけよう'),
 ('text', '腕時計は、毎日の装いを少しだけ素敵にしてくれるアイテムです。\n\n価格だけでなく、デザインや機能、着け心地にもこだわって、自分らしく長く愛用できる一本を見つけてみませんか。'),
 ('button', ('3万円以内のレディース腕時計をすべて見る', 'https://search.rakuten.co.jp/search/mall/-/302050/?sid=404544&max=30000')),
]

e = html.escape
rows = []
n = 0
i = 0
while i < len(B):
    kind, val = B[i]
    n += 1
    no = f'{n:02d}'
    if kind == 'cover':
        rows.append(f'<section class="blk"><p class="no"><span>{no}</span>カバー画像（16:9）</p><figure><img src="banner/7ple-ladies-under30k_1600x900.jpg" alt=""><figcaption><b>ファイル</b>banner/7ple-ladies-under30k_1600x900.jpg<br><b>代替テキスト</b>3万円以内で買える上品なレディース腕時計 大人の女性におすすめの一本と選び方</figcaption></figure></section>')
    elif kind == 'title':
        rows.append(f'<section class="blk"><p class="no"><span>{no}</span>タイトル</p><pre class="h">{e(val)}</pre></section>')
    elif kind in ('h', 'h2'):
        lab = '見出し' if kind == 'h' else '小見出し（見出しブロック、または太字テキスト）'
        rows.append(f'<section class="blk {kind}"><p class="no"><span>{no}</span>{lab}</p><pre class="h">{e(val)}</pre></section>')
    elif kind == 'text':
        rows.append(f'<section class="blk"><p class="no"><span>{no}</span>テキスト</p><pre>{e(val)}</pre></section>')
    elif kind == 'button':
        t, u = val
        rows.append(f'<section class="blk"><p class="no"><span>{no}</span>ボタン</p><pre class="h">{e(t)}</pre><p class="meta"><b>リンク</b><span class="sel">{e(u)}</span></p></section>')
    elif kind == 'item':
        group = []
        while i < len(B) and B[i][0] == 'item':
            group.append(B[i][1]); i += 1
        i -= 1
        lis = []
        for k, gid in enumerate(group):
            name, price, note = P[gid]
            url = SHOP + gid + '/'
            lis.append(f'<li><img src="{IMG.get(gid, "")}" alt=""><div><p class="nm">{e(name)}</p><p class="pr">{price:,}円（税込）</p><p class="nt">{e(note)}</p><p class="u"><span class="sel">{url}</span></p><p class="mn">商品管理番号 <span class="sel">{gid}</span></p></div></li>')
        rows.append(f'<section class="blk items"><p class="no"><span>{no}</span>商品（{len(group)}点）</p><ul>{"".join(lis)}</ul></section>')
    i += 1

count_items = sum(1 for k, _ in B if k == 'item')
doc = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<title>入稿シート｜3万円以内で買える上品なレディース腕時計（楽天コンテンツ）</title>
<style>
body{{margin:0;background:#F1ECE5;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;color:#3A322C;font-size:14px;line-height:1.75}}
header{{background:#3A322C;color:#F8F4EE;padding:24px 28px}}
header h1{{margin:0;font-size:20px}} header p{{margin:6px 0 0;font-size:13px;color:#D9CFC3}}
main{{max-width:820px;margin:24px auto 80px;padding:0 16px}}
.blk{{background:#fff;margin:0 0 12px;padding:14px 18px 18px;border-left:4px solid #D9C6A3}}
.blk.h{{border-left-color:#B4976A;margin-top:28px}} .blk.h2{{border-left-color:#C9A29A}}
.no{{margin:0 0 8px;font-weight:700;color:#8A6E45;font-size:13px}} .no span{{display:inline-block;min-width:34px;font-family:monospace;color:#3A322C}}
figure{{margin:0}} figure img{{width:100%;display:block;border:1px solid #E6DCCF}}
figcaption,.meta{{font-size:12px;color:#7A6E64;margin-top:6px;word-break:break-all}} figcaption b,.meta b{{display:inline-block;min-width:84px;color:#3A322C}}
pre{{white-space:pre-wrap;font-family:inherit;background:#F8F4EE;padding:10px 12px;margin:0;border:1px solid #E6DCCF;user-select:all}}
pre.h{{font-weight:700;font-size:16px}}
.sel{{user-select:all;background:#F8F4EE;padding:0 4px}}
ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}}
li{{display:grid;grid-template-columns:88px 1fr;gap:10px;border:1px solid #EEE6DB;padding:8px}}
li img{{width:88px;height:88px;object-fit:contain;background:#fff}}
li p{{margin:0;font-size:12px;word-break:break-all}} .nm{{font-weight:700;font-size:12.5px;line-height:1.5}} .pr{{color:#8A6E45;font-weight:700}} .nt{{color:#5E554D}} .u,.mn{{color:#7A6E64}}
@media (max-width:640px){{ul{{grid-template-columns:1fr}}}}
</style></head><body>
<header><h1>入稿シート：3万円以内で買える上品なレディース腕時計（楽天コンテンツ）</h1>
<p>上から順にブロックを追加してください。全{n}ブロック／掲載商品{count_items}点（すべて在庫あり・価格は2026年12月21日時点の税込）。文字はクリックで全選択できます。商品の「ひとこと」は商品ブロックにコメント欄がある場合のみ使用（任意）。</p></header>
<main>{"".join(rows)}</main></body></html>'''
open(OUT, 'w').write(doc)
print(n, 'blocks', count_items, 'items')

# ---- プレビュー（楽天コンテンツ風に実際に並べたもの）----
pv = []
i = 0
while i < len(B):
    kind, val = B[i]
    if kind == 'cover':
        pv.append('<img class="cover" src="banner/7ple-ladies-under30k_1600x900.jpg" alt="3万円以内で買える上品なレディース腕時計">')
    elif kind == 'title':
        pv.append(f'<h1>{e(val)}</h1>')
    elif kind == 'h':
        pv.append(f'<h2>{e(val)}</h2>')
    elif kind == 'h2':
        pv.append(f'<h3>{e(val)}</h3>')
    elif kind == 'text':
        paras = ''.join(f'<p>{e(x).replace(chr(10), "<br>")}</p>' for x in val.split('\n\n'))
        paras = paras.replace('<p>■ ', '<p><b class="pt">').replace('<p>Q. ', '<p class="q"><b>Q. ')
        # ■見出し・Q. の1行目を太字で閉じる
        out = []
        for seg in paras.split('</p>'):
            if seg.startswith('<p><b class="pt">') or seg.startswith('<p class="q"><b>'):
                seg = seg.replace('<br>', '</b><br>', 1)
            out.append(seg)
        pv.append('<div class="txt">' + '</p>'.join(out) + '</div>')
    elif kind == 'button':
        t, u = val
        pv.append(f'<a class="btn" href="{u}" target="_blank" rel="noopener">{e(t)}</a>')
    elif kind == 'item':
        group = []
        while i < len(B) and B[i][0] == 'item':
            group.append(B[i][1]); i += 1
        i -= 1
        cards = []
        for gid in group:
            name, price, note = P[gid]
            cards.append(f'<a class="card" href="{SHOP}{gid}/" target="_blank" rel="noopener"><span class="ph"><img src="{IMG.get(gid, "")}" alt="" loading="lazy"></span><span class="nm">{e(name)}</span><span class="pr">{price:,}<small>円</small></span><span class="nt">{e(note)}</span></a>')
        pv.append(f'<div class="items n{len(group)}">{"".join(cards)}</div>')
    i += 1

preview = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>プレビュー｜3万円以内で買える上品なレディース腕時計｜腕時計のななぷれ select shop</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#F2F2F2;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",Meiryo,sans-serif;color:#333;line-height:1.8;font-size:15px}}
.note{{max-width:768px;margin:0 auto;padding:10px 16px;font-size:12px;color:#777}}
article{{max-width:768px;margin:0 auto 60px;background:#fff;padding:0 0 40px}}
.cover{{width:100%;display:block}}
h1{{font-size:22px;line-height:1.5;margin:24px 20px 8px;font-weight:700}}
.shop{{margin:0 20px 20px;font-size:12px;color:#888}}
h2{{font-size:19px;margin:44px 20px 14px;padding:0 0 10px;border-bottom:2px solid #B4976A;font-weight:700;line-height:1.5}}
h3{{font-size:16px;margin:28px 20px 8px;padding-left:10px;border-left:4px solid #C9A29A;font-weight:700;line-height:1.5}}
.txt{{margin:0 20px}} .txt p{{margin:0 0 1em}}
.txt .pt{{display:inline-block;margin-bottom:2px;color:#3A322C}}
.txt .q b{{color:#8A6E45}}
.items{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px 12px;margin:18px 20px 8px}}
@media (min-width:700px){{.items.n4{{grid-template-columns:repeat(4,1fr)}} .items.n3{{grid-template-columns:repeat(3,1fr)}} .items.n2{{grid-template-columns:repeat(2,1fr)}} }}
.card{{display:flex;flex-direction:column;text-decoration:none;color:#333}}
.card .ph{{display:block;aspect-ratio:1;border:1px solid #eee;overflow:hidden;background:#fff}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
.card .nm{{font-size:12.5px;line-height:1.5;margin-top:8px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}
.card .pr{{font-size:16px;font-weight:700;color:#BF0000;margin-top:4px}} .card .pr small{{font-size:12px}}
.card .nt{{font-size:11.5px;color:#7A6E64;line-height:1.55;margin-top:4px}}
.card:hover .nm{{text-decoration:underline}}
.btn{{display:block;margin:24px 20px 0;padding:16px;text-align:center;background:#3A322C;color:#fff;text-decoration:none;font-weight:700;border-radius:4px}}
</style></head><body>
<p class="note">楽天コンテンツ（本文幅768px）の見え方を再現したプレビューです。商品名は短く整えたもので、実際の商品ブロックでは楽天の商品名・価格が自動で表示されます。灰色の文字は任意のひとこと。価格は2026年12月21日時点（税込）。</p>
<article>
{pv[0]}
{pv[1]}
<p class="shop">腕時計のななぷれ select shop</p>
{"".join(pv[2:])}
</article></body></html>'''
open(os.path.join(HERE, '..', 'index.html'), 'w').write(preview)
print('preview ok')
