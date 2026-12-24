# -*- coding: utf-8 -*-
"""FX日報 2026-12-25（金）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-25'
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

# 12/24の終値（07:03時点の確定値）
UJ = '161.98'
EU = '1.0703'

HERO_SUB = (f'昨日12/24（木）のドル円は162.04円まで上げたが、介入への警戒で伸びきれず、{UJ}円で引けた。'
            '今日はクリスマスで日本以外のほとんどの市場が休場になる。材料は08:30の東京都区部CPIで、その後は値動きが止まりやすい。')

SUMMARY_H3 = '今日の材料は08:30の東京都区部CPIだけ。海外が休みなので、取引は午前で終える'

SUMMARY_P = ('東京都区部CPIは、日銀が次にいつ利上げするかを測る物価指標である。市場は3月の利上げを約7割の確率で織り込んでいる。'
             '結果が予想より強ければ、3月の利上げがさらに確実とみられて円が買われる。弱ければ利上げが遠のくとの見方から円が売られる。'
             'ただし円が売られてもドル円は162円台で介入が警戒されるため、上げは続きにくい。'
             '欧米の参加者がいないので、CPIの反応が終わると流れを作る人がいなくなる。結果が予想どおりなら、今日は取引しない。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('今日動く理由があるのは円だけで、東京市場で最も取引が多いのがドル円である。'
              '4時間足デイトレ適性は12ペア中6位（12/24 08:47時点、スコア46・見送り）で、5日ADRは69.5pipsと5年平均の62%しかない。'
              '大きな値幅は狙えず、CPIへの反応だけを取る日になる。'
              'CPIが予想を上回ったときは、15分足が161.81円を下回って確定し、戻りが止まってから売る。'
              '予想を下回って上げたときも、162円台では買わない。162.04円と12/16・12/17の高値162.26円が近く、介入への警戒で買いが細るためである。'
              '昼までに動きが出なければ取引を終える。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('VIXは14.82（-0.86）まで下がり、株式市場の不安は薄れた。危ないのは参加者の少なさで、ふだんなら吸収される注文でも値が飛び、スプレッドも広がる。'
          'ドル円は162円に近く、この薄さで円買い介入が入れば下げは速い。'
          'トランプ大統領は対中半導体の規制法案に署名すると明言した。中国が対抗してレアアースの輸出を絞れば、株安と円買いになる。'
          '12/28（月）まで休場の国が多いので、持ち高を残して週末を越えると、海外のニュースによる窓開けをそのまま受ける。')

KEY_COUNT = '1件'
KEY_P = ('東京都区部CPI（08:30）。生鮮食品を除く前年比の予想は+3.2%で、前回の+2.9%から伸びが速まる見込み。'
         'ほかは失業率・有効求人倍率（08:30）、住宅着工戸数（14:00）で、為替への影響は小さい。'
         '米国は休場で経済指標がなく、FRB高官の講演の予定もない。')

CAL = [
    ('08:30', '🇯🇵 日', '東京都区部消費者物価指数（12月）前年比', '◎', '+3.2%（要確認）', '+2.8%'),
    ('08:30', '🇯🇵 日', '東京都区部消費者物価指数（12月）生鮮食品を除く前年比', '◎', '+3.2%', '+2.9%'),
    ('08:30', '🇯🇵 日', '失業率（11月）', '×', '2.4%', '2.4%'),
    ('08:30', '🇯🇵 日', '有効求人倍率（11月）', '×', '1.19倍', '1.19倍'),
    ('14:00', '🇯🇵 日', '住宅着工戸数（11月）前年比', '×', '+0.4%（要確認）', '-10.0%'),
    ('14:00', '🇯🇵 日', '建設工事受注（11月）前年比（要確認）', '×', '—', '+39.9%'),
    ('14:30', '🇯🇵 日', '東京地区百貨店売上高（11月）前年比（要確認）', '低', '—', '+11.6%'),
    ('14:30', '🇯🇵 日', '全国百貨店売上高（11月）前年比（要確認）', '低', '—', '+6.0%'),
    ('16:02', '🇨🇳 中', '対内直接投資（11月）年初来前年比（要確認）', '低', '—', '-2.4%'),
    ('17:00', '🇯🇵 日', '日銀 国債買い入れ予定（1〜3月）（要確認）', '低', '—', '—'),
    ('20:30', '🇮🇳 印', '外貨準備高（先週）（要確認）', '低', '—', '—'),
    ('終日', '🌍', '米・加・英・独・仏・伊・スイス・香港・豪・NZ 休場（クリスマス）', '—', '—', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            '米国の経済指標の発表はなく、FRBの公式予定表に本日の講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li>休場：米国・カナダ・英国・ドイツ・フランス・イタリア・スイス・香港・オーストラリア・ニュージーランド（クリスマス）。</li>
              <li>東京市場は通常どおり。夕方以降に取引を止めるFX会社も多いので、使っている会社の取引時間を確かめる。</li>
              <li>12/28（月）は英国・カナダ・オーストラリア・ニュージーランドが振替休日で休場。米国と日本は通常どおり。</li>'''

POINTS_LIST = '''              <li>08:30 🇯🇵 東京都区部CPI（12月）生鮮食品を除く前年比 予想+3.2%・前回+2.9%（◎）</li>
              <li>08:30 🇯🇵 失業率（11月）予想2.4%・前回2.4%、有効求人倍率（11月）予想1.19倍・前回1.19倍（×）</li>
              <li>14:00 🇯🇵 住宅着工戸数（11月）前年比 予想+0.4%（要確認）・前回-10.0%（×）</li>'''

OTHER_POINTS = f'''              <li><strong>東京都区部CPI（08:30）</strong>：予想の+3.2%は、前回の+2.9%から伸びが大きく速まる数字である。調査機関ごとの予想は+2.1%から+3.4%まで割れていて、結果が予想から外れやすい。+3.4%を超えればどの予想よりも強く、円買いは速くなる。+2.9%以下なら伸びが速まっておらず、3月の利上げの見方が後退して円が売られる。発表の直後は値が飛ぶので、15分足が確定してから入る。</li>
              <li><strong>ドル円：162.04円と161.72円</strong>：昨日の高値と安値で、{UJ}円で引けた。上は162.04円、その上が12/16・12/17の高値162.26円。下はNY時間の安値161.81円、その下が161.72円と12/23の安値161.51円。介入が警戒されるのは162円より上で、上値は狭く、下は空いている。</li>
              <li><strong>対中半導体の規制法案</strong>：トランプ大統領は12/24、法案に署名すると述べ、拒否権は使わないとした。判断の期限は1/1。直前まで拒否権をちらつかせていたため、市場の見込みとは逆の結果になる。中国は対抗してレアアースの輸出規制を検討しており、実際に打ち出せば株安と円買いになり、豪ドルが売られる。米国株の次の取引は12/28（月）で、株の反応はそこから出る。</li>
              <li><strong>来年度予算案</strong>：政府は12/25（金）に閣議決定する予定で、一般会計は過去最大の151.7兆円、新規の国債発行は39.5兆円。規模はすでに首相が公表しているので、この数字どおりなら円は動かない。</li>
              <li><strong>中東</strong>：イランは、ホルムズ海峡でタンカーが機雷に触れて炎上したと発表し、米国は虚偽だと否定している（要確認）。原油は下げており、市場は今のところ供給不安とみていない。被害が確かめられれば、原油高とドル買いになる。</li>
              <li><strong>12/28（月）以降の予定</strong>：12/28（月）08:50に日銀が12月会合の「主な意見」を公表する。利上げの時期について委員がどう述べたかが分かる。12/31（木）04:00には米FOMC（12/8〜12/9）の議事要旨が出る。12/31（木）は中国のPMI、1/1（金）は各国が休場。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：14.82（-0.86）。米国株の回復が続き、警戒が薄れた。'
              '<strong>米国債利回り</strong>：10年債5.03%（+0.01）、2年債4.85%（ほぼ横ばい）、30年債5.43%（+0.02）。株高で債券が売られ、10年債は5%台を保った。'
              '<strong>ドルインデックス（DXY）</strong>：昨日は一時105.97まで低下した。ユーロやポンドの買い戻しに押された。'
              '<strong>金</strong>：NY金先物2月限は3,646.70ドル（+28.10）と続伸。'
              '<strong>原油</strong>：WTI 2月限は80.93ドル（-0.36）と続落。トランプ大統領がイランへの軍事行動は予定していないと述べたことと、ロシアとウクライナの48時間のクリスマス停戦で、供給への不安が和らいだ。'
              '<strong>株式</strong>：ダウ50,539.15ドル（+432.69）、ナスダック25,187.15（+158.19）、S&amp;P500 7,430.93（+52.49）。半導体株指数のSOXは-0.90%と、規制法案への署名の報道で下げた。日経平均は60,615.39円（+418.76）、CME日経平均先物は61,040円。'
              '<br><br><strong>地合い：</strong> 株高と原油安で、円は売られやすい向きにある。ただ今日は海外市場が開かないため、この流れは進まない。円の向きは東京都区部CPIで決まる。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア46・見送り（6位）。ADX26.8、5日ADR 69.5pips（5年比62%）、4H方向は上昇。東京都区部CPIに最も素直に反応し、参加者が少ない日でも取引が残る。予想より強いときに、161.81円割れからの戻りを売る。162円台では買わない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア71・適（1位）。ADX38.0、5日ADR 127.4pips（5年比88%）、4H方向は下降。数字は最も良いが、計算の後に205.97円から207.59円まで反発しており、下降の流れは崩れかけている。英国が休場でスプレッドも広がりやすい。CPIが強く、円が全面的に買われたときだけ売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア54・候補（3位）。ADX28.6、5日ADR 86.1pips（5年比73%）、4H方向は下降。昨日は172.60〜173.51円で動き、173.28円で引けた。21日移動平均線の173.85円付近が上値を抑える。欧州が休場なので、ドル円より優先する理由がない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア58・候補（2位）。ADX48.0、5日ADR 76.1pips（5年比70%）、4H方向は下降。流れは12ペアで最もはっきりしているが、欧州も豪州も休場で取引がほとんどない。今日は手を出さず、12/28（月）以降に見直す。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/24 08:47 JST生成分のスコアを使用した。12/24の日中以降の値動きは反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-24 木'

REVIEW_LEAD = ('ドル円は東京の午前に161.72円の安値を付けた後、日経平均の反発を受けてじり高になり、ロンドンで162円の手前まで上げた。'
               'NYでは12/25（金）01時過ぎに162.04円と1週間ぶりの162円台を付けたが、すぐに161.81円まで押し戻された。'
               f'その後は買い直され、前日より16銭高い{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】1週間ぶりの162円台は、なぜすぐに押し戻されたのか（ドル円 高値162.04円・安値161.72円）',
     '上げたのは、米中の貿易休戦が7/10まで延びることになり、株が買われて円が売られたからである。ロンドン時間の終わりに出たまとまったドル買いが、最後のひと押しになった。'
     'ただ、このドル買いは一度きりの注文で、後に続く買いがなかった。すぐ上には12/16と12/17に止められた162.26円があり、政府・日銀の円買い介入への警戒も強い。'
     '162円より上で買い進む人がいなかったため、20銭ほど下げた。NY時間の値幅は23銭にとどまった。'),
    ('【トピック2】植田総裁の講演で、円はなぜ動かなかったのか',
     '市場が知りたかったのは、次の利上げの時期である。総裁の講演はAIと日本経済が主題で、時期の手がかりになる発言は乏しかった。'
     '利上げを続ける姿勢は変えず、その時期とペースを決めるうえでAIの動向が重要な点検項目になると述べた。'
     '12/18の会見から見方を変える材料がなく、ドル円は161.78円近辺から動かなかった。3月の利上げの織り込みは約7割で、次の手がかりは今日の東京都区部CPIになる。'),
    ('【トピック3】利上げ見送りの発言が出たのに、ユーロはなぜ上がったのか（ユーロドル 高値1.0717ドル・安値1.0672ドル）',
     'ECB理事会メンバーのストゥルナラス・ギリシャ中銀総裁は、次回の会合で利上げを見送る公算が大きいと述べた。ふつうはユーロ安の材料だが、市場はすでにそう見込んでいた。'
     '効いたのは持ち高の整理である。ドル買いに傾いていた参加者が、休暇の前に持ち高を減らし、ドルが売られた。'
     f'ユーロドルは12/16の安値1.0663ドルを割れずに反発し、{EU}ドルで引けた。ユーロを積極的に買う材料が出たわけではない。'),
]

HANDOVER = (f'本日（12/25金）への引継ぎ：ドル円は162円のすぐ下、{UJ}円で引けた。上は介入への警戒で重く、東京都区部CPIが強ければ下に動きやすい。'
            '海外が休場なので、取引は午前で終え、持ち高は週末に残さない。')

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
