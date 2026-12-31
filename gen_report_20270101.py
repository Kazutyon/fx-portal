# -*- coding: utf-8 -*-
"""FX日報 2027-01-01（金）生成スクリプト"""
import glob, os, datetime

TODAY = '2027-01-01'
WEEKDAY = '金'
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

# 12/31の終値（NY時間の引け）
UJ = '162.97'

HERO_SUB = ('今日1/1（金）は元日で、為替市場は1/4（月）07:00まで開かない。'
            '昨日12/31（木）は、米国がイランへの攻撃再開を検討しているとの報道で原油と米金利が急に上がり、ドルが全面的に買われた。'
            '週明けは、2025年3月以来の安値にあるユーロドルの戻りを売る。')

SUMMARY_H3 = '今日は取引できない。1/4（月）はユーロドルの戻りだけを売る'

SUMMARY_P = ('昨日のドル高には、はっきりした理由がある。原油高で物価がまた上がるとの見方が広がり、米国の利上げが続くと考えられたからである。'
             'この流れに乗るなら、ドルの相手はユーロがよい。'
             'ドル円は163円の手前で円買い介入が警戒され、買っても上が狭い。ユーロ円は、ドル円の上げに引っ張られて下げが鈍い。'
             'ユーロドルなら介入の心配が小さく、下向きの流れにそのまま乗れる。'
             'ただし休みの3日間に攻撃の有無が決まれば、週明けは値が飛んで始まる。寄り付きでは売らず、戻りを待つ。')

TOP_PAIR_H3 = 'EUR/USD 🇪🇺🇺🇸'
TOP_PAIR_P = ('1/4（月）の計画である。'
              '入る条件は、16:00以降に1.0575〜1.0600ドルまで戻り、15分足が陰線で確定すること。'
              '降りる場所は、昨日の安値1.0537ドルで半分、残りは1.0500ドルである。'
              'やめる条件は、昨日の高値1.0611ドルを上に抜けること。損切りの注文は1.0615ドルに、入ると同時に置く。'
              '週明けが1.0611ドルより上で始まったら、この計画は使わない。'
              '4時間足デイトレ適性は12ペア中5位（12/31 09:33時点、スコア38・見送り）と高くない。枚数はいつもの半分にする。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow)'
RISK_P = ('理由は、3日間取引できない間に大きなニュースが出やすいことである。'
          'トランプ大統領はイランへの攻撃再開を検討しており、最終決定はまだしていない。どちらに決まっても、1/4（月）07:00は値が飛んで始まる。'
          '損切りの注文を置いていても、その値段では約定しない。'
          'VIXは17.67（+0.84）に上がり、米国株は4日続けて下げた。')

KEY_COUNT = '0件'
KEY_P = ('元日のため、注目度の高い経済指標の発表はない。FRB高官の講演の予定もない。'
         '次の大きな発表は、1/6（水）00:00の米ISM製造業景況指数と、1/8（金）22:30の米雇用統計である。')

CAL = [
    ('終日', '🇯🇵 日', '休場（元日）', '—', '—', '—'),
    ('終日', '🇺🇸 米', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇬🇧 英', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇪🇺 欧', '独・仏・伊 休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇨🇭 瑞', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇨🇦 加', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇦🇺 豪', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇳🇿 NZ', '休場（ニューイヤーズデー）', '—', '—', '—'),
    ('終日', '🇨🇳 中', '休場（元旦）', '—', '—', '—'),
]

CAL_NOTE = ('※ 本日は経済指標の発表予定がないため、休場の一覧を掲載。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。'
            'FRBの公式予定表では、1/1（金）に講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li><strong>休場</strong>：日本、米国、英国、ユーロ圏、スイス、カナダ、オーストラリア、ニュージーランド、中国など、世界の主要市場。</li>
              <li><strong>為替の取引</strong>：1/4（月）07:00に再開する。FX会社によって数分から20分ほど違うので、使っている会社の時間を確かめる。</li>
              <li>1/4（月）はニュージーランドが休場。日本と米国の株式市場は開く。</li>'''

POINTS_LIST = '''              <li>1/1（金）は経済指標の発表なし。</li>
              <li>1/6（水）00:00 🇺🇸 ISM製造業景況指数（12月）、JOLTS求人件数（11月）</li>
              <li>1/6（水）22:15 🇺🇸 ADP雇用統計（12月）</li>
              <li>1/8（金）00:00 🇺🇸 ISM非製造業景況指数（12月）</li>
              <li>1/8（金）22:30 🇺🇸 雇用統計（12月）</li>'''

OTHER_POINTS = f'''              <li><strong>イランへの攻撃再開</strong>：見るのは、1/4（月）07:00までに攻撃が始まるかどうかである。始まれば原油と米金利がさらに上がり、ドルが買われる。見送りがはっきりすれば昨日の動きが巻き戻され、ユーロドルは上に飛んで始まる。</li>
              <li><strong>ドル円の節目</strong>：上は昨日の高値162.99円と節目の163.00円、その上が7/29の安値163.23円。下は12/30（水）の高値162.79円、昨日の安値162.22円、12/30（水）の安値162.05円。{UJ}円は高値のすぐ下で、介入が入ったときの下げが速い。買わない。</li>
              <li><strong>対中半導体の規制法</strong>：米国時間1/1に、大統領の署名なしで成立する。12/30（水）には中国車を15年間締め出す法律も署名された。中国が対抗措置を出せば、中国との貿易が多いオーストラリアの豪ドルが売られる。</li>
              <li><strong>米国の銅関税</strong>：輸入する精製銅への15%の関税が、米国時間1/1から始まる。2028年には30%に上がる。米国の物価を押し上げるため、利上げの見方を強め、ドルを支える。</li>
              <li><strong>FRB高官の発言</strong>：1/4（月）22:00にバー理事、1/5（火）04:30にクック理事が討論会に出る。どちらも議題はAIで、利上げの材料には数えない。</li>'''

MARKET_ENV = ('<strong>数値は12/31（木）の終値または引け前後の値。</strong>'
              '<strong>米国債利回り</strong>：10年債5.20%前後（+0.13）、2年債4.98%前後（+0.13）。2年債は2024年以来の高さである。'
              '<strong>ドルインデックス（DXY）</strong>：107台（要確認）。年初来の高値を更新した。'
              '<strong>VIX</strong>：17.67（+0.84）。'
              '<strong>株式</strong>：ダウ49,520.78ドル（-441.73）、S&amp;P500 7,265.61（-65.83）、ナスダック24,493.17（-236.65）。3指数とも4日続落。CME日経平均先物は60,250円で、1/4（月）の東京株は安く始まる位置にある。'
              '<strong>原油</strong>：WTI 2月限は80.87ドル（+4.51、+5.9%）。'
              '<strong>金</strong>：NY金先物2月限は3,596.70ドル（+63.10）。'
              '<br><br><strong>政策金利：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '次の会合は1/22（金）の日銀で、FRBとBOCは米国時間1/27（水）に続く。'
              '<br><br><strong>地合い：</strong> ドルがいちばん強く、ユーロが最も弱い。'
              'ドルを支えるのは原油高と米金利の上昇である。中東の緊張が解けると、この二つが同時に崩れる。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア38・見送り（5位）。ADX20.1、5日ADR 44.4pips（5年比65%）、4H方向は下降。4日続けて下げ、1.0542ドルと安値圏で引けた。1.0575〜1.0600ドルへの戻りを売り、1.0537ドルと1.0500ドルで利益を確定する。1.0611ドルを超えたら売りをやめる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア42・見送り（4位）。ADX20.9、5日ADR 80.1pips（5年比68%）、4H方向は下降。171.51円まで下げて年初来安値を更新したが、ドル円の上げに支えられて171.79円で引けた。介入が入れば大きく下げるが、入らなければ動きが鈍い。ユーロドルの売りと同時には持たない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア32・見送り（7位）。ADX14.9、5日ADR 56.5pips（5年比66%）、4H方向は下降。2025年3月以来の安値を付けた。向きはユーロドルと同じだが、英国は2月の利上げが有力視され、売る理由がユーロより弱い。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア33・見送り（6位）。ADX26.1、5日ADR 54.1pips（5年比48%）、4H方向はレンジ。昨日は162.99円まで上げ、7/30以来の高値を付けた。163円の手前は介入が怖く、売れば米金利の上昇に逆らう。取引しない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>'''

RANK_NOTE = ('※ 本日は取引がないため、1/4（月）の優先順を掲載。'
             '4時間足ランキングは本日分が未更新のため、2026/12/31 09:33 JST生成分のスコアを使用した。昨日の日中以降のドル高は反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-31 木'

REVIEW_LEAD = ('年内最後の取引は、ドルの全面高で終わった。'
               'ユーロドルは4日続けて下げ、ドル円は前日の下げを取り戻した。'
               f'終値はドル円{UJ}円（前日比+54銭）、ユーロドル1.0542ドル（-0.0056ドル）、ユーロ円171.79円（-38銭）である。')

TOPICS = [
    ('【トピック1】大晦日になぜドルが急に買われたのか（ドル円 高値162.99円・安値162.22円）',
     'トランプ大統領がイランへの大規模な攻撃の再開を検討していると報じられ、原油が5.9%上がったからである。'
     '原油が上がれば米国の物価も上がり、利上げが続きやすくなる。'
     '精製銅への15%の関税も重なり、2027年の利上げ回数の見方は2回から3回へ傾いた。'
     '米10年債利回りは5.07%台から5.20%前後まで上がり、金利の高いドルに買いが集まった。'
     '22:30の米新規失業保険申請件数は18.8万件（予想19.0万件）と雇用の底堅さを示し、ドル買いを後押しした。'),
    ('【トピック2】ユーロドルはなぜ戻しても売られたのか（ユーロドル 高値1.0611ドル・安値1.0537ドル）',
     '戻りを支える材料が、米金利の上昇より弱かったからである。'
     'ロンドン時間の序盤に1.0555ドルまで下げた後、中国が人民元の目安となる通貨の組み合わせでユーロの比率を上げると発表し、1.06ドル台を回復した。'
     'しかしNY時間に米金利がもう一段上がると買いは続かず、2025年3月以来の安値を更新した。'),
    ('【トピック3】ドル円はなぜ163円に届かなかったのか',
     '163円の手前で、円買い介入への警戒が強まったからである。'
     '注文の薄い時間に介入が入れば下げは速く、オプション市場では急落に備える費用が小幅に上がった。'
     '昨日の日報で挙げたユーロ円の売りは、入る条件の172.45円に対して戻りが172.42円で止まり、出番がなかった。その後は171円台後半まで下げている。'),
]

HANDOVER = ('1/4（月）への引継ぎ：ユーロドルは1.0542ドルと安値圏で引け、下向きの流れが続いている。'
            '07:00の寄り付きでは売らず、16:00以降の1.0575〜1.0600ドルへの戻りだけを売る。'
            'ドル円は163円の手前では買わない。'
            '休みの間は、イランへの攻撃が始まったかどうかだけを確かめる。')

cal_rows = '\n'.join(
    f'            <tr><td>{t}</td><td>{c}</td><td>{n}</td><td>{r}</td><td>{fc}</td><td>{pv}</td></tr>'
    for t, c, n, r, fc, pv in CAL)

topics_html = '\n'.join(
    f'''          <div class="topic">
            <div class="topic-title">{title}</div>
            {body}
          </div>''' for title, body in TOPICS)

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
        <h3>{SUMMARY_H3}</h3>
        <p>{SUMMARY_P}</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>{TOP_PAIR_H3}</h3>
        <p>{TOP_PAIR_P}</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:{RISK_COLOR}">{RISK_H3}</h3>
        <p>{RISK_P}</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>{KEY_COUNT}</h3>
        <p>{KEY_P}</p>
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
{HOLIDAY_LIST}
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">📌 必見経済指標・イベント（時刻順）</div>
            <ul class="points-list">
{POINTS_LIST}
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
{OTHER_POINTS}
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
          {MARKET_ENV}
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
{RANK_ROWS}
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">{RANK_NOTE}</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 {REVIEW_DATE}）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>{REVIEW_LEAD}</p>
{topics_html}
          <div class="handover">
            <strong>{HANDOVER}</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">{CAL_NOTE}</p>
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

# 6-3b 用に前日振り返り・一言まとめの本文を書き出す
import re
mine = '\n'.join([SUMMARY_H3, SUMMARY_P, REVIEW_LEAD] + [t + '\n' + b for t, b in TOPICS] + [HANDOVER])
with open('/tmp/mine.txt', 'w', encoding='utf-8') as f:
    f.write(mine)
print(f'reports/{TODAY}.html written ({len(html)} chars)')
