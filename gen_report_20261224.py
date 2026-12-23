# -*- coding: utf-8 -*-
"""FX日報 2026-12-24（木）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-24'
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

# 12/23の終値（07:03時点の確定値）
UJ = '161.82'
EU = '1.0676'

HERO_SUB = (f'昨日12/23（水）は米コアPCE価格指数が予想を上回ってドルが買われたが、ドル円は162円の手前で押し戻され、{UJ}円で引けた。'
            '今日はクリスマス前日で欧米の市場が休場か短縮取引になる。材料は午前の植田日銀総裁の講演に絞られる。')

SUMMARY_H3 = '米国の物価は強いのにドル円は162円を超えられない。今日動かす材料は植田総裁の講演だけ'

SUMMARY_P = ('昨日の米コアPCE価格指数は予想より強く、FRBが1月も利上げするという見方を裏づけた。'
             'それでもドルの上げが続かなかったのは、利上げがすでに8割以上織り込まれていたうえ、162円に近づくと政府・日銀の円買い介入が警戒されるからである。'
             '今日は米国の経済指標がなく、午前の植田総裁の講演が円の向きを決める。次の利上げの時期に踏み込めば円買い、12/18の会見と同じく時期をぼかせば円売りになる。'
             '夜は参加者がほとんどいなくなり、少ない注文でも値が飛ぶ。講演の後に動きが出なければ、無理に取引する日ではない。')

TOP_PAIR_H3 = 'EUR/AUD 🇪🇺🇦🇺'
TOP_PAIR_P = ('4時間足デイトレ適性は1位（12/23 08:54時点、スコア63・候補）。ADXは41.2で、12ペアのうちはっきり下降の流れが出ているのはこのペアだけ。5日ADRは84.9pipsで5年平均の78%。'
              'ユーロは、フランスが大統領選を4月に前倒しすると発表し、政治の不安で売られやすくなった。豪ドルは、豪中銀が引き締めを続ける姿勢を保っているうえ、米中の貿易休戦の延長と株高が追い風になる。'
              '昨日のNY終値から計算した水準は1.641豪ドル付近で、前日の1.645豪ドル付近から下げた。'
              '15分・30分足で戻りが止まり、陰線が出てから売る。前日の水準の1.645豪ドルを上回って足が固まれば売らない。'
              '中国がレアアースの輸出規制を打ち出すと、豪ドルが売られて流れが逆になる。欧州勢が少ない日なので、入るなら夕方までに終える。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('大きな米指標はなく、VIXは15.70（-1.65）まで下がった。トランプ大統領がイランへの差し迫った軍事行動の計画はないと述べ、中東への不安も和らいだ。'
          '危ないのは参加者の少なさである。昨日もドル円は162円の手前から、介入の観測が出ていないのに短い時間で40銭近く下げた。'
          '162円に近い所で円買い介入が入れば、薄い市場では下げが普段より大きくなる。'
          '対中半導体の輸出規制法案にトランプ大統領が署名するかどうかも決まっておらず、発表は時刻を選ばない。')

KEY_COUNT = '1件'
KEY_P = ('植田日銀総裁の講演（10:05・時刻は要確認）。'
         'ほかは企業向けサービス価格指数(08:50)、景気動向指数・改定値(14:00)で、為替への影響は小さい。'
         '米国の経済指標とFRB高官の講演の予定はない。米国株は27:00、米国債は28:00までの短縮取引。')

CAL = [
    ('08:50', '🇯🇵 日', '企業向けサービス価格指数（11月）前年比', '低', '+4.0%', '+4.2%'),
    ('08:50', '🇯🇵 日', '対外証券投資・中長期債（12/12〜12/18）', '低', '—', '+6115億円（要確認）'),
    ('08:50', '🇯🇵 日', '対外証券投資・株式（12/12〜12/18）', '低', '—', '+7939億円（要確認）'),
    ('08:50', '🇯🇵 日', '対内証券投資・中長期債（12/12〜12/18）', '低', '—', '+7280億円（要確認）'),
    ('08:50', '🇯🇵 日', '対内証券投資・株式（12/12〜12/18）', '低', '—', '-5471億円（要確認）'),
    ('10:05', '🇯🇵 日', '植田日銀総裁 講演（経団連審議員会）（時刻は要確認）', '◎', '—', '—'),
    ('14:00', '🇯🇵 日', '景気動向指数・改定値（10月）先行指数', '×', '117.3（要確認）', '117.3'),
    ('14:00', '🇯🇵 日', '景気動向指数・改定値（10月）一致指数', '×', '119.2（要確認）', '119.2'),
    ('16:02', '🇨🇳 中', '対内直接投資（11月）年初来前年比（要確認）', '低', '—', '-2.4%'),
    ('終日', '🇩🇪 独', '株式市場 休場（クリスマスイブ）', '—', '—', '—'),
    ('27:00', '🇺🇸 米', '株式市場 短縮取引の終了', '—', '—', '—'),
    ('28:00', '🇺🇸 米', '債券市場 短縮取引の終了', '—', '—', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（27:00は12/25金03:00、28:00は12/25金04:00）。冬時間のため米東部時間+14時間で換算。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            '米新規失業保険申請件数は、休日のため12/23（水）22:30に前倒しで発表済み。FRBの公式予定表に本日の講演・証言の予定はない。')

POINTS_LIST = '''              <li>08:50 🇯🇵 企業向けサービス価格指数（11月）前年比 予想+4.0%・前回+4.2%（低）</li>
              <li>10:05 🇯🇵 植田日銀総裁 講演（経団連審議員会・時刻は要確認）（◎）</li>
              <li>14:00 🇯🇵 景気動向指数・改定値（10月）（×）</li>
              <li>27:00 🇺🇸 米国株の短縮取引が終了</li>
              <li>28:00 🇺🇸 米国債の短縮取引が終了</li>'''

OTHER_POINTS = f'''              <li><strong>植田総裁の講演</strong>：日銀は12/18に1.50%へ利上げしたが、総裁は次の時期を「予断を持っていない」とだけ述べ、円は売られた。今日の聞きどころは、次の利上げの時期、来年の春闘の賃上げ、円安が物価に与える影響の3点。円安の影響を強く語れば、利上げが早まるとの見方から円が買われる。会見と同じ説明にとどまれば、円は売られてドル円は162円に近づく。見出しの直後は上下に振れるので、15分足が確定してから向きを判断する。</li>
              <li><strong>ドル円：161.51円と161.95円</strong>：昨日の安値と高値で、{UJ}円で引けた。上は161.95円、その上が162.00円と12/17の高値162.26円。下は161.51円、その下が12/22の安値161.37円と12/18の安値160.78円。162円に近い所では買わない。介入への警戒で買いが細り、下げるときは速い。</li>
              <li><strong>対中半導体の輸出規制と米中関係</strong>：米中は貿易休戦を6カ月延長することで合意した。来年1/10の期限が7/10まで延びる見通しで、株と豪ドルの支えになる。一方で中国は、米議会が可決した半導体の規制法案への対抗として、レアアースの輸出規制を検討している。トランプ大統領が法案に署名すれば株安と円買い、見送れば株高と円売りになる。</li>
              <li><strong>ユーロドル：1.0663ドル</strong>：12/16に付けた1年9カ月ぶりの安値で、昨日は1.0664ドルまで迫って止まった。フランスの大統領選の前倒しと米国の利上げ観測が重なり、戻りは弱い。ここを割れば下げが広がるが、欧州の休場で参加者が少なく、今日のうちに抜けても続きにくい。</li>
              <li><strong>原油</strong>：トランプ大統領の発言を受けてWTIは81ドル台へ下げた。物価を押し上げる力が弱まるので、ドルの支えが一つ減る。原油安はカナダドルの重しになる。</li>
              <li><strong>12/25（金）以降の予定</strong>：12/25（金）は08:30に東京都区部CPI（生鮮食品を除く前年比の予想+3.2%、前回+2.9%）。予想どおりなら伸びが加速し、日銀の追加利上げを後押しする円買いの材料になる。同じ日に来年度の当初予算案が閣議決定される予定で、一般会計は過去最大の151.7兆円。日本以外のほとんどの市場は休場。12/28（月）は英国などが休場で、米国は通常取引に戻る。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：15.70（-1.65）。半導体株の売りが一服し、中東への不安も和らいで下がった。'
              '<strong>米国債利回り</strong>：10年債5.02%（横ばい）、2年債4.86%（+0.01）、30年債5.41%（ほぼ横ばい）。強い物価指標は織り込みの範囲内で、金利はほとんど動かなかった。'
              '<strong>ドルインデックス（DXY）</strong>：昨日は一時106.48まで上昇した。'
              '<strong>金</strong>：NY金先物2月限は3,618.60ドル（+11.30）と反発。'
              '<strong>原油</strong>：WTI 2月限は81.29ドル（-3.05）と反落。トランプ大統領がイスラエルのアイゼンコット首相との会談を経て、イランへの軍事行動は今のところ予定していないと述べ、供給への不安が後退した。'
              '<strong>株式</strong>：ダウ50,106.46ドル（+325.23）、ナスダック25,028.96（+282.98）、S&amp;P500 7,378.44（+60.37）。独DAXは+1.41%。日経平均は60,196.63円（-816.97）と下げたが、CME日経平均先物は61,190円まで戻した。'
              '<br><br><strong>地合い：</strong> 半導体株が買い戻され、米中の休戦延長も加わって、市場は株を買う向きに戻った。円は売られやすい。ただ今日は欧米の参加者がほとんどいないため、流れは続きにくい。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア63・候補（1位）。ADX41.2、5日ADR 84.9pips（5年比78%）、4H方向は下降。フランスの政治不安でユーロが弱く、米中の休戦延長と株高で豪ドルが強い。戻りの陰線で売る。1.645豪ドルを上回って固まれば見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア59・候補（2位）。ADX41.9、5日ADR 116.1pips（5年比80%）、4H方向はレンジに変わった。昨日は205.96〜206.92円で動き、206.37円で引けた。英景気の鈍さがポンドの重しで、植田総裁の講演で円が買われれば205.96円を試す。講演の結果が出て、15分足が確定してから入る。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア44・見送り（3位）。ADX29.1、5日ADR 88.3pips（5年比75%）、4H方向はレンジ。昨日は172.49〜173.01円で、172.76円で引けた。円買いの材料が出たときはユーロの弱さも重なって下げやすいが、流れが出ていないので優先度は低い。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア34・見送り（10位）。ADX27.8、5日ADR 68.3pips（5年比61%）、4H方向はレンジ。上は162円手前で介入が警戒され、下は米国の利上げ観測が支える。161.51〜161.95円の中では手を出さない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/23 08:54 JST生成分のスコアを使用した。12/23の日中以降の値動きは反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-23 水'

REVIEW_LEAD = ('ドル円は東京の午前に161.51円の安値を付けた後、日経平均の下げで円買いが混じりながらも底堅く推移し、ロンドンで欧州株高と原油安を受けて161.80円台へ上げた。'
               'NYでは強い米物価指標で161.95円まで買われたが、162円の手前で急に売られ、161.57円まで下げた。'
               f'その後は買い戻され、前日より14銭高い{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】米国の物価は予想より強かったのに、ドル円はなぜ162円を超えられなかったのか（高値161.95円・安値161.51円）',
     '市場が心配していたのは、原油高のなかで米国の物価が下がらなくなることだった。'
     '11月のコアPCE価格指数は前年比+3.4%と予想の+3.3%を上回り、約3年ぶりの高さになった。FRBが1月も利上げするとの見方が裏づけられ、ドルが買われた。'
     'ただ1月の利上げはすでに約85%織り込まれていて、確率は発表の後もほとんど変わらなかった。新しくドルを買う理由にはならず、米10年債利回りも動かなかった。'
     '同じ日に出た新築住宅販売件数は56.2万件と予想の65.0万件を大きく下回り、高い金利が住宅を冷やしていることも示した。'
     '162円に近づくと、政府・日銀の円買い介入を警戒した売りが出た。介入が入ったとの観測は出ておらず、参加者が少ないために下げが速くなった。'),
    ('【トピック2】フランスの大統領選が前倒し、ユーロは1年9カ月ぶりの安値に接近（ユーロドル 高値1.0704ドル・安値1.0664ドル）',
     'フランス大統領府が、来年の大統領選を4/11と4/25に前倒しすると発表した。'
     '過去の大統領選では、投票が近づくにつれてユーロが対ドルで下げてきた。フランス国債はすでに大きく売られ、10年債利回りは格付けの低いギリシャを上回っている。'
     '選挙が早まれば、政治の不安が相場に表れる時期も早まる。'
     f'米国の利上げ観測によるドル買いも重なり、ユーロドルは12/16の安値1.0663ドルに迫った後、{EU}ドルで引けた。'
     '欧州株は上昇しており、欧州全体から資金が逃げているわけではない。売りはユーロという通貨に集まっている。'),
]

HANDOVER = ('本日（12/24木）への引継ぎ：昨日は、強い米指標でも162円を超えられず、ユーロは安値圏のまま引けた。'
            f'ドル円は{UJ}円。今日は植田総裁の講演で円の向きを確かめる。夜は市場がほぼ止まるので、新しく持ち高を作るのは夕方までにする。')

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
              <li>休場：ドイツの株式市場（クリスマスイブ）。</li>
              <li>短縮取引：米国株は12/25（金）03:00まで、米国債は12/25（金）04:00まで。英国・香港・オーストラリアの株式市場も短縮取引。</li>
              <li>東京市場は通常どおり。12/25（金）は日本以外のほとんどの市場が休場。</li>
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
