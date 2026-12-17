#!/usr/bin/env python3
"""仮サイトの index.html を作る。レッスンの増減は LESSONS を直して `python3 tools/build.py`。
出典: 2026年12月のレッスンカレンダー4枚（~/Documents/OFFTHEMAT/写真）"""
import json, os
from urllib.parse import quote
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
V = 50
RES = 'https://tol-app.jp/s/offthematyoyaku'
LINE = 'https://lin.ee/T4uqOp0'
IG = 'https://www.instagram.com/offthematjapan/'
URL = 'https://ayuko-sato.github.io/off-the-mat/'
EXT = 'target="_blank" rel="noopener"'

# group: 'monthly'（月謝・月額） / 'drop'（単発）
LESSONS = [
  dict(group='monthly', img='tatami', tag='月謝制', name='香寺クラス 火曜', desc='畳のお部屋で、めぐる季節に合わせたヨガの基礎を。1週間の疲れをゆるめる60分です。',
       rows=[('担当','神崎 明子'),('日時','火曜 19:30–20:30'),('会場','香寺中央公民館 2階和室'),('料金','月2回 2,500円<br>月4回 4,000円')]),
  dict(group='monthly', img='evening-wide', tag='月謝制', name='香寺クラス 木曜', desc='同じ畳のお部屋で、少し長めの90分。呼吸とポーズをゆっくり深めていきます。',
       rows=[('担当','大西 景子'),('日時','木曜 19:00–20:30'),('会場','香寺中央公民館 2階和室'),('料金','4クラス 5,500円')]),
  dict(group='monthly', img='ayurveda', tag='月額制', name='365ヨガ<br>アーユルヴェーダ', desc='ヨガとアーユルヴェーダを、毎月コツコツ学んで身につけていくコースです。',
       rows=[('日時','月曜（月2回）10:00–11:30<br>土曜（月2回）10:00–11:30<br>第2日曜 10:00–11:45<br>第4日曜 15:00–16:45'),('会場','月・土 辻井スタジオDD<br>日 花北市民センター'),('料金','お問い合わせください')]),
  dict(group='drop', img='hall', tag='単発', name='市川クラス', desc='自然に囲まれた、もと小学校のホールで。窓の外の緑を感じながら基礎を学びます。',
       rows=[('担当','ロウ 眞実'),('日時','金曜 10:00–11:20'),('会場','旧おばた小学校<br>多目的ホール'),('料金','1クラス 1,500円')]),
  dict(group='drop', img='temple', tag='単発・毎月1回', name='雲松寺ヨガ', desc='お寺の静けさの中で呼吸を深め、心とからだを整えるヨガの時間です。',
       rows=[('日時','第1日曜 16:00–17:00<br>※8月はお休み'),('会場','雲松寺（駐車場あり）<br>姫路市河間町19'),('料金','1クラス 1,500円')]),
  dict(group='drop', img='foot', tag='単発・毎月1回', name='もみもみヨガ', desc='足裏をもみほぐすセルフケアとヨガの組み合わせ。足もみの専門講師をお招きします。',
       rows=[('日時','最終金曜 10:00–11:30'),('会場','花北市民ひろば<br>和室またはホール'),('料金','1クラス 1,500円')]),
  dict(group='drop', img='restorative', tag='単発・少人数', name='リストラティブヨガ＋瞑想', desc='道具に身をあずけて、深く休むヨガ。瞑想が初めての方にも、身近に感じていただけます。',
       rows=[('担当','ノーマン 英代'),('日時','12月14日（月）10:00–11:30'),('会場','野里（プレミアムクラス）'),('料金','お問い合わせください')]),
  dict(group='drop', img='korea', tag='単発・少人数', name='韓ヨガ', desc='韓国語も一緒に学べるヨガ。からだを動かしながら、ことばにもふれる朝の時間です。',
       rows=[('担当','金 ミラ'),('日時','水曜 10:00–11:30'),('会場','野里（プレミアムクラス）'),('料金','お問い合わせください')]),
]
TEACHERS = [('神崎 明子','香寺クラス 火曜'),('大西 景子','香寺クラス 木曜'),('ロウ 眞実','市川クラス'),('金 ミラ','韓ヨガ')]
PLACES = [
  ('香寺中央公民館 2階和室','香寺クラス（火・木）','香寺中央公民館 姫路市'),
  ('旧おばた小学校','市川クラス（金）','旧小畑小学校 市川町'),
  ('雲松寺','雲松寺ヨガ（第1日曜）<br>姫路市河間町19 駐車場あり','雲松寺 姫路市河間町19'),
  ('花北市民センター','365コース（日）','花北市民センター 姫路市'),
  ('花北市民ひろば','もみもみヨガ（最終金曜）','花北市民ひろば 姫路市'),
  ('辻井スタジオDD','365コース（月・土）','辻井 スタジオDD 姫路市'),
  ('野里','プレミアムクラス、RYT200','姫路市野里'),
]
FAQ = [('体が硬くても参加できますか？','はい、大丈夫です。ポーズは一人ひとりの身体に合わせてアレンジしてお伝えします。柔軟性よりも、呼吸と心地よさを大切にしています。'),
 ('何を持っていけばいいですか？','動きやすい服装、お水、汗拭きタオルをご用意ください。ヨガマットの有無はクラスによって異なります（※要確認）。'),
 ('予約は必要ですか？','はい、すべてのクラスが事前予約制です。予約ページから空き状況を確認してお申し込みください。'),
 ('どのクラスを選べばいいですか？','続けて通いたい方は香寺クラス、まず1回試したい方は市川クラスや雲松寺ヨガがおすすめです。迷ったら公式LINEでお気軽にご相談ください。'),
 ('RYT200は初心者も受講できますか？','年齢・経験は問いません。「ヨガをもっと深く知りたい」という気持ちがあれば大丈夫です。説明・ご相談も承ります。')]
CALS = [('cal-365','365ヨガ・アーユルヴェーダ'),('cal-kodera','香寺クラス・市川クラス'),('cal-nozato','野里 少人数プレミアムクラス'),('cal-special','雲松寺ヨガ・もみもみヨガ')]

def h2(en, ja, cls=''):
    return f'<header class="sh {cls} reveal"><p class="sh__en">{en}</p><h2 class="sh__ja">{ja}</h2></header>'
def btn(href, label, kind='fill', ext=True):
    return f'<a class="btn btn--{kind}" href="{href}" {EXT if ext else ""}>{label}</a>'
NAV = '<div class="slider__nav"><button class="arw arw--prev" aria-label="前へ"></button><div class="dots"></div><button class="arw arw--next" aria-label="次へ"></button></div>'

PIN = '<svg viewBox="0 0 12 15" aria-hidden="true"><path d="M6 .7a5.2 5.2 0 0 0-5.2 5.2C.8 9.6 6 14.2 6 14.2s5.2-4.6 5.2-8.3A5.2 5.2 0 0 0 6 .7Z"/><circle cx="6" cy="5.9" r="1.8"/></svg>'
def venue(v):
    """会場の行に Google マップへのリンクを付ける（地図の検索語は PLACES と共通）"""
    out = []
    for line in v.replace('野里（プレミアムクラス）', '野里 プレミアムクラス').split('<br>'):
        hit = next(((n, q) for n, d, q in PLACES if n.split(' ')[0] in line), None)
        out.append(f'<a class="ven" href="https://www.google.com/maps/search/?api=1&amp;query={quote(hit[1])}" {EXT} aria-label="{line} の地図を開く"><span>{line}</span><b>{PIN}MAP</b></a>' if hit else f'<span class="ven__sub">{line}</span>')
    return ''.join(out)
def narrow(v): return v.replace('公民館 ', '公民館<br>').replace('野里（プレミアムクラス）', '野里<br>プレミアムクラス')  # A案の細いカード用
def lesson(l):
    rows = ''.join(f'<div><dt>{k}</dt><dd>{venue(narrow(v)) if k == "会場" else v}</dd></div>' for k, v in l['rows'])
    return f'''
        <article class="lesson">
          <div class="lesson__img"><img src="img/n/{l['img']}.webp" alt="{l['name'].replace('<br>','・')}のイメージ" loading="lazy"><span class="lesson__tag kind--{l['group']}">{l['tag']}</span></div>
          <div class="lesson__body"><h4>{l['name']}</h4><p>{l['desc']}</p><dl>{rows}</dl><a class="lesson__link" href="{RES}" {EXT}>このクラスを予約する</a></div>
        </article>'''
def group(key): return ''.join(lesson(l) for l in LESSONS if l['group'] == key)

SLIDES = [
  ('hero-dune','砂丘に座るノーマン英代','マットの外でも、<br>わたしらしく。','姫路・市川で学ぶヨガ','',''),
  ('hero-evening','夜の和室でのヨガ','1週間の疲れを、<br>やさしくほぐす夜。','香寺クラス｜月2回 2,500円','',''),
  ('hero-sit','砂丘で風を感じるノーマン英代','行きたい日に、<br>1回から。','単発クラス｜1回 1,500円','',''),
  ('hero-book','木の上で本を開くノーマン英代','ヨガを学び、<br>暮らしに活かす。','RYT200 次期生募集',LINE,'公式LINEでRYT200について相談する'),
]
slides = ''
for i, (img, alt, catch, info, href, label) in enumerate(SLIDES):
    data = f' data-href="{href}" data-label="{label}"' if href else ''
    slides += f'''
    <div class="hero__slide{' is-active' if i == 0 else ''}"{data}>
      <img src="img/n/{img}.webp" alt="{alt}" class="hero__img hero__img--{img}"{'' if i == 0 else ' loading="lazy"'}>
      <div class="hero__copy"><p class="hero__catch">{catch}</p><p class="hero__info">{info}</p></div>
    </div>'''

MENU = [('news','News','お知らせ'),('lesson','Lesson','レッスン'),('schedule','Schedule','スケジュール'),('ryt200','Teacher Training','RYT200'),('concept','Concept','コンセプト'),('instructor','Instructors','講師紹介'),('faq','FAQ','よくある質問'),('place','Place','開催会場'),('column','Column','コラム')]
menu = ''.join(f'<li><a href="#{i}" data-close><span>{e}</span>{j}</a></li>' for i, e, j in MENU)
fnav = ''.join(f'<li><a href="#{i}">{j}</a></li>' for i, e, j in MENU)
LOGO = '<span class="logo__mark"></span><span class="logo__word"></span>'
desc = '姫路市を中心に開催するヨガ教室 OFF THE MAT（全米ヨガアライアンス認定校）。香寺・市川・野里・雲松寺のヨガクラス、ヨガとアーユルヴェーダの月額コース、RYT200指導者養成コース。1回から参加できるクラスもあります。'
ld = [{"@context":"https://schema.org","@type":"Organization","name":"OFF THE MAT","alternateName":"オフザマット","url":URL,"logo":URL+"img/apple-touch-icon.png","email":"otmyoga@gmail.com","description":desc,"areaServed":{"@type":"City","name":"姫路市"},"sameAs":[IG]},
 {"@context":"https://schema.org","@type":"Course","name":"全米ヨガアライアンス認定 RYT200 指導者養成コース","description":"定員9名の少人数制。ヨガ哲学・アーユルヴェーダまで体系的に学ぶ200時間の指導者養成コース。","provider":{"@type":"Organization","name":"OFF THE MAT","url":URL}},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace('（※要確認）','')}} for q, a in FAQ]}]

html = f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>姫路市のヨガ教室・RYT200指導者養成｜OFF THE MAT（オフザマット）</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL}">
<link rel="icon" href="img/n/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta name="theme-color" content="#F6F1EB">
<meta property="og:type" content="website">
<meta property="og:site_name" content="OFF THE MAT">
<meta property="og:title" content="姫路市のヨガ教室・RYT200指導者養成｜OFF THE MAT">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Noto+Serif+JP:wght@400;500&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={V}">
<link rel="preload" as="image" href="img/n/hero-dune.webp">
</head>
<body>
<div class="page" id="top">

<header class="header" id="header">
  <h1 class="header__logo"><a href="#top" class="logo">{LOGO}<span class="sr">OFF THE MAT｜姫路市のヨガ教室・RYT200指導者養成</span></a></h1>
  <a class="header__btn" href="{RES}" {EXT}>ご予約はこちら</a>
  <button class="burger" id="menuOpen" aria-label="メニューを開く" aria-controls="menu" aria-expanded="false"><span></span><span></span></button>
</header>

<nav class="menu" id="menu" aria-hidden="true">
  <div class="menu__head"><a href="#top" class="logo" data-close>{LOGO}<span class="sr">トップへ</span></a><button class="menu__close" id="menuClose" aria-label="メニューを閉じる"><span></span><span></span></button></div>
  <ul class="menu__list">{menu}</ul>
  <div class="btns">{btn(RES,'初回体験お申し込み')}{btn(LINE,'LINEで問い合わせ','line')}</div>
</nav>

<main>
<section class="hero" aria-label="メインビジュアル">
  <div class="hero__slides">{slides}
  </div>
  <a class="hero__link" href="{RES}" {EXT} aria-label="予約ページへ"></a>
  <div class="hero__dots" id="heroDots">{'<i class="is-active"></i>' + '<i></i>' * (len(SLIDES) - 1)}</div>
</section>

<section class="first">
  <a class="trial trial--dune" href="{RES}" {EXT}><img src="img/n/dune-wide.webp" alt="" loading="lazy"><span><small class="trial__tag trial__tag--monthly">続けて通う</small><strong>香寺クラス</strong><em>月2回<b>2,500</b>円から</em></span></a>
  <a class="trial" href="{RES}" {EXT}><img src="img/n/hall.webp" alt="" loading="lazy"><span><small class="trial__tag trial__tag--drop">1回から参加</small><strong>単発クラス</strong><em>1回<b>1,500</b>円</em></span></a>
  <div class="btns">{btn(RES,'体験レッスンを予約する')}{btn('#lesson','レッスン一覧を見る','line',False)}</div>
</section>

<section class="news" id="news">
  <div class="news__head"><h2>お知らせ</h2><a href="#news">一覧を見る</a></div>
  <ul>
    <li><a href="#news"><time>2026.12.03<i>NEW</i></time>香寺 火曜クラス 日程変更のお知らせ</a></li>
    <li><a href="#news"><time>2026.11.28</time>RYT200 次期生 説明会のご案内</a></li>
    <li><a href="#news"><time>2026.11.20</time>年末年始のクラスについて</a></li>
  </ul>
</section>

<section class="sec bg-pink">
  {h2('For You','こんな方、大歓迎です')}
  <div class="blobs">
    <div class="blob b1"><i></i><p>ヨガは初めて。<br>体が硬くても<br>ついていける？</p></div>
    <div class="blob b2"><i></i><p>家事や仕事の合間に<br>心と身体を<br>リセットしたい</p></div>
    <div class="blob b3"><i></i><p>呼吸法や瞑想など<br>「心のヨガ」に<br>興味がある</p></div>
    <div class="blob b4"><i></i><p>ヨガ哲学や<br>アーユルヴェーダを<br>学んでみたい</p></div>
    <div class="blob b5"><i></i><p>ヨガを続けてきて<br>もう一歩<br>学びを深めたい</p></div>
  </div>
</section>

<section class="reasons">
  <img class="reasons__photo" src="img/n/back-wide.webp" alt="砂丘で風を感じる後ろ姿" loading="lazy">
  <div class="sec">
    {h2('Reasons','選ばれる理由')}
    <dl>
      <div><dt>約20年</dt><dd>香寺のクラスは約20年。地域に根づいて続けてきた教室です。</dd></div>
      <div><dt>認定校</dt><dd>全米ヨガアライアンスの認定校。確かな学びを毎回のクラスに。</dd></div>
      <div><dt>5人の講師</dt><dd>それぞれに持ち味のある講師が担当。自分に合うクラスと出会えます。</dd></div>
      <div><dt>1回から</dt><dd>月謝で通うクラスも、行きたい日だけのクラスも。暮らしに合わせて選べます。</dd></div>
    </dl>
  </div>
</section>

<section class="sec bg-ivory" id="lesson">
  {h2('Lesson','レッスン')}
  <p class="lead">続けて通うクラスと、行きたい日に1回から参加できるクラスがあります。</p>
  <div class="lgroup">
    <h3><small class="kind kind--monthly">月謝・月額</small>続けて通う</h3>
    <div class="slider" data-slider><div class="slider__track">{group('monthly')}
      </div>{NAV}</div>
  </div>
  <div class="lgroup">
    <h3><small class="kind kind--drop">単発</small>1回から参加できる</h3>
    <div class="slider" data-slider><div class="slider__track">{group('drop')}
      </div>{NAV}</div>
  </div>
</section>

<section class="sec" id="schedule">
  {h2('Schedule','スケジュール')}
  <div class="cal">
    <div class="slider slider--cal" data-slider><div class="slider__track">
      {''.join(f'<button class="cal__slide" data-zoom="img/n/{i}.webp"><span>{t}</span><img src="img/n/{i}.webp" alt="{t} 2026年12月のスケジュール" loading="lazy"></button>' for i, t in CALS)}
    </div>{NAV}</div>
    <p class="zoom-hint">画像をタップで拡大</p>
  </div>
  <div class="btns">{btn(RES,'予約ページで空き状況を見る','line')}</div>
</section>

<section class="sec bg-grey">
  {h2('Flow','体験レッスンまでの流れ')}
  <ol class="flow">
    <li><h3>クラスを選ぶ</h3><p>予約ページから、参加したいクラスと日時を選びます。</p></li>
    <li><h3>ご予約</h3><p>必要事項を入力すれば完了です。すべてのクラスが事前予約制です。</p></li>
    <li><h3>当日、会場へ</h3><p>動きやすい服装でお越しください。持ち物は予約完了メールでご案内します。</p></li>
    <li><h3>レッスン後にご案内</h3><p>ご希望やライフスタイルに合わせて、続けやすいコースを一緒に考えます。</p></li>
  </ol>
  <div class="btns">{btn(RES,'体験レッスンを予約する')}</div>
</section>

<section class="sec bg-greige">
  {h2('Voice','参加者の声')}
  <p class="note">※掲載許可をいただいたご感想に差し替えます（サンプル文）</p>
  <div class="slider" data-slider><div class="slider__track">
    <div class="voice"><div class="voice__who"><img src="img/n/avatar-1.png" alt="" loading="lazy"><p><b>30代</b>香寺クラス</p></div><h3>体が硬い私でも、無理なく続けられています</h3><p>最初はついていけるか不安でしたが、先生が一人ひとりに合わせてポーズを教えてくださるので安心でした。終わったあとは呼吸が深くなるのを感じます。</p></div>
    <div class="voice"><div class="voice__who"><img src="img/n/avatar-2.png" alt="" loading="lazy"><p><b>40代</b>365コース</p></div><h3>ヨガの見方が変わりました</h3><p>ポーズだけでなく、哲学やアーユルヴェーダの考え方を知って、毎日の食事や過ごし方が少しずつ変わりました。</p></div>
    <div class="voice"><div class="voice__who"><img src="img/n/avatar-3.png" alt="" loading="lazy"><p><b>30代</b>市川クラス</p></div><h3>子育ての合間の、<br>自分の時間</h3><p>1回から参加できるので通いやすいです。緑の見えるホールで、久しぶりにゆっくり呼吸ができました。</p></div>
  </div>{NAV}</div>
</section>

<section class="ryt" id="ryt200">
  <img class="ryt__photo" src="img/n/ryt.webp" alt="木の上に座るノーマン英代" loading="lazy">
  <div class="sec">
    {h2('Teacher Training','全米ヨガアライアンス認定<br>RYT200 指導者養成コース')}
    <div class="ryt__lead"><img src="img/ryt200-sample.png" alt="RYT200マーク（見本・差し替え予定）" width="96" height="96" loading="lazy"><p>ヨガが好き。一生続けるヨガだから、きちんと学びたい。そんな想いに応える少人数制のコースです。</p></div>
    <ul class="ryt__list"><li>定員9名の少人数制</li><li>年齢・経験は問いません</li><li>哲学・アーユルヴェーダまで学ぶ</li><li>受講中はクラス受け放題<small>※特典は期により異なります</small></li></ul>
    <p class="ryt__info">次期 2027年5月 開講予定（※要確認）<br>木曜 10:00–13:00｜野里｜定員9名</p>
    <div class="btns">{btn(LINE,'RYT200の詳細・お問い合わせ')}</div>
  </div>
</section>

<section class="sec" id="concept">
  {h2('Concept','OFF THE MATという名前')}
  <figure class="concept__photo reveal"><img src="img/n/concept.webp" alt="砂丘でヨガのポーズをとるノーマン英代" loading="lazy"></figure>
  <div class="body">
    <p>ヨガは、マットの上だけで終わるものではありません。呼吸を感じ、自分の心と身体に気づく時間は、マットを降りたあとの毎日でこそ活きてきます。</p>
    <p>公民館やお寺、もと小学校のホール。身近な場所で続けて約20年。仕事帰りの方も、子育て中の方も、もっと深く学びたい方も、ひとりひとりの「心地よい」を一緒に見つけていきます。</p>
  </div>
</section>

<section class="sec bg-greige" id="instructor">
  {h2('Instructors','講師紹介')}
  <div class="prof">
    <img src="img/n/norman.webp" alt="ノーマン英代" loading="lazy">
    <p class="prof__role">OFF THE MAT 主宰</p>
    <h3>ノーマン 英代</h3>
    <p class="prof__txt">姫路市を拠点に、公民館やレンタルスペースでヨガクラスを開いて約20年。RYT200指導者養成コースやアーユルヴェーダの講座も行っています。<span class="nb">（※原稿待ち）</span></p>
  </div>
  <div class="acc">
    <button class="acc__btn" aria-expanded="false" aria-controls="acc-career">資格・経歴を見る<i class="pm"></i></button>
    <div class="acc__panel" id="acc-career"><ul class="acc__list"><li>全米ヨガアライアンス E-RYT（※要確認）</li><li>RYT200 指導者養成コース主宰</li><li>アーユルヴェーダ講座 講師</li><li>HORACグランフロント大阪クリニック ワークショップ講師</li></ul></div>
  </div>
  <h3 class="team__h">クラスを担当する講師</h3>
  <ul class="team">{''.join(f'<li><span class="team__ph" aria-hidden="true"></span><b>{n}</b>{c}</li>' for n, c in TEACHERS)}</ul>
</section>

<section class="sec" id="faq">
  {h2('FAQ','よくあるご質問')}
  <div class="faq">{''.join(f'<div class="faq__item"><button class="faq__q" aria-expanded="false"><span>{q}</span><i class="pm"></i></button><div class="faq__a"><p>{a}</p></div></div>' for q, a in FAQ)}</div>
</section>

<section class="sec bg-ivory" id="place">
  {h2('Place','開催会場')}
  <ul class="places">{''.join(f'<li><div><h3>{n}</h3><p>{d}</p></div><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(q)}" {EXT} aria-label="MAP {n}の地図を開く">MAP</a></li>' for n, d, q in PLACES)}</ul>
</section>

<section class="sec" id="column">
  {h2('Column','コラム')}
  <div class="slider" data-slider><div class="slider__track">
    <a class="col" href="#column"><img src="img/n/col-1.webp" alt="" loading="lazy"><time>2026.12.10</time><h3>冬の養生とアーユルヴェーダ</h3></a>
    <a class="col" href="#column"><img src="img/n/col-2.webp" alt="" loading="lazy"><time>2026.11.26</time><h3>瞑想を、暮らしの道具に</h3></a>
    <a class="col" href="#column"><img src="img/n/col-3.webp" alt="" loading="lazy"><time>2026.11.12</time><h3>ヨガの学びをはじめる前に</h3></a>
  </div>{NAV}</div>
  <div class="btns">{btn('#column','コラムをもっと読む','line',False)}</div>
</section>

<section class="sec bg-ivory">
  {h2('Instagram','日々の様子')}
  <div class="ig">{''.join(f'<a href="{IG}" {EXT}><img src="img/n/ig-{i}.webp" alt="Instagramの投稿" loading="lazy"></a>' for i in (1, 2, 3, 4))}</div>
  <div class="btns">{btn(IG,'@offthematjapan をフォロー','line')}</div>
</section>

<section class="final">
  <div class="final__in">
    <p class="final__ja">まずは一度、<br>体験レッスンへ。</p>
    <p>クラス選びに迷ったら、公式LINEやメールでお気軽にご相談ください。</p>
    <div class="btns">{btn(RES,'体験レッスンを予約する','white')}{btn(LINE,'公式LINEで相談する','linewhite')}</div>
    <p class="final__gift">LINEのお友だち登録で、<br>アーユルヴェーダのお菓子レシピをプレゼント</p>
  </div>
</section>
</main>

<footer class="footer">
  <a href="#top" class="logo logo--stack">{LOGO}<span class="sr">OFF THE MAT トップへ</span></a>
  <p>全米ヨガアライアンス認定校</p>
  <ul class="footer__nav">{fnav}</ul>
  <p>otmyoga@gmail.com<br><a href="{IG}" {EXT}>Instagram @offthematjapan</a></p>
  <p class="copy">© OFF THE MAT</p>
</footer>

<div class="fixbar" id="fixbar"><a href="{RES}" {EXT}>初回体験お申し込み</a><a href="{LINE}" {EXT}>LINEで問い合わせ</a></div>

<div class="zoom" id="zoom" aria-hidden="true" role="dialog" aria-label="カレンダー拡大表示">
  <button class="zoom__close" aria-label="閉じる"><span></span><span></span></button>
  <div class="zoom__scroll"><img src="data:," alt=""></div>
</div>

</div>
<script src="js/main.js?v={V}" defer></script>
</body>
</html>
'''
# 最終行が「です。」だけにならないよう、文末のひとことをまとめて折り返す
import re
def keep(m):  # 最後の4文字（「います。」など）だけをまとめる。長くまとめると途中で不自然に改行されるため増やさない
    t = m.group(2)
    return m.group(0) if len(t) < 14 else m.group(1) + t[:-4] + '<span class="nb">' + t[-4:] + '</span>' + m.group(3)
head, body = html.split('<body', 1)
html = head + '<body' + re.sub(r'(<(?:p|dd|h3|button)(?: [^>]*)?>(?:[^<]*<br>)*)([^<>\n]+)(</(?:p|dd|h3|button)>)', keep, body)
html = re.sub(r'(img/n/[\w-]+\.(?:webp|png))(?=")', lambda m: f'{m.group(1)}?v={V}', html)  # 画像の差し替えがすぐ反映されるように
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(html)
print('lessons', len(LESSONS), 'bytes', len(html))
