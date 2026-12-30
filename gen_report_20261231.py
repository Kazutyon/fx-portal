# -*- coding: utf-8 -*-
"""FX日報 2026-12-31（木）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-31'
WEEKDAY = '木'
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

# 12/30の終値（NY時間の引け）
UJ = '162.43'

HERO_SUB = ('昨日12/30（水）は円が買い戻され、ドル円は一時162.05円まで急落した。ユーロドルは1.06ドルを割り、2025年3月以来の安値を付けた。'
            '今日売るなら、弱いユーロと買われやすい円を組み合わせたユーロ円の戻りだけにする。1/1（金）00:00までに全部閉じて年を越す。')

SUMMARY_H3 = 'ユーロ円の戻りだけを売り、1/1（金）00:00までに全部閉じる'

SUMMARY_P = ('昨日いちばん弱かったのはユーロ、いちばん強かったのは円である。'
             '日本の正月休みに円買い介入が入ることを警戒し、ドル円を買っていた人が先に手を引いた。その売りがクロス円にも広がった。'
             'ドル円を売ると米国の高い金利に逆らい、ユーロドルを売ると安値を追う形になる。'
             'ユーロ円の売りなら、介入が入っても利益の方向に動く。'
             '今日は東京が休みで参加者が特に少ない日なので、取引は1回だけ、戻りが来なければ何もしない。')

TOP_PAIR_H3 = 'EUR/JPY 🇪🇺🇯🇵'
TOP_PAIR_P = ('入る条件は、16:00以降に172.45〜172.70円まで戻り、15分足が陰線で確定すること。昨日の午後からの戻りは172.70円台で止まっている。'
              '降りる場所は、昨日の安値172.05円の手前の172.10円で半分、残りは171.60円である。'
              'やめる条件は、昨日の高値173.03円を上に抜けること。損切りの注文はその上に、入ると同時に置く。'
              '1/1（金）00:00になったら、損益に関係なく閉じる。'
              '4時間足デイトレ適性は12ペア中9位（12/30 09:53時点、スコア28・見送り）と低い。枚数はいつもの半分以下にする。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow)'
RISK_P = ('理由は、注文の薄さである。昨日はニュースがないまま、ドル円が13時台に162.60円台から162.05円まで落ちた。'
          '今日は東京が休みで、欧州も休場か短縮取引になるため、同じ急落がさらに起きやすい。スプレッドも広がる。'
          '株式市場の警戒も強まり、VIXは16.81（+1.25）に上がった。米国株は3日続けて下げている。')

KEY_COUNT = '3件'
KEY_P = ('中国 製造業PMIと非製造業PMI（どちらも10:30）、米 新規失業保険申請件数（22:30）。'
         'いちばん重いのは米国の失業保険である。'
         'FRB高官の講演の予定はない。')

CAL = [
    ('10:00', '🇨🇳 中', '人民元のSWIFT決済比率（11月）（要確認）', '低', '—', '2.95%'),
    ('10:30', '🇨🇳 中', '製造業PMI（12月）', '○', '49.4（要確認）', '49.4'),
    ('10:30', '🇨🇳 中', '非製造業PMI（12月）', '○', '49.7', '49.7'),
    ('10:30', '🇨🇳 中', '総合PMI（12月）（要確認）', '低', '—', '50.0'),
    ('19:30', '🇮🇳 印', '財政赤字（11月）（要確認）', '低', '—', '9兆5,440億ルピー'),
    ('22:30', '🇺🇸 米', '新規失業保険申請件数（前週分）', 'AA', '19.0万件（要確認）', '18.1万件'),
    ('24:30', '🇺🇸 米', '週間天然ガス貯蔵量', 'B', '-920億立方フィート（要確認）', '-1,010億立方フィート'),
    ('時刻未定', '🇮🇳 印', '銀行貸出残高（11月）前年比（要確認）', '低', '—', '+19.5%'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:30は1/1金00:30）。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、12/31（木）に講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li><strong>休場</strong>：日本、ドイツ、イタリアの株式市場。</li>
              <li><strong>短縮取引</strong>：英国とフランスの株式市場は半日で終わる。米国の債券市場は1/1（金）04:00に終わる。米国の株式市場は通常どおり。</li>
              <li>1/1（金）は元日で、世界の主要市場が休場。</li>'''

POINTS_LIST = '''              <li>10:30 🇨🇳 製造業PMI（12月）予想49.4（要確認）・前回49.4／非製造業PMI 予想49.7・前回49.7（○）</li>
              <li>22:30 🇺🇸 新規失業保険申請件数 予想19.0万件（要確認）・前回18.1万件（AA）</li>'''

OTHER_POINTS = f'''              <li><strong>米新規失業保険申請件数（22:30）</strong>：見るのは、予想の19.0万件からどれだけ離れるかである。20万件を超えれば、昨日のシカゴの景気指数に続く弱い数字となり、米金利が下がってドルが売られる。前回の18.1万件より少なければ、1月の利上げを後押しする数字となり、ドルが買われる。</li>
              <li><strong>年末の持ち高調整（1/1金01:00前後）</strong>：ロンドンの基準値が決まる時間に、月末と年末の注文が重なる。理由のない値動きになるので、その前の00:00までに取引を終える。</li>
              <li><strong>為替介入</strong>：財務省の発表では、11/27〜12/28の介入額は0円だった。昨日13時台の急落も、介入を示す発表や報道は確認されていない。164円を超えるまで介入はないとの見方も多いが、市場は日本の休み中の介入を警戒し続けている。</li>
              <li><strong>ドル円の節目</strong>：上は昨日の高値162.79円、12/28（月）の高値162.91円、その上が163.00円。下は昨日の安値162.05円、節目の162.00円、12/28（月）の安値161.85円。{UJ}円はその中ほどにあり、今日は取引しない。</li>
              <li><strong>対中半導体の規制法案</strong>：米国時間1/1に、大統領の署名なしで成立する。中国は対抗措置を取ると表明しており、出れば中国との貿易が多いオーストラリアの豪ドルが売られる。豪ドルの買いを年明けまで持ち越さない。</li>
              <li><strong>ウクライナの停戦</strong>：12/31（木）から1/2（土）までの停戦で米ロ首脳が合意している。守られれば原油とドルが下がりやすく、破られれば逆に動く。</li>'''

MARKET_ENV = ('<strong>数値は12/30（水）の終値または引け前後の値。</strong>'
              '<strong>米国債利回り</strong>：10年債5.05%前後、2年債4.84%前後。10年債は一時5.09%まで上げた後に下げた。'
              '<strong>ドルインデックス（DXY）</strong>：106.9台（+0.1%）。一時107.02まで上げた。'
              '<strong>VIX</strong>：16.81（+1.25）。'
              '<strong>株式</strong>：ダウ49,962.51ドル（-493.43）、S&amp;P500 7,331.44（-61.96）、ナスダック24,729.82（-206.51）。3指数とも3日続落。日経平均は61,060.46円（+304.65）で年内の取引を終えた。'
              '<strong>原油</strong>：WTI 2月限は76ドル台（-3%前後）。米国の原油在庫が496万バレル増え、予想の50万バレル増を大きく超えた。'
              '<strong>金</strong>：NY金先物2月限は3,540ドル前後（-0.7%前後）。'
              '<br><br><strong>政策金利：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '今週は主要中銀の会合がない。'
              '<br><br><strong>地合い：</strong> 円がいちばん強く、ドルが続き、ユーロとポンドが弱い。'
              'ドルを支えるのは米国の利上げの見方、円を支えるのは介入への警戒と株安である。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア28・見送り（9位）。ADX22.0、5日ADR 74.4pips（5年比63%）、4H方向はレンジ。昨日は172.05円まで下げて年初来安値を更新し、172.17円で引けた。172.45〜172.70円への戻りを売り、172.10円と171.60円で利益を確定する。173.03円を超えたら売りをやめる。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア31・見送り（6位）。ADX13.1、5日ADR 45.6pips（5年比67%）、4H方向は下降。1.0598ドルと安値圏で引けた。下向きだが、売りがたまっていて、弱い米指標ひとつで買い戻しが出る。昨日のNY時間も1.0596ドルから1.0623ドルまで戻した。安値では売らない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア35・見送り（4位）。ADX17.6、5日ADR 109.3pips（5年比76%）、4H方向はレンジ。昨日は207.39円から206.13円まで下げ、206.33円で引けた。向きはユーロ円と同じだが、値幅が大きく損切りが遠くなる。ユーロ円の売りと同時には持たない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア40・見送り（2位）。ADX26.3、5日ADR 49.0pips（5年比44%）、4H方向は上昇。買えば介入が怖く、売れば米国の高い金利に逆らう。162.05〜162.79円の中では取引しない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/30 09:53 JST生成分のスコアを使用した。昨日の午後以降の円高は反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-30 水'

REVIEW_LEAD = ('円が全面的に買い戻された一日だった。'
               'ドル円は東京の午後に急落して6営業日ぶりに下げ、ユーロドルは3日続けて下げた。'
               f'終値はドル円{UJ}円（前日比-33銭）、ユーロドル1.0598ドル（-0.0028ドル）、ユーロ円172.17円（-81銭）である。')

TOPICS = [
    ('【トピック1】ドル円はなぜニュースもなく急落したのか（ドル円 高値162.79円・安値162.05円）',
     '日本の正月休みに円買い介入が入ることを、多くの人が警戒していたからである。'
     '年内最後の東京市場で注文が薄いところへ、13時台にまとまったドル売りが出て、162.60円台から一気に162.05円まで下げた。'
     '162円は割れずに162.50円台まで戻ったが、午前の水準は回復しなかった。'
     '19:00に財務省が11/27〜12/28の介入額を0円と発表しても、相場はほとんど動かなかった。'),
    ('【トピック2】ユーロドルはなぜ1.06ドルを割ったのか（ユーロドル 高値1.0633ドル・安値1.0595ドル）',
     '米国は利上げを続け、欧州は利上げを終えるという見方が、ユーロを売る理由になっている。'
     'ロンドン時間からユーロ売りが強まり、NY時間の序盤に2025年3月以来の安値を付けた。'
     '23:45の米シカゴ購買部協会景気指数が53.9（予想56.0）と弱く、1.0623ドルまで買い戻されたが長続きせず、再び1.06ドルを割って引けた。'
     '昨日の日報で挙げた1.0650ドルからの売りは、戻りが届かず出番がなかった。'),
    ('【トピック3】利上げに前向きなFOMC議事要旨で、なぜドルは買われなかったのか',
     '中身が予想どおりだったからである。12/31（木）04:00に出た議事要旨では、ほぼ全員が今後の追加利上げを適切とみていた。'
     '12月の会合で0.50%の利上げにも利点があると考えた参加者も2人ほどいた。'
     'それでも、1月の利上げの見方は発表の前から8割を超えており、買う材料は残っていなかった。'
     '代わりに株が売られ、安全な米国債が買われて金利が下がり、株安を受けた円買いがユーロ円を172.05円まで押し下げた。'),
]

HANDOVER = ('本日（12/31木）への引継ぎ：ユーロ円は172.17円と安値圏で引け、下向きの流れが続いている。'
            '売るのは172.45〜172.70円への戻りだけに限る。'
            'ドル円とユーロドルは取引しない。'
            '1/1（金）00:00までに、持ち高をすべて閉じる。')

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
