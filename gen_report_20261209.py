# -*- coding: utf-8 -*-
"""FX日報 2026-12-09（水）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-09'
WEEKDAY = '水'
DAYS = ['月', '火', '水', '木', '金', '土', '日']

# サイドバー用アーカイブ（今日を除く直近10件）
files = sorted(glob.glob('reports/*.html'), reverse=True)
files = [f for f in files if os.path.basename(f) != f'{TODAY}.html'][:10]
archive_items = ''
for f in files:
    name = os.path.basename(f).replace('.html', '')
    d = datetime.date.fromisoformat(name)
    archive_items += f'<li><a href="{name}.html">{name}（{DAYS[d.weekday()]}）</a></li>\n'

ICON_GRID = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/></svg>'
ICON_DOC = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="12" y2="17"/></svg>'
ICON_CHART = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><polyline points="7 16 11 11 15 14 19 7"/></svg>'
ICON_TOOL = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/><circle cx="8" cy="6" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="11" cy="18" r="2"/></svg>'
ICON_INFO = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
ICON_SHIELD = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
ICON_MAIL = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22 6 12 13 2 6"/></svg>'


HERO_SUB = ('12/8（火）のドル円は、東京朝の160.15円から買い戻され、エヌビディアを巡る警戒が和らいで米株が戻ると160.85円まで上げ、160.78円で終えた。'
            '12/9（水）は10:00のRBNZと23:45のBOCが利上げを決める見込みで、FOMCの結果は12/10（木）04:00に出る。')

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('03:00', '🇺🇸 米', '10年債入札（390億ドル）（発表済み・最高落札利回り4.977%、応札倍率2.64倍）', 'S', '—', '—'),
    ('06:30', '🇺🇸 米', 'API週間石油在庫（発表済み）（要確認）', '低', '—', '—'),
    ('08:00', '🇰🇷 韓', '第3四半期GDP（確報値）前年比（要確認）', '低', '+3.4%', '+3.4%'),
    ('08:50', '🇯🇵 日', 'マネーストックM2（11月）前年比', '低', '+1.7%（要確認）', '+1.7%'),
    ('10:00', '🇳🇿 NZ', 'RBNZ政策金利発表・声明・金融政策報告', '◎', '3.00%（0.25%利上げ）', '2.75%（据え置き）'),
    ('10:30', '🇨🇳 中', '消費者物価指数（11月）前年比', '○', '+0.6%', '+0.7%'),
    ('10:30', '🇨🇳 中', '生産者物価指数（11月）前年比', '○', '+5.2%（+5.3%の見方あり・要確認）', '+5.7%'),
    ('11:00', '🇳🇿 NZ', 'ブレマンRBNZ総裁 記者会見', '◎', '要人発言', '—'),
    ('15:00', '🇯🇵 日', '工作機械受注（11月・速報値）前年比', '×', '—', '+42.5%'),
    ('16:00', '🇩🇪 独', '貿易収支（10月）', '×', '+164億ユーロ（+167億ユーロの見方あり・要確認）', '+156億ユーロ'),
    ('17:00', '🇧🇷 伯', 'FIPE消費者物価指数（週次）（要確認）', '低', '—', '+0.47%'),
    ('18:10', '🇪🇺 欧', 'ラガルドECB総裁 発言（FTのイベントでのインタビュー）', '◎', '要人発言', '—'),
    ('19:00', '🇬🇧 英', 'ブリーデンMPC委員 発言（要確認）', '低', '要人発言', '—'),
    ('21:00', '🇺🇸 米', 'MBA住宅ローン申請指数（要確認）', 'C', '—', '-3.6%'),
    ('21:00', '🇧🇷 伯', '自動車販売台数（11月）（要確認）', '低', '—', '26.55万台'),
    ('23:45', '🇨🇦 加', 'BOC政策金利発表・声明', '◎', '2.75%（0.25%利上げ）', '2.50%（0.25%利上げ）'),
    ('24:00', '🇺🇸 米', '中古住宅販売件数（11月）', 'A', '365万件（368万件の見方あり・要確認）', '375万件'),
    ('24:00', '🇺🇸 米', '卸売在庫（10月・確報値）前月比', 'C', '+0.9%（+0.8%の見方あり・要確認）', '+0.9%'),
    ('24:30', '🇨🇦 加', 'マックレムBOC総裁 記者会見', '◎', '要人発言', '—'),
    ('24:30', '🇺🇸 米', 'EIA週間原油在庫', 'BB', '+150万バレル（要確認）', '+328.8万バレル'),
    ('27:00', '🇩🇪 独', 'ナーゲル独連銀総裁 発言', '△', '要人発言', '—'),
    ('28:00', '🇺🇸 米', 'FOMC政策金利発表・声明（誘導目標の上限）', 'SS', '4.25%（0.25%利上げ）', '4.00%（据え置き）'),
    ('28:00', '🇺🇸 米', 'FOMC経済・金利見通し（SEP・ドットチャート）', 'SS', '—', '—'),
    ('28:30', '🇺🇸 米', 'ウォーシュFRB議長 記者会見', 'SS', '要人発言', '—'),
    ('30:30', '🇧🇷 伯', 'ブラジル中銀 政策金利（セリック）発表（要確認）', '低', '13.75%', '13.75%'),
    ('30:30', '🇺🇸 米', 'API週間石油在庫（要確認）', '低', '—', '—'),
    ('30:45', '🇳🇿 NZ', '訪問者数（11月）前月比（要確認）', '低', '—', '+2.6%'),
]

cal_rows = '\n'.join(
    f'            <tr><td>{t}</td><td>{c}</td><td>{n}</td><td>{r}</td><td>{fc}</td><td>{pv}</td></tr>'
    for t, c, n, r, fc, pv in CAL)

html = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FX日報 {TODAY}（{WEEKDAY}） | AUXEN FX Portal</title>
<link rel="stylesheet" href="../style.css">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../assets/logo.svg">
<script data-goatcounter="https://auxen.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script src="https://cdn.jsdelivr.net/npm/twemoji@14.0.2/dist/twemoji.min.js" crossorigin="anonymous"></script>
<script>document.addEventListener('DOMContentLoaded',function(){{twemoji.parse(document.body,{{folder:'svg',ext:'.svg',base:'https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/'}});}});</script>
</head>
<body class="report-page">

<header class="mobile-header">
  <a href="../index.html" class="mobile-brand">
    <img src="../assets/logo.svg" alt="AUXEN">
    <span>
      <strong>AUXEN</strong>
      <em>FX Research Lab</em>
    </span>
  </a>
  <a href="#report-menu" class="mobile-menu-button" aria-label="日報メニュー">
    <span></span><span></span><span></span>
  </a>
</header>

<section class="mobile-report-hero">
  <p class="eyebrow">AUXEN FX PORTAL — AI Daily Report</p>
  <h1>FX日報 {TODAY}（{WEEKDAY}）</h1>
  <p>{HERO_SUB}</p>
</section>

<nav class="mobile-report-jump-grid" id="report-menu" aria-label="日報メニュー">
  <a href="#summary"><span>一言まとめ</span><strong>今日の方向</strong></a>
  <a href="#points"><span>注目ポイント</span><strong>重要イベント</strong></a>
  <a href="#ranking"><span>通貨ランキング</span><strong>優先通貨</strong></a>
  <a href="#calendar"><span>重要指標</span><strong>本日の予定</strong></a>
  <a href="#review"><span>前日振り返り</span><strong>流れ確認</strong></a>
  <a href="../index.html"><span>ポータル</span><strong>トップへ</strong></a>
</nav>

<div class="app">

  <!-- Sidebar -->
  <aside class="sidebar">
    <div class="brand">
      <div class="logo"><img src="../assets/logo.svg" alt="AUXEN"></div>
      <div>
        <h1>AUXEN</h1>
        <p>FX Research Lab</p>
      </div>
    </div>

    <nav class="side-nav">
      <span class="nav-section">メイン</span>
      <a href="../index.html">{ICON_GRID}ダッシュボード</a>
      <a href="#" class="active">{ICON_DOC}日報</a>
      <a href="../archive.html">{ICON_CHART}アーカイブ</a>
      <span class="nav-section">ツール・販売</span>
      <a href="../index.html#tools">{ICON_TOOL}トレードインジケーター</a>
      <span class="nav-section">サイト情報</span>
      <a href="../about.html">{ICON_INFO}About</a>
      <a href="../disclaimer.html">{ICON_SHIELD}免責事項</a>
      <a href="../contact.html">{ICON_MAIL}お問い合わせ</a>
    </nav>

    <div style="margin-top:28px; padding-top:20px; border-top:1px solid var(--line);">
      <p style="font-size:11px;color:var(--muted);margin:0 0 10px;letter-spacing:.06em;text-transform:uppercase;">過去のレポート</p>
      <ul class="archive-list">
{archive_items}      </ul>
    </div>
  </aside>

  <!-- Main -->
  <main class="main">

    <header class="hero">
      <div>
        <p class="eyebrow">AUXEN FX PORTAL — AI Daily Report</p>
        <h2>FX日報 {TODAY}（{WEEKDAY}）<span class="badge-live">最新</span></h2>
        <p class="sub">{HERO_SUB}</p>
      </div>
      <div class="date-card">
        <span>Report Date</span>
        <strong>{TODAY}</strong>
        <em>{WEEKDAY}</em>
      </div>
    </header>

    <div class="summary-grid" id="summary">
      <div class="card highlight">
        <p class="label">一言まとめ</p>
        <h3>米株の反発でドル円は160円台後半へ戻し、FOMC待ちの小動き。12/9（水）は10:00のRBNZと23:45のBOCが利上げを決め、FOMCの結果は12/10（木）04:00に出る</h3>
        <p>昨日は、東京朝の安値から買い戻しが続き、エヌビディアを巡る警戒が和らいで米株が戻ると円が売られた一日だった。今日の一つ目の分かれ道は10:00のRBNZで、0.25%の利上げは織り込み済み。声明と金利見通しが来年の追加利上げに含みを残せば、20日移動平均線を大きく下回るNZドル円と豪ドル円に買い戻しが入る。利上げの打ち止めをにじませれば、オセアニア通貨の売りが続き、豪ドル円は104.39円（11/25の安値）を試す。二つ目は23:45のBOCで、利上げはほぼ確実視されており、マックレム総裁が来年の追加利上げに前向きならカナダドル買い、慎重ならカナダドル売りに傾く。三つ目は12/10（木）04:00のFOMCで、2027年末の金利見通しの中央値が年3回以上の利上げを示せば、ドル円は161.00〜161.50円を試すが、161円台は介入への警戒が強く上げは続かない。年2回にとどまれば、利上げの織り込みが巻き戻されて160.15円（12/8の安値）を割り、160円ちょうどを試す。日中のドル円は160.15〜160.98円の間にとどまりやすく、FOMCの前に持ち高を軽くしておく。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>AUD/JPY 🇦🇺🇯🇵</h3>
        <p>4時間足デイトレ適性は2位（12/8 15:29時点、スコア69・適、ADX27.7、方向は下降）。5日ADRは89.3pipsで5年平均並み（100%）。昨日のRBAは4.85%で据え置き、声明は「金融環境を一定期間引き締めることが適切」とし、ブロック総裁も「仕事は完了していない」と述べた。それでも豪ドルは対ドルで0.6550ドルと約1年ぶりの安値をつけ、戻りは0.6573ドルまでにとどまった。タカ派の文言でも買いが続かず、豪ドルの売りの流れは崩れていない。豪ドル円は21日移動平均線が上値を抑えており、15分・30分足で戻りの陰線が出たら売り、104.39円（11/25の安値）を目安にする。10:00のRBNZがタカ派でオセアニア通貨が買われる場面は、106.12円（一目均衡表の転換線）を超えない限り戻り売りの機会とする。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--yellow,#f1c40f)">HIGH</h3>
        <p>12/9（水）10:00のRBNZ、23:45のBOC、12/10（木）04:00のFOMCと、3つの中銀が続けて利上げを決める見込み。FOMCでは0.25%の利上げはほぼ織り込まれ、0.50%の大幅利上げの織り込みは5%程度。焦点は2027年末の金利見通しの中央値と、0.50%の利上げを主張する反対票の数で、04:30からウォーシュ議長の会見がある。ドル円は介入への警戒が強い161円のすぐ下にあり、FOMC後の急な値動きには当局の動きが重なりやすい。ドル円1週間物の予想変動率は7.49%まで下がり、FOMCを前にオプションの売りが続いている。米国のつなぎ予算は米国時間12/11（金）いっぱいで期限を迎える。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>11件</h3>
        <p>NZ RBNZ政策金利(10:00)、中 CPI・PPI(10:30)、NZ ブレマン総裁 会見(11:00)、欧 ラガルド総裁 発言(18:10)、加 BOC政策金利(23:45)、米 中古住宅販売件数(24:00)、加 マックレム総裁 会見(24:30)、米 FOMC政策金利・SEP(28:00)、米 ウォーシュ議長 会見(28:30)。</p>
      </div>
    </div>

    <div class="content-grid">

      <div class="panel" id="points">
        <div class="panel-head">
          <h3>⚔️ 今日の注目ポイント</h3>
          <span>経済指標・イベント</span>
        </div>
        <div class="report-body">
          <div class="points-block">
            <div class="block-title">🚫 本日の市場休場</div>
            <ul class="points-list">
              <li>なし。主要市場はすべて通常取引。</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">📌 必見経済指標・イベント（時刻順）</div>
            <ul class="points-list">
              <li>10:00 🇳🇿 NZ RBNZ政策金利発表・声明 予想3.00%（0.25%利上げ）・前回2.75%（◎）</li>
              <li>10:30 🇨🇳 中 消費者物価指数（11月）予想+0.6%・前回+0.7%／生産者物価指数 予想+5.2%・前回+5.7%（○）</li>
              <li>11:00 🇳🇿 NZ ブレマンRBNZ総裁 記者会見（◎）</li>
              <li>18:10 🇪🇺 欧 ラガルドECB総裁 発言（◎）</li>
              <li>23:45 🇨🇦 加 BOC政策金利発表・声明 予想2.75%（0.25%利上げ）・前回2.50%（◎）</li>
              <li>24:00 🇺🇸 米 中古住宅販売件数（11月）予想365万件・前回375万件（A）</li>
              <li>24:30 🇨🇦 加 マックレムBOC総裁 記者会見（◎）</li>
              <li>28:00 🇺🇸 米 FOMC政策金利発表・声明 予想4.00〜4.25%（0.25%利上げ）（SS）</li>
              <li>28:00 🇺🇸 米 FOMC経済・金利見通し（SEP）（SS）</li>
              <li>28:30 🇺🇸 米 ウォーシュFRB議長 記者会見（SS）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>米国：FOMCの焦点は2027年の金利見通し</strong>：今会合での0.25%の利上げはほぼ完全に織り込まれ、短期金融市場は2027年に2回程度の追加利上げを見込んでいる。ドットチャートの2027年末の中央値が4.125%（2回）にとどまるか、4.375%（3回以上）に上がるかが分かれ目になる。来年前半に2回上げ、後半は利下げに転じるとの見方も出ている。ウォーシュ議長は先行きの金利の示唆に消極的で、会見では1月の連続利上げへの質問をかわすとの見方が多い。12/10（木）22:30の11月CPIのほうが、利上げの道筋を決める材料として重いとの声もある。昨日の10年債入札は最高落札利回り4.977%と入札前の取引水準4.986%を下回り、応札倍率は2.64倍（前回2.46倍）と需要が強かった。</li>
              <li><strong>NZドル：RBNZは前回の据え置きから利上げへ</strong>：10:00に2.75%から3.00%への利上げが見込まれる。NZドル円は20日移動平均線を0.92%下回り、豪ドル円と並んで主要通貨で最も売られている。利上げは織り込み済みのため、値動きを決めるのは金融政策報告の金利見通しと11:00のブレマン総裁の会見。売りが積み上がっている分、追加利上げに前向きな内容には買い戻しが大きく出る。</li>
              <li><strong>カナダドル：BOCは2会合連続の利上げへ</strong>：23:45に2.50%から2.75%への利上げがほぼ確実視されている。10月のCPIは前年比3.1%と目標の2%を大きく上回り、1〜3%の許容範囲も超えた。第3四半期GDPは2.2%増と予想と中銀自身の見通しを上回り、11月の雇用者数も4か月ぶりに増えた。マックレム総裁はエネルギー高に伴う値上げの広がりを警戒している。一方でガソリン価格は下がり、住宅市場も低迷しており、来年の追加利上げにどこまで前向きかが焦点。昨日のNYでドルカナダは1.4250カナダドル、カナダ円は112.84円。</li>
              <li><strong>ユーロ：ECBは来週の利上げが固まりつつある</strong>：レーンECB専務理事は、来週の利上げはイラン情勢によるエネルギー高への適切な対応になると述べた。次期総裁候補のデコス氏の発言は、ラガルド総裁が2月に退任した後も金融政策の基本路線が続くことを示すと受け止められた。米大手証券のエコノミストは、来週の利上げを今回の引き締め局面で3回目かつ最後とみつつ、来年3月の4回目も残るとしている。一方、10月の独鉱工業生産は前月比-2.8%と予想外に落ち込んだ。18:10のラガルド総裁の発言が利上げの継続に触れれば、ユーロは1.0878ドル（12/7の高値）を試す。</li>
              <li><strong>円・ポンド：介入警戒と来週の会合</strong>：日銀は12/18（金）の会合で1.25%から1.50%への利上げが見込まれ、ドル円の161円台では介入への警戒が強い。昨日の第3四半期GDP改定値は前期比-0.2%（年率-0.8%）と速報値から下方修正されたが、東京では株高による円売りが優勢になった。ポンドドルは1.3016ドルと1.30ドルの上で引け、ポンド円は209.21円と21日移動平均線（209.40円付近）の手前にある。英国の材料は12/11（金）の10月GDPと12/17（木）の英中銀会合。</li>
            </ul>
          </div>
        </div>
      </div>

      <div class="panel" id="ranking">
        <div class="panel-head">
          <h3>🌏 今日の市場環境</h3>
          <span>地合い・センチメント</span>
        </div>
        <div class="report-body" style="margin-bottom:20px;">
          <strong>米国債利回り</strong>：NY午後2時台で10年債4.99%（前日比ほぼ変わらず）、2年債4.81%（+0.02）、30年債5.35%（-0.01）。10年債は貿易収支と労働コストの発表後に一時4.96%台まで下げ、5%を割った。10年債入札は最高落札利回り4.977%、応札倍率2.64倍、間接入札者の比率73.4%。<strong>ドル指数</strong>：NY午後2時台で104.74（+0.09）。ロンドンでここ2日のドル安に調整が入り、104.94まで上げた。<strong>金</strong>：NY金先物は3,792.90ドル（+8.10）。<strong>原油</strong>：WTI先物は81.94ドル（+0.35）。<strong>株式</strong>：バンス副大統領がエヌビディアのフアンCEOは捜査対象ではないと明らかにし、AI関連株が買い戻された。ダウは4営業日ぶり、ナスダックは3営業日ぶりに反発（終値はダウ50,738.80ドル（+318.19）、ナスダック24,026.11（+200.07）・要確認）。半導体株指数はNY午後2時台で-0.49%と戻りが鈍い。欧州株は続落し、FTSE100は10,951.74（-25.19）、DAXは25,758.99（-40.37）。日経平均先物は夜間取引で通常取引の終値より330円安い59,600円。<br><br><strong>政策金利（12/8のRBA据え置きを反映）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBNZ 12/9（水）10:00、BOC 12/9（水）23:45、FOMC 12/10（木）04:00、SNB 12/10（木）、ECB・BOE 12/17（木）、日銀 12/18（金）。<br><br><strong>今週の焦点：</strong> 12/9（水） RBNZ・中国CPI/PPI・ラガルド総裁の発言・BOC、12/10（木） 04:00 FOMCの結果・04:30 ウォーシュ議長の会見・SNB・22:30 米CPI・米30年債入札、12/11（金） 英GDP・米国のつなぎ予算の期限（米国時間）。
        </div>

        <div class="panel-head" style="margin-top:4px;">
          <h3>🏆 通貨ランキング</h3>
          <span>本日の優先順</span>
        </div>
        <table class="fx-table">
          <thead>
            <tr><th>ランク</th><th>ペア</th><th>4H</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア69・適（2位）。ADX27.7、5日ADR 89.3pips（5年比100%）、4H方向は下降。RBAのタカ派の声明でも豪ドルは買われず、豪ドル円は105.3円前後で21日移動平均線に上値を抑えられている。15分・30分足で戻りの陰線が出たら売り、104.39円（11/25の安値）が目安。10:00のRBNZで買い戻しが出ても、106.12円を超えるまでは売りの流れとみる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア79・適（1位）。ADX34.9と11ペアで最も強いトレンド、5日ADR 110.8pips（5年比102%）、4H方向は上昇。RBAが据え置いて豪ドルが約1年ぶりの安値圏にある一方、ECBは12/17の利上げの見方が強く、金融政策の向きの差がユーロ買い・豪ドル売りを支える。15分・30分足の押し目で陽線が出たら買う。10:00のRBNZでオセアニア通貨が買い戻される場面と、18:10のラガルド総裁の発言の前後は、押し目を待つ時間とする。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア56・候補（3位）。ADX17.5、5日ADR 60.0pips（5年比101%）、4H方向は上昇。昨日は0.8537〜0.8562フランで動き、0.8555フランで引けた。0.8537フランを保てば15分・30分足の陽線で押し目を買い、割れれば見送る。SNBの会合は12/10（木）で、FOMCの結果が出る12/10（木）04:00の前に手仕舞う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア53・候補（4位）。ADX25.5、5日ADR 47.5pips（5年比80%）、4H方向は下降。RBAの発表直後に0.6550ドルと約1年ぶりの安値をつけ、戻りは0.6573ドルまで。0.6573ドルの手前で15分・30分足の陰線が出たら売り、0.6550ドルを割れば下げが加速する。RBNZがタカ派で0.6573ドルを明確に超えれば見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア35・見送り（9位）。ADX17.2、5日ADR 83.5pips（5年比74%）、4H方向はレンジ。昨日は160.15〜160.85円で動き、160.78円で引けた。上は161円台の介入警戒、下はFOMCでの利上げの見方に挟まれ、日中は160.15〜160.98円を抜けるまで手を出さない。FOMC後に161円台へ上げても、介入への警戒から高値は追わない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/12/08 15:29 JST生成分のスコアを使用した。昨日の欧米時間の値動きは反映されていない。EUR/USD（5位）・USD/CAD（6位）は判定が見送りで4H方向もレンジのため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-08 火）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は東京朝に160.15円まで下げたが、160円を前に下げ渋り、FOMCを前にした買い戻しと米株先物の反発で160.63円まで戻した。ロンドンでは米10年債利回りの小幅な上昇で160.70円まで上げ、NYではエヌビディアを巡る警戒が和らいで米株が戻ると160.85円まで上げ、160.78円で終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：RBAは据え置き、タカ派の声明でも豪ドルは戻らず（豪ドルドル 安値0.6550ドル）</div>
            RBAは政策金利を4.85%で据え置いた。声明は、中東の紛争による燃料・商品価格の高騰が国内の物価に広がっているとし、「インフレ率を目標へ持続的に戻すため、金融環境を一定期間引き締めることが適切」と述べた。ブロック総裁も「今日の決定は仕事が完了したことを意味しない」と話した。豪ドルは発表直後に0.6550ドルと約1年ぶりの安値をつけ、声明の文言で0.6573ドルまで戻したが、その後は0.6560ドル前後に押し戻された。据え置きは織り込み済みで、タカ派の文言も利上げの再開までは示さなかったため、売りの流れを変えるには足りなかった。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】ロンドン：独鉱工業生産の急減でユーロ売り、ドルは小幅高（ユーロドル 安値1.0836ドル）</div>
            FOMCを前に持ち高の調整が中心となり、ここ2日のドル安に調整が入った。10月の独鉱工業生産が前月比-2.8%と予想外に落ち込み、ユーロ円は174.57円から174.20円割れへ反落し、ユーロポンドも0.8369ポンドから0.8345ポンドへ下げた。ユーロドルは1.0836ドルまで下げた。ドル円は米10年債利回りの小幅な上昇と欧州株の下げ一服に支えられ、160.70円まで上げた。ECBの利上げの見方で支えられてきたユーロの上値を、ドイツの景気の弱さが抑えた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：エヌビディアを巡る警戒が後退し円売り（ドル円 高値160.85円）</div>
            バンス副大統領がエヌビディアのフアンCEOは捜査対象ではないと明らかにし、AI関連株が買い戻されて、リスク回避の円買いが後退した。22:30の米指標は、10月の貿易赤字が予想以上に広がり、第3四半期の労働生産性は上方修正、単位労働コストは下方修正された。インフレ圧力の緩和が意識されて米10年債利回りは一時5%を割り、ドルの上値は重くなった。ユーロドルは、レーンECB専務理事が来週の利上げはエネルギー高への適切な対応と述べたことで1.0876ドルまで戻した。ドル円は160.58円まで押した後に持ち直した。株高による円売りが、米金利の低下によるドル売りを上回った。
          </div>
          <div class="handover">
            <strong>本日（12/9水）への引継ぎ：昨日は、東京朝の安値から買い戻され、米株の反発で円が売られた一日だった。ドル円の値幅は160.15〜160.85円の70銭ほどで、FOMCを前に持ち高は大きく傾いていない。ドル円は160.78円、ユーロドルは1.0868ドル、ユーロ円は174.6円台、ポンドドルは1.3016ドル、ドルスイスは0.8555フランで引けた。豪ドルドルはRBA後の0.6550ドルの安値から0.6560ドル前後に戻したところにある。</strong>
          </div>
        </div>
      </div>

      <div class="panel full" id="calendar">
        <div class="panel-head">
          <h3>📅 本日の経済指標カレンダー（全件）</h3>
          <span>本日の主要予定</span>
        </div>
        <table class="fx-table" style="font-size:0.9em;">
          <thead>
            <tr><th>時刻(JST)</th><th>国</th><th>指標名</th><th>重要度</th><th>予想</th><th>前回</th></tr>
          </thead>
          <tbody>
{cal_rows}
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、28:00は12/10木04:00、30:45は12/10木06:45）。冬時間のため米東部時間+14時間で換算。03:00・06:30の項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
      </div>

    </div><!-- /content-grid -->

  </main>
</div>
<nav class="mobile-bottom-nav" aria-label="スマホ下部ナビ">
  <a href="../index.html">Home</a>
  <a href="#summary" class="active">日報</a>
  <a href="#calendar">指標</a>
  <a href="#report-menu">Menu</a>
</nav>
<footer class="footer">
  <div>© 2026 AUXEN FX Portal — 本サイトの情報は投資助言ではありません。FX取引はリスクを伴います。</div>
  <div class="footer-links">
    <a href="../about.html">About</a>
    <a href="../disclaimer.html">免責事項</a>
    <a href="../privacy.html">プライバシーポリシー</a>
    <a href="../terms.html">利用規約</a>
    <a href="../contact.html">お問い合わせ</a>
  </div>
</footer>
</body>
</html>
'''

with open(f'reports/{TODAY}.html', 'w', encoding='utf-8') as f:
    f.write(html)
print(f'reports/{TODAY}.html written ({len(html)} chars)')
