# -*- coding: utf-8 -*-
"""FX日報 2026-12-30（水）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-30'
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

# 12/29の終値（NY時間の引け）
UJ = '162.76'

HERO_SUB = (f'昨日12/29（火）はユーロが売られ、1.0621ドルと2025年3月以来の安値を付けた。ドル円は値幅30銭で動かず、{UJ}円で引けた。'
            '今日はドルを買うなら、介入が怖い円ではなくユーロに対して買う。12/31（木）04:00の米FOMC議事要旨の前に手じまう。')

SUMMARY_H3 = 'ドルを買う相手は円ではなくユーロ。ユーロドルの戻りを売る'

SUMMARY_P = ('ドルは強いが、ドル円は163円の手前で止まった。163〜164円台は7月末に円買い介入が入った水準で、上に買い進む人がいない。'
             'そのためドル買いは、介入の心配がないユーロに向かった。'
             'ユーロドルは、12/28（月）まで下げ止まっていた1.0660ドル台を昨日割り込み、1.0626ドルの安値圏で引けた。'
             '米国は1月も利上げするとの見方が8割を超え、欧州は12月の利上げで打ち止めとの見方が多い。この差がユーロを下げている。'
             'ただし安値で追いかけて売らず、割れた1.0660ドル付近まで戻って止まったところを売る。')

TOP_PAIR_H3 = 'EUR/USD 🇪🇺🇺🇸'
TOP_PAIR_P = ('入る条件は、1.0650〜1.0663ドルまで戻り、15分足が陰線で確定すること。戻りがなければ売らない。'
              '降りる場所は、昨日の安値1.0621ドルで半分、残りは1.0605ドルである。1.0600ドルには買い注文があり、2025年3月5日の安値1.0602ドルも重なるので、その手前で終える。'
              'やめる条件は、昨日の高値1.0691ドルを上に抜けること。損切りの注文はその上に、入ると同時に置く。'
              '4時間足デイトレ適性は12ペア中7位（12/29 11:32時点、スコア30・見送り）で、5日平均の値幅は44.6pipsと小さい。枚数を減らし、大きな利幅は狙わない。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow)'
RISK_P = ('理由は、年末で注文が薄いことと、その薄い時間に議事要旨が出ることの二つである。12/31（木）04:00は米国の取引終盤で、少ない注文でも値が飛び、スプレッドも広がりやすい。'
          'ドル円には円買い介入の危険も残る。'
          '株式市場は落ち着いており、VIXは15.5台とほぼ横ばい。ただしS&amp;P500は、50日移動平均が200日移動平均を下回る弱気のサインが2025年4月以来初めて出た。')

KEY_COUNT = '4件'
KEY_P = ('日本 為替介入の実績（19:00）、米 シカゴ購買部協会景気指数（23:45）、米 週間原油在庫（24:30）、米 FOMC議事要旨（28:00）。'
         'いちばん重いのは議事要旨である。'
         'FRB高官の講演の予定はない。')

CAL = [
    ('06:30', '🇺🇸 米', 'API週間石油統計（発表済み）（要確認）', '低', '—', '—'),
    ('16:00', '🇬🇧 英', 'ネーションワイド住宅価格（12月）前月比', '低', '-0.1%', '-0.2%'),
    ('16:00', '🇬🇧 英', 'ネーションワイド住宅価格（12月）前年比（要確認）', '低', '+0.3%', '±0.0%'),
    ('17:00', '🇨🇭 ス', 'KOF先行指数（12月）', '低', '105.5（要確認）', '106.1'),
    ('17:00', '🇪🇸 西', '消費者物価指数・速報値（12月）前年比（要確認）', '低', '+3.7%', '+4.1%'),
    ('18:00', '🇪🇺 欧', 'マネーサプライM3（11月）前年比', '低', '+3.5%', '+3.6%'),
    ('18:00', '🇪🇺 欧', '民間向け貸出（11月）前年比（要確認）', '低', '+3.1%', '+3.1%'),
    ('19:00', '🇯🇵 日', '外国為替平衡操作の実施状況（11/27〜12/28の為替介入の実績）', '—', '—', '—'),
    ('20:30', '🇧🇷 ブ', '基礎的財政収支（11月）（要確認）', '低', '-106億レアル', '+491億レアル'),
    ('20:30', '🇧🇷 ブ', '純債務対GDP比（11月）（要確認）', '低', '69.7%', '69.7%'),
    ('23:45', '🇺🇸 米', 'シカゴ購買部協会景気指数（12月）', 'BB', '56.0（要確認）', '57.4'),
    ('24:30', '🇺🇸 米', '週間原油在庫', 'BB', '-50万バレル（要確認）', '+82.8万バレル'),
    ('25:00', '🇷🇺 露', 'GDP（7-9月）（要確認）', '低', '+1.0%', '+1.0%'),
    ('28:00', '🇺🇸 米', 'FOMC議事要旨（12/8・9会合分）', 'SS', '—', '—'),
    ('時刻未定', '🇨🇳 中', '経常収支・確定値（7-9月）（要確認）', '低', '—', '+2,761億ドル'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:30は12/31木00:30、25:00は12/31木01:00、28:00は12/31木04:00）。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標、「—」は重要度の付いていない予定。'
            'FRBの公式予定表では、12/30（水）に講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li>なし。</li>
              <li>東京株式市場は今日が年内最後の取引日。ドイツの株式市場も今日が最後で、22:00に取引を終える。</li>
              <li>12/31（木）は日本とドイツが休場、米国の債券市場は短縮取引。1/1（金）は世界の主要市場が休場。</li>'''

POINTS_LIST = '''              <li>19:00 🇯🇵 為替介入の実績（11/27〜12/28分）</li>
              <li>23:45 🇺🇸 シカゴ購買部協会景気指数（12月）予想56.0（要確認）・前回57.4（BB）</li>
              <li>24:30 🇺🇸 週間原油在庫 前回+82.8万バレル（BB）</li>
              <li>28:00 🇺🇸 FOMC議事要旨・12/8・9会合分（SS）</li>'''

OTHER_POINTS = f'''              <li><strong>米FOMC議事要旨（12/31木04:00）</strong>：見るのは、2027年に何回利上げするかで意見がどう割れたかである。12/9の利上げは全会一致だったが、2027年の利上げは2回とみる参加者が約半数、3回とみる参加者もほぼ同じ数いた。3回を支える意見や、急いで上げるべきだという意見が目立てば、ドルが買われる。景気の弱さを心配する意見が多ければ、ここまで買われたドルが売り戻される。</li>
              <li><strong>為替介入の実績（19:00）</strong>：財務省が11/27〜12/28の介入額を公表する。この期間に介入があったという発表や報道は確認されていない。ゼロなら新しい材料にはならず、金額が出れば、当局が162円台でも動いた証拠になって円が買われる。</li>
              <li><strong>ドル円の節目</strong>：上は昨日の高値162.85円、12/28（月）の高値162.91円、その上が163.00円。下は昨日の安値162.55円、12/28（月）NY時間の安値162.50円、次が12/17の高値162.26円。{UJ}円はこの狭い範囲の上寄りにあり、どちらかに抜けるまで取引する理由がない。</li>
              <li><strong>年末のユーロ売り</strong>：昨日は12/30（水）01:00のロンドンの基準値決めに向けて、月末の持ち高をならすユーロ売りが出た。同じ注文は今日の25:00前後にも出やすい。この時間は理由のない値動きになるので、新しく入らない。</li>
              <li><strong>キューバ情勢</strong>：昨日の国連安全保障理事会の緊急会合では米国への批判が相次いだが、決議などの対応は決まらなかった。キューバの軍事的な報復は確認されていない。トランプ大統領は「第1段階で終わりではない」と述べている。新しい攻撃が出れば、12/28（月）と同じくドルが買われる。</li>
              <li><strong>ホルムズ海峡と原油</strong>：タンカーなどへの攻撃が続き、WTI原油は一時81ドル台まで上げたが、供給が余るとの見方で79ドル前後まで押し戻された。イランは米国が求めた直接協議を断っている。原油が80ドルを大きく超えて上がれば、米国の物価の心配から金利とドルが上がる。</li>
              <li><strong>対中半導体の規制法案</strong>：米国時間1/1に、大統領の署名なしで成立する。中国は施行されれば対抗措置を取ると表明しており、出れば中国との貿易が多いオーストラリアの豪ドルが売られる。年末年始に豪ドルの持ち高を残さない。</li>
              <li><strong>今週の残りの予定</strong>：12/31（木）10:30に中国の製造業PMI（予想49.4・前回49.4）、22:30に米新規失業保険申請件数（予想18.8万件・前回18.1万件）。1/1（金）は主要な指標の発表がない。</li>'''

MARKET_ENV = ('<strong>数値は12/29（火）の終値または引け前後の値。</strong>'
              '<strong>米国債利回り</strong>：10年債5.07%前後、2年債4.86%前後。10年債は一時5.10%付近まで上げた。'
              '<strong>ドルインデックス（DXY）</strong>：106.7台（+0.3%）。'
              '<strong>VIX</strong>：15.5台とほぼ横ばい。'
              '<strong>株式</strong>：ダウ50,455.94ドル（-25.98）、S&amp;P500 7,393.40（-25.57）、ナスダック24,936.33（-154.30）。半導体株が売られた。日経平均は60,755.81円（+808.54）と6万円台を回復した。'
              '<strong>原油</strong>：WTI 2月限は79ドル前後。81.18ドルまで上げた後に下げた。'
              '<strong>金</strong>：NY金先物2月限は3,550ドル前後（-1%台）。金利の上昇とドル高に押された。'
              '<br><br><strong>政策金利：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '今週は主要中銀の会合がない。'
              '<br><br><strong>地合い：</strong> ドルが強く、ユーロが弱い。米国の長期金利が5%を超えて上がり続け、ドルを支えている。'
              '円は、金利差で売られる力と介入への警戒がつり合い、動きが止まっている。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア30・見送り（7位）。ADX12.8、5日ADR 44.6pips（5年比66%）、4H方向は下降。スコアは昨日の安値更新の前の数字である。1.0650〜1.0663ドルへの戻りを売り、1.0605ドルまでに利益を確定する。1.0691ドルを超えたら売りをやめる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア33・見送り（6位）。ADX22.7、5日ADR 73.4pips（5年比62%）、4H方向はレンジ。昨日は174.00円から下げ、172.98円とほぼ安値で引けた。介入が入れば下に動くので、売りは介入の危険と逆にならない。173.40円前後まで戻って止まれば売り、12/21の安値172.43円の手前で終える。ユーロドルの売りと同時には持たない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア38・見送り（4位）。ADX24.4、5日ADR 52.8pips（5年比47%）、4H方向は上昇。上は163円の手前で介入が怖く、下は162.50円で買いが入る。その間は値幅が取れないので取引しない。162.26〜162.50円まで下げて止まったときだけ、短く買う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア36・見送り（5位）。ADX20.1、5日ADR 105.1pips（5年比73%）、4H方向はレンジ。昨日は208.40円まで上げた後、207.20円まで売られて引けた。英たばこ大手に対する約300億ポンドの買収提案があり、成立へ進むとの報道が出ればポンドが急に買われる。今日は売らない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/29 11:32 JST生成分のスコアを使用した。昨日の午後以降の値動きは反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-29 火'

REVIEW_LEAD = ('ドル円は一日を通して162.55円から162.85円の間にとどまった。'
               'ロンドン時間はユーロやポンドが小幅に買い戻されたが、NY時間に入ると流れが変わり、ユーロドルは1.0621ドルまで下げた。'
               f'終値はドル円{UJ}円（前日比+3銭）、ユーロドル1.0626ドル（-0.0043ドル）、ユーロ円172.98円（-64銭）である。')

TOPICS = [
    ('【トピック1】ユーロはなぜNY時間に急に売られたのか（ユーロドル 高値1.0691ドル・安値1.0621ドル）',
     'きっかけは、月末の持ち高をならすユーロ売りである。企業や投資家が使うロンドンの基準値は12/30（水）01:00に決まり、それに合わせた売りが薄い市場に集中した。'
     'ここ数日支えになっていた1.06ドル台半ばを割ると下げが広がり、2025年3月以来、1年9カ月ぶりの安値を付けた。'
     '基準値が決まった後も戻らなかったのは、米国は利上げを続け、欧州の景気は弱いという見方が変わらないためである。'),
    ('【トピック2】米国の弱い指標と弱い入札で、なぜドルは下がらなかったのか',
     '10月の米住宅価格指数は前月比-0.6%（予想+0.1%）と予想外に下がり、発表直後はドルが売られた。'
     'しかし10月分と古い数字で、物価を抑えるために利上げを続けるFRBの姿勢を変える材料ではなかった。'
     '03:00の7年債入札は買い手が少なく、応札倍率は2.30倍（前回2.43倍）にとどまった。国債が売られて10年債利回りは5.07%まで上がり、その金利を目当てにドルが買われた。'),
    ('【トピック3】ドル円はなぜ30銭しか動かなかったのか（ドル円 高値162.85円・安値162.55円）',
     '買う理由と買えない理由がつり合ったからである。米金利の上昇はドル円を押し上げるが、163円に近づくと介入への警戒から買いが止まる。'
     '年末で参加者が少なく、この均衡を崩す大口の注文も出なかった。'
     'キューバ攻撃への反応も一巡し、報復がないまま新しい材料にならなかった。'),
]

HANDOVER = ('本日（12/30水）への引継ぎ：ユーロドルは1.0626ドルと安値圏で引け、下向きの流れが続いている。'
            '売るのは1.0660ドル付近への戻りだけに限る。'
            'ドル円は162.50〜162.91円の間では手を出さない。'
            '12/31（木）04:00のFOMC議事要旨の前に、持ち高をすべて閉じる。')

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
