# -*- coding: utf-8 -*-
"""FX日報 2026-12-29（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-29'
WEEKDAY = '火'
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

# 12/28の終値（NY時間の引け）
UJ = '162.73'

HERO_SUB = (f'昨日12/28（月）のドル円は162.91円まで上げ、7/30以来の高値を付けて{UJ}円で引けた。円売りに、米軍のキューバ攻撃を受けたドル買いが重なった。'
            '今日は英国などの市場が再開する。163円台は7月に円買い介入が入った水準で、上値を追う買いは危ない。')

SUMMARY_H3 = 'ドル円は163円の手前。7月に介入が入った水準なので、上は追わず押し目だけを買う'

SUMMARY_P = ('政府・日銀は7/30（木）、163円台の円安に対して1日で約8兆円の円買い介入を行い、ドル円は158円台まで急落した。'
             f'昨日の終値{UJ}円は、その水準まであと30銭足らずである。'
             '上昇の流れそのものは強い。日銀は利上げを急がず、米国は1月も利上げするとの見方が多いので、金利の高いドルが買われやすい。'
             'ただ、163円に近づくほど上の余地は小さく、介入が入ったときの下げは大きい。'
             '買うなら162円台前半まで下げて止まったところに限り、162.91円より上では買わない。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('昨日は161.85円から162.91円まで106銭動いた。先週1週間の値幅71銭を1日で超え、止まっていた相場が上に動き出した。'
              '4時間足デイトレ適性は12ペア中7位（12/28 08:04時点、スコア29・見送り）だが、これは昨日の上昇の前の数字である。'
              '買いは、12/17の高値162.26円から昨日NY時間の安値162.50円までの間に下げ、15分足が下げ止まって陽線で確定してから入る。利益は162.91円の手前で確定する。'
              '162.26円を下に抜けて15分足が確定したら、上昇は失敗とみて買いをやめる。'
              '163円に乗せても買わない。損切りの注文は、入ると同時に必ず置く。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow)'
RISK_P = ('理由は、ドル円が介入のあった水準に近いことと、年末で参加者が少ないことの二つである。この薄さで介入が入れば、下げは速く、損切りの注文が不利な値で成立しやすい。'
          'キューバ情勢も終わっていない。トランプ大統領は攻撃を「第1段階」と呼び、続きがあると述べた。キューバが報復すれば、株が売られ、円とドルが買われる。'
          '一方、株式市場は落ち着いており、VIXは15.49（+0.67）と小幅な上昇にとどまった。')

KEY_COUNT = '3件'
KEY_P = ('米 ケース・シラー住宅価格指数（23:00）、米 住宅価格指数（23:00）、米 7年債入札（27:00）。'
         '住宅の2指標は10月分と古く、為替への影響は小さい。今日いちばん見るのは7年債の入札である。'
         'FRB高官の講演の予定はない。')

CAL = [
    ('20:00', '🇧🇷 ブ', 'FGVインフレ指数 IGP-M（12月）（要確認）', '低', '+6.69%', '+6.26%'),
    ('21:00', '🇧🇷 ブ', '全国失業率（11月）（要確認）', '低', '5.0%', '5.1%'),
    ('23:00', '🇺🇸 米', 'S&amp;P/ケース・シラー住宅価格指数・20都市（10月）前月比', 'BB', '+0.05%（要確認）', '+0.13%（要確認）'),
    ('23:00', '🇺🇸 米', 'S&amp;P/ケース・シラー住宅価格指数・20都市（10月）前年比', 'BB', '+2.4%', '+2.6%'),
    ('23:00', '🇺🇸 米', '住宅価格指数（10月）前月比', 'BB', '+0.1%', '±0.0%'),
    ('27:00', '🇺🇸 米', '7年債入札（440億ドル）', 'A', '—', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（27:00は12/30水03:00）。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、12/29（火）に講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li>なし。</li>
              <li>昨日休場だった英国・カナダ・オーストラリア・ニュージーランドは、今日から取引を再開する。</li>
              <li>東京株式市場の年内の取引は12/30（水）まで。12/31（木）は日本が休場、1/1（金）は世界の主要市場が休場。</li>'''

POINTS_LIST = '''              <li>23:00 🇺🇸 S&amp;P/ケース・シラー住宅価格指数・20都市（10月）前年比 予想+2.4%・前回+2.6%（BB）</li>
              <li>23:00 🇺🇸 住宅価格指数（10月）前月比 予想+0.1%・前回±0.0%（BB）</li>
              <li>27:00 🇺🇸 7年債入札 440億ドル（A）</li>'''

OTHER_POINTS = f'''              <li><strong>円買い介入</strong>：今日いちばん大きな値動きを起こしうる材料である。政府・日銀は7/30（木）に7兆9756億円、7/31（金）に5兆5523億円、8/3（月）に1兆8714億円の円買い介入を行い、7/31は米国も加わった。片山財務相は12月初め、円安には「ちゅうちょなく断固たる措置を取る」と述べている。円安をけん制する発言が出たら、押し目買いも見送る。</li>
              <li><strong>ドル円の節目</strong>：上は昨日の高値162.91円、その上が163.00円、7/29の安値163.23円。下は昨日NY時間の安値162.50円、次が12/17の高値162.26円、その下が昨日昼の安値162.01円。{UJ}円で引け、抜けた162.26円を保っている間は上向きである。</li>
              <li><strong>キューバ情勢</strong>：米軍は日本時間12/28（月）16時すぎ、ハバナの軍事施設と造船所を攻撃した。米政府は、攻撃用ドローンの製造拠点だったと説明している。キューバは米国との外交関係を断ったが、軍事的な報復は確認されていない。トランプ大統領は、報復があればさらに強い攻撃を加えると警告した。米政府高官は、報復がなければ追加攻撃の予定はないと説明している。キューバは石油の純輸入国なので、供給への不安は広がらず、原油の上げは続かなかった。</li>
              <li><strong>米7年債の入札（27:00）</strong>：昨日の2年債と5年債は、どちらも前回より買い手が少なかった。7年債でも買いが集まらなければ、5.03%の10年債利回りが上がり、ドルが買われる。12/30（水）03:00で参加者が少ないため、入札をまたいで持ち高を残さない。</li>
              <li><strong>対中半導体の規制法案</strong>：トランプ大統領が拒否権を使わないと表明し、米国時間1/1の期限を過ぎれば成立する。中国外務省は昨日、施行されれば対抗措置を取ると改めて表明した。レアアースの輸出を絞る措置が出れば、株安から円が買われ、中国との貿易が多いオーストラリアの豪ドルが売られる。</li>
              <li><strong>年末の持ち高調整</strong>：12/31（木）が今年最後の取引日で、企業や投資家がドルの過不足をならす注文が出る。材料がないまま一方に動くことがあり、昨日の午前も、目立ったニュースがないまま162.29円まで急に上げた。動いた直後には追いかけず、15分足の確定を待つ。</li>
              <li><strong>今週の予定</strong>：12/30（水）23:45に米シカゴ購買部協会景気指数。12/31（木）04:00に米FOMC議事要旨（12/8・9会合分）、10:30に中国の製造業PMI、22:30に米新規失業保険申請件数。今週いちばん重いのは議事要旨で、1月も続けて利上げする声が多ければドルが買われる。</li>'''

MARKET_ENV = ('<strong>数値は12/28（月）の終値。</strong>'
              '<strong>米国債利回り</strong>：10年債5.03%、2年債4.85%。どちらもほぼ横ばいで、10年債は一時5.047%まで上げた。'
              '<strong>ドルインデックス（DXY）</strong>：106.45前後（+0.4%）。'
              '<strong>VIX</strong>：15.49（+0.67）。'
              '<strong>株式</strong>：ダウ50,481.92ドル（-57.23）、S&amp;P500 7,418.97（-11.96）、ナスダック25,090.63（-96.52）。日経平均は59,947.27円（-297.77）と6万円を割り、夜間の先物は60,850円まで戻した。'
              '<strong>原油</strong>：WTI 2月限は79.89ドル（-1.04）。攻撃の後に82.18ドルまで上げたが、来年は供給が余るとの見通しと、米国がイランに対話を呼びかけたとの報道で下げた。'
              '<strong>金</strong>：NY金先物2月限は3,603.10ドル（-43.60）。ドル高に押された。'
              '<br><br><strong>政策金利：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '今週は主要中銀の会合がない。'
              '<br><br><strong>地合い：</strong> ドルが強く、円が弱い。攻撃のニュースでも株の下げは小さく、円よりドルが買われた。'
              '日米の金利差がドル円を押し上げ、介入への警戒だけが上を抑えている。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア29・見送り（7位）。ADX22.9、5日ADR 52.1pips（5年比46%）、4H方向はレンジ。昨日、そのレンジを上に抜けた。162.26〜162.50円まで下げて止まれば買い、162.91円の手前で利益を確定する。163円台では買わない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア28・見送り（8位）。ADX11.3、5日ADR 51.3pips（5年比75%）、4H方向はレンジ。円買い介入の影響を直接には受けにくく、ドル高に乗るならこちらが安全である。終値1.0669ドルは、今年の安値1.0663ドルのすぐ上。1.0663ドルを割って15分足が確定し、戻りが止まってから売る。次の目安は1.0615ドル。割れなければ売らない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア54・候補（1位）。ADX28.4、5日ADR 105.6pips（5年比73%）、4H方向は下降。ただし昨日は206.84円から208.08円まで上げ、207.85円で引けた。英国の再開で値動きが戻る。208.08円を超えられずに反落したときだけ、戻りを売る。上に抜けたら売らない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア52・候補（2位）。ADX52.9、5日ADR 66.8pips（5年比61%）、4H方向は下降。下げの流れは12ペアで最もはっきりしている。ただし中国が対抗措置を出せば豪ドルが売られ、流れと逆に跳ねる。今日は売らない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/28 08:04 JST生成分のスコアを使用した。昨日の日中以降の値動きは反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-28 月'

REVIEW_LEAD = ('ドル円は東京の朝の161.85円を安値に、ほぼ一方的に上げた。'
               'ロンドン時間には米軍のキューバ攻撃を受けたドル買いも加わり、7/30以来の高値となる162.91円を付けた。'
               f'NY時間は162.50円まで押し戻された後に買い直され、{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】日銀の委員は利上げに前向きだったのに、なぜ円は売られたのか',
     '08:50に出た12月会合の「主な意見」では、円安で物価が上振れる心配から、利上げを続けるべきだという声が多かった。'
     'しかし市場が探していたのは、1月にも続けて上げるという意見で、それは見当たらなかった。時期やペースは決めず、会合ごとに判断するという姿勢も変わっていない。'
     '急がないと受け止められ、円を買う理由が消えた。同時に出た11月の鉱工業生産が前月比+0.2%（予想+1.3%）と弱かったことも、円買いを遠ざけた。'),
    ('【トピック2】162.26円の壁は、なぜ昨日になって破れたのか（ドル円 高値162.91円・安値161.85円）',
     '12/16と12/17に続けて止められた162.26円を、午前のうちに上へ抜けた。きっかけになるニュースはなく、年末で注文が薄いところに大口のドル買いが入った形である。'
     '抜けた後は円売りが続き、15時台には162.48円まで上げた。'
     '先週まで上値を抑えていた介入への警戒は残っているが、昨日のうちに当局の動きは確認されなかった。'),
    ('【トピック3】キューバへの攻撃で、なぜ円ではなくドルが買われたのか',
     '16時すぎの第一報の直後は、円とドルが両方買われた。その後もドル買いが続いたのは、日本より米国の金利がずっと高く、資金を逃がす先としてドルが選ばれたからである。'
     'ユーロドルは1.0666ドルまで下げ、今年の安値1.0663ドルに迫った。'
     '米国の経済指標は弱かった。11月の財の貿易赤字は1,627億ドルと過去最大、12月のダラス連銀製造業活動指数は-1.9（予想+5.0）である。'
     'それでもドルの下げは162.50円までで止まり、2年債と5年債の入札の後に利回りが上がると再び買われた。'),
]

HANDOVER = (f'本日（12/29火）への引継ぎ：ドル円は{UJ}円と、163円のすぐ下で引けた。'
            '162.26円を保つ間は上向きだが、163円台は7月に介入が入った水準である。'
            '押し目を短く買い、162.91円の手前で降りる。')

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
