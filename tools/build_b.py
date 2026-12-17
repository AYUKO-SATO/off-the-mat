#!/usr/bin/env python3
"""B案（古民家・ていねいな暮らし）の b/index.html を作る。
文章・レッスン・料金は build.py のデータをそのまま使う（build.py も一緒に実行されるので、両案の内容はいつも揃う）。
使い方: python3 tools/build_b.py"""
from build import *
import re
VB = 13
T = lambda n: f'<i class="tcy">{n}</i>'  # 縦書きの中の数字を横向きに1文字分で置く

def vh(ja): return f'<h2 class="vh reveal">{ja}</h2>'
def hh(ja): return f'<h2 class="hh reveal">{ja}</h2>'

B_SLIDES = [
  ('tatami','朝の光が入る畳の部屋','<span>マットの外でも、</span><span>わたしらしく。</span>','姫路・市川で学ぶヨガ','',''),
  ('hero-evening','夜の和室でのヨガ',f'<span>{T(1)}週間の疲れを、</span><span>やさしくほぐす夜。</span>','香寺クラス｜月2回 2,500円','',''),
  ('hero-sit','砂丘で風を感じるノーマン英代',f'<span>行きたい日に、</span><span>{T(1)}回から。</span>','単発クラス｜1回 1,500円','',''),
  ('hero-book','木の上に座るノーマン英代','<span>ヨガを学び、</span><span>暮らしに活かす。</span>','RYT200 次期生募集',LINE,'公式LINEでRYT200について相談する'),
]
bslides = ''
for i, (img, alt, catch, info, href, label) in enumerate(B_SLIDES):
    data = f' data-href="{href}" data-label="{label}"' if href else ''
    bslides += f'''
    <div class="hero__slide{' is-active' if i == 0 else ''}"{data}>
      <div class="hero__ph"><img src="../img/n/{img}.webp" alt="{alt}" class="hero__img hero__img--{img}"{'' if i == 0 else ' loading="lazy"'}></div>
      <p class="hero__catch">{catch}</p><p class="hero__info">{info}</p>
    </div>'''

PIN = '<svg viewBox="0 0 12 15" aria-hidden="true"><path d="M6 .7a5.2 5.2 0 0 0-5.2 5.2C.8 9.6 6 14.2 6 14.2s5.2-4.6 5.2-8.3A5.2 5.2 0 0 0 6 .7Z"/><circle cx="6" cy="5.9" r="1.8"/></svg>'
def venue(v):
    """会場の行に Google マップへのリンクを付ける（地図の検索語は PLACES と共通）"""
    out = []
    for line in v.replace('野里（プレミアムクラス）', '野里 プレミアムクラス').split('<br>'):
        hit = next(((n, q) for n, d, q in PLACES if n.split(' ')[0] in line), None)
        out.append(f'<a class="ven" href="https://www.google.com/maps/search/?api=1&amp;query={quote(hit[1])}" {EXT} aria-label="{line} の地図を開く"><span>{line}</span><b>{PIN}MAP</b></a>' if hit else f'<span class="ven__sub">{line}</span>')
    return ''.join(out)
def blesson(l):
    rows = ''.join(f'<div><dt>{k}</dt><dd>{venue(v) if k == "会場" else v}</dd></div>' for k, v in l['rows'])
    return f'''
      <article class="lesson">
        <div class="lesson__top"><img src="../img/n/{l['img']}.webp" alt="{l['name'].replace('<br>','・')}のイメージ" class="lesson__img lesson__img--{l['img']}" loading="lazy"><div><span class="kind kind--{l['group']}">{l['tag']}</span><h4>{l['name'].replace('ブヨガ','ブ<br>ヨガ')}</h4></div></div>
        <p>{l['desc']}</p><dl>{rows}</dl><a class="lesson__link" href="{RES}" {EXT}>このクラスを予約する</a>
      </article>'''
def bgroup(key): return ''.join(blesson(l) for l in LESSONS if l['group'] == key)
bmenu = ''.join(f'<li><a href="#{i}" data-close>{"指導者養成" if i == "ryt200" else j}</a></li>' for i, e, j in MENU)

bhtml = f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>OFF THE MAT（オフザマット）デザインB案</title>
<meta name="description" content="{desc}">
<link rel="icon" href="../img/n/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../img/apple-touch-icon.png">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:title" content="OFF THE MAT デザインB案">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;600&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={VB}">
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
  <ul class="menu__list">{bmenu}</ul>
  <div class="btns">{btn(RES,'初回体験お申し込み')}{btn(LINE,'LINEで問い合わせ','line')}</div>
</nav>

<main>
<section class="hero" aria-label="メインビジュアル">
  <div class="hero__slides">{bslides}
  </div>
  <a class="hero__link" href="{RES}" {EXT} aria-label="予約ページへ"></a>
  <div class="hero__dots" id="heroDots">{'<i class="is-active"></i>' + '<i></i>' * (len(B_SLIDES) - 1)}</div>
</section>

<section class="first">
  <div class="plans">
    <a class="plan" href="{RES}" {EXT}><img src="../img/n/evening-wide.webp" alt="" loading="lazy"><small class="kind kind--monthly">続けて通う</small><div class="plan__n"><strong>香寺クラス</strong><span>月2回</span></div><em><b>2,500</b>円から</em></a>
    <a class="plan" href="{RES}" {EXT}><img src="../img/n/hall.webp" alt="" loading="lazy"><small class="kind kind--drop">1回から参加</small><div class="plan__n"><strong>単発クラス</strong><span>1回</span></div><em><b>1,500</b>円</em></a>
  </div>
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

<section class="sec bg-asa">
  {hh('こんな方、大歓迎です')}
  <ul class="shina">
    <li><p>ヨガは初めて。<br>体が硬くてもついていける？</p></li>
    <li><p>家事や仕事の合間に<br>心と身体をリセットしたい</p></li>
    <li><p>呼吸法や瞑想など<br>「心のヨガ」に興味がある</p></li>
    <li><p>ヨガ哲学やアーユルヴェーダを<br>学んでみたい</p></li>
    <li><p>ヨガを続けてきて<br>もう一歩学びを深めたい</p></li>
  </ul>
</section>

<section class="sec">
  <div class="duo"><img src="../img/n/korea.webp" alt="やわらかな光が入る部屋" loading="lazy">{vh('選ばれる理由')}</div>
  <dl class="reasons">
    <div><dt>約20年</dt><dd>香寺のクラスは約20年。地域に根づいて続けてきた教室です。</dd></div>
    <div><dt>認定校</dt><dd>全米ヨガアライアンスの認定校。確かな学びを毎回のクラスに。</dd></div>
    <div><dt>5人の講師</dt><dd>それぞれに持ち味のある講師が担当。自分に合うクラスと出会えます。</dd></div>
    <div><dt>1回から</dt><dd>月謝で通うクラスも、行きたい日だけのクラスも。暮らしに合わせて選べます。</dd></div>
  </dl>
</section>

<section class="sec bg-kinari" id="lesson">
  {hh('レッスン')}
  <p class="lead">続けて通うクラスと、行きたい日に1回から参加できるクラスがあります。</p>
  <div class="lgroup"><h3><small class="kind kind--monthly">月謝・月額</small>続けて通う</h3>{bgroup('monthly')}</div>
  <div class="lgroup"><h3><small class="kind kind--drop">単発</small>1回から参加できる</h3>{bgroup('drop')}</div>
</section>

<section class="sec" id="schedule">
  {hh('スケジュール')}
  <div class="cal">
    <div class="slider slider--cal" data-slider><div class="slider__track">
      {''.join(f'<button class="cal__slide" data-zoom="../img/n/{i}.webp"><span>{t}</span><img src="../img/n/{i}.webp" alt="{t} 2026年12月のスケジュール" loading="lazy"></button>' for i, t in CALS)}
    </div>{NAV}</div>
    <p class="zoom-hint">画像をタップで拡大</p>
  </div>
  <div class="btns">{btn(RES,'予約ページで空き状況を見る','line')}</div>
</section>

<section class="sec bg-asa">
  {hh('体験レッスンまでの流れ')}
  <ol class="flow">
    <li data-n="1"><h3>クラスを選ぶ</h3><p>予約ページから、参加したいクラスと日時を選びます。</p></li>
    <li data-n="2"><h3>ご予約</h3><p>必要事項を入力すれば完了です。すべてのクラスが事前予約制です。</p></li>
    <li data-n="3"><h3>当日、会場へ</h3><p>動きやすい服装でお越しください。持ち物は予約完了メールでご案内します。</p></li>
    <li data-n="4"><h3>レッスン後にご案内</h3><p>ご希望やライフスタイルに合わせて、続けやすいコースを一緒に考えます。</p></li>
  </ol>
  <div class="btns">{btn(RES,'体験レッスンを予約する')}</div>
</section>

<section class="sec bg-kinari">
  {hh('参加者の声')}
  <p class="note">※掲載許可をいただいたご感想に差し替えます（サンプル文）</p>
  <div class="slider" data-slider><div class="slider__track">
    <div class="voice"><h3>体が硬い私でも、無理なく続けられています</h3><p>最初はついていけるか不安でしたが、先生が一人ひとりに合わせてポーズを教えてくださるので安心でした。終わったあとは呼吸が深くなるのを感じます。</p><p class="voice__who">30代　香寺クラス</p></div>
    <div class="voice"><h3>ヨガの見方が変わりました</h3><p>ポーズだけでなく、哲学やアーユルヴェーダの考え方を知って、毎日の食事や過ごし方が少しずつ変わりました。</p><p class="voice__who">40代　365コース</p></div>
    <div class="voice"><h3>子育ての合間の、<br>自分の時間</h3><p>1回から参加できるので通いやすいです。緑の見えるホールで、久しぶりにゆっくり呼吸ができました。</p><p class="voice__who">30代　市川クラス</p></div>
  </div>{NAV}</div>
</section>

<section class="sec" id="ryt200">
  <img class="wide" src="../img/n/ryt.webp" alt="木の上に座るノーマン英代" loading="lazy">
  {hh('全米ヨガアライアンス認定<br>RYT200 指導者養成コース')}
  <div class="ryt__lead"><p>ヨガが好き。一生続けるヨガだから、きちんと学びたい。そんな想いに応える少人数制のコースです。</p><img src="../img/ryt200-sample.png" alt="RYT200マーク（見本・差し替え予定）" width="92" height="92" loading="lazy"></div>
  <ul class="ryt__list"><li>定員9名の少人数制</li><li>年齢・経験は問いません</li><li>哲学・アーユルヴェーダまで学ぶ</li><li>受講中はクラス受け放題<small>※特典は期により異なります</small></li></ul>
  <p class="ryt__info">次期 2027年5月 開講予定（※要確認）<br>木曜 10:00–13:00｜野里｜定員9名</p>
  <div class="btns">{btn(LINE,'RYT200の詳細・お問い合わせ')}</div>
</section>

<section class="sec bg-asa" id="concept">
  {hh('OFF THE MATという名前')}
  <div class="duo duo--name"><img src="../img/n/concept.webp" alt="砂丘でヨガのポーズをとるノーマン英代" loading="lazy"><p class="tate"><span>マットを降りた</span><span>毎日でこそ。</span></p></div>
  <p>ヨガは、マットの上だけで終わるものではありません。呼吸を感じ、自分の心と身体に気づく時間は、マットを降りたあとの毎日でこそ活きてきます。</p>
  <p>公民館やお寺、もと小学校のホール。身近な場所で続けて約20年。仕事帰りの方も、子育て中の方も、もっと深く学びたい方も、ひとりひとりの「心地よい」を一緒に見つけていきます。</p>
</section>

<section class="sec" id="instructor">
  <div class="duo duo--prof"><img src="../img/n/norman.webp" alt="ノーマン英代" loading="lazy">{vh('講師紹介')}</div>
  <div class="prof">
    <p class="prof__role">OFF THE MAT 主宰</p>
    <h3>ノーマン 英代</h3>
    <p class="prof__txt">姫路市を拠点に、公民館やレンタルスペースでヨガクラスを開いて約20年。RYT200指導者養成コースやアーユルヴェーダの講座も行っています。<span class="nb">（※原稿待ち）</span></p>
  </div>
  <div class="acc">
    <button class="acc__btn" aria-expanded="false" aria-controls="acc-career">資格・経歴を見る<i class="pm"></i></button>
    <div class="acc__panel" id="acc-career"><ul class="acc__list"><li>全米ヨガアライアンス E-RYT（※要確認）</li><li>RYT200 指導者養成コース主宰</li><li>アーユルヴェーダ講座 講師</li><li>HORACグランフロント大阪クリニック <span style="display:inline-block">ワークショップ講師</span></li></ul></div>
  </div>
  <h3 class="hh team__h">クラスを担当する講師</h3>
  <ul class="team">{''.join(f'<li><b>{n}</b>{c}</li>' for n, c in TEACHERS)}</ul>
</section>

<section class="sec bg-kinari" id="faq">
  {hh('よくあるご質問')}
  <div class="faq">{''.join(f'<div class="faq__item"><button class="faq__q" aria-expanded="false"><span>{q}</span><i class="pm"></i></button><div class="faq__a"><p>{a}</p></div></div>' for q, a in FAQ)}</div>
</section>

<section class="sec" id="place">
  {hh('開催会場')}
  <img class="wide wide--temple" src="../img/n/temple.webp" alt="雲松寺" loading="lazy">
  <ul class="places">{''.join(f'<li><div><h3>{n}</h3><p>{d}</p></div><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(q)}" {EXT} aria-label="MAP {n}の地図を開く">MAP</a></li>' for n, d, q in PLACES)}</ul>
</section>

<section class="sec bg-asa" id="column">
  {hh('コラム')}
  <div class="cols">
    <a class="col" href="#column"><img src="../img/n/ayurveda.webp" alt="" loading="lazy"><div><time>2026.12.10</time><h3>冬の養生と<br>アーユルヴェーダ</h3></div></a>
    <a class="col" href="#column"><img src="../img/n/korea.webp" alt="" loading="lazy"><div><time>2026.11.26</time><h3>瞑想を、<br>暮らしの道具に</h3></div></a>
    <a class="col" href="#column"><img src="../img/n/dune-wide.webp" alt="" loading="lazy"><div><time>2026.11.12</time><h3>ヨガの学びを<br>はじめる前に</h3></div></a>
  </div>
  <div class="btns">{btn('#column','コラムをもっと読む','line',False)}</div>
</section>

<section class="sec">
  {hh('日々の様子')}
  <div class="ig">{''.join(f'<a href="{IG}" {EXT}><img src="../img/n/ig-{i}.webp" alt="Instagramの投稿" loading="lazy"></a>' for i in (1, 2, 3, 4))}</div>
  <div class="btns">{btn(IG,'@offthematjapan をフォロー','line')}</div>
</section>

<section class="final">
  <div class="final__top"><img src="../img/n/tatami.webp" alt="" loading="lazy"><p class="final__ja"><span>まずは一度、</span><span>体験レッスンへ。</span></p></div>
  <div class="final__in">
    <p>クラス選びに迷ったら、公式LINEやメールでお気軽にご相談ください。</p>
    <div class="btns">{btn(RES,'体験レッスンを予約する')}{btn(LINE,'公式LINEで相談する','line')}</div>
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
<script src="../js/main.js?v={V}" defer></script>
</body>
</html>
'''
h, b = bhtml.split('<body', 1)
bhtml = h + '<body' + re.sub(r'(<(?:p|dd|h3|button)(?: [^>]*)?>(?:[^<]*<br>)*)([^<>\n]+)(</(?:p|dd|h3|button)>)', keep, b)
BIMG = {f[:-5] for f in os.listdir(os.path.join(ROOT, 'b', 'img'))}  # B案用に仕上げた写真（_tools/grade_b.py）があればそちらを使う
bhtml = re.sub(r'\.\./img/n/([\w-]+)\.webp', lambda m: f'img/{m[1]}.webp' if m[1] in BIMG else m[0], bhtml)
bhtml = re.sub(r'(img/[\w/-]+\.(?:webp|png))(?=")', lambda m: f'{m.group(1)}?v={V}-{VB}', bhtml)
open(os.path.join(ROOT, 'b', 'index.html'), 'w', encoding='utf-8').write(bhtml)
print('b ok', len(bhtml))
