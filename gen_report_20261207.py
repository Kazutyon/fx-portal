# -*- coding: utf-8 -*-
"""FX日報 2026-12-07（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-07'
WEEKDAY = '月'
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

HERO_SUB = ('先週末12/4（金）のドル円は、米雇用者数の予想外の減少で161.17円から160.38円まで下げ、160.72円で週を終えた。'
            '今週は12/10未明のFOMCが山場で、今日は米国の主要指標がなく、ベイリー英中銀総裁の発言と次期ECB総裁の公聴会で欧州通貨が動く。')

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('09:40', '🇦🇺 豪', 'ANZ求人広告件数（11月）前月比（要確認）', '低', '—', '+2.2%（要確認）'),
    ('14:00', '🇯🇵 日', '景気先行CI指数（10月・速報値）', '×', '117.1', '116.5'),
    ('14:00', '🇯🇵 日', '景気一致CI指数（10月・速報値）', '×', '119.9（119.3の見方あり・要確認）', '119.5'),
    ('16:00', '🇬🇧 英', 'ロイズ住宅価格（11月）前月比', '△', '+0.2%（要確認）', '-0.6%'),
    ('16:00', '🇬🇧 英', 'ロイズ住宅価格（11月）前年比（要確認）', '△', '—', '-1.2%'),
    ('16:00', '🇩🇪 独', '製造業受注（10月）前月比', '△', '+1.0%（+0.9%の見方あり）', '+4.4%'),
    ('16:00', '🇩🇪 独', '製造業受注（10月）前年比', '△', '+3.1%', '+3.3%'),
    ('17:00', '🇨🇭 ス', '外貨準備高（11月）（要確認）', '低', '—', '7,590億フラン（要確認）'),
    ('17:00', '🇨🇭 ス', '失業率（11月）', '×', '3.1%', '3.0%（3.1%の見方あり・要確認）'),
    ('18:15', '🇬🇧 英', 'ベイリー英中銀総裁 発言', '◎', '要人発言', '—'),
    ('18:30', '🇪🇺 欧', 'センティックス投資家信頼感（12月）（要確認）', '低', '1.9', '2.4'),
    ('19:00', '🇪🇺 欧', '第3四半期GDP（確報値）前期比', '×', '+0.4%', '+0.4%'),
    ('19:00', '🇪🇺 欧', '第3四半期GDP（確報値）前年比', '×', '+1.3%（+1.2%の見方あり・要確認）', '+1.3%'),
    ('19:00', '🇪🇺 欧', '第3四半期雇用者数（確報値）前期比（要確認）', '低', '±0.0%', '±0.0%'),
    ('19:30', '🇬🇧 英', 'ブリーデン英中銀副総裁 発言', '△', '要人発言', '—'),
    ('20:00', '🇧🇷 伯', 'FGVインフレ率 IGP-DI（11月）（要確認）', '低', '6.61%', '5.03%'),
    ('20:25', '🇧🇷 伯', '週次景気動向調査（要確認）', '低', '—', '—'),
    ('20:30', '🇬🇧 英', 'ラムスデン英中銀副総裁 発言', '△', '要人発言', '—'),
    ('22:30', '🇪🇺 欧', 'デコス次期ECB総裁 欧州議会公聴会（時刻は要確認）', '—', '要人発言', '—'),
    ('未定', '🇪🇺 欧', 'ブーン次期ECB理事・ブルネルマイヤー次期ECBチーフエコノミスト 欧州議会公聴会（要確認）', '—', '要人発言', '—'),
    ('未定', '🇫🇷 仏', 'フランス中銀総裁 欧州経済政策研究センター会議出席（要確認）', '低', '要人発言', '—'),
    ('未定', '🇭🇷 クロアチア', 'クロアチア中銀総裁 討論会出席（要確認）', '低', '要人発言', '—'),
    ('未定', '🇯🇵 日', '日銀 債券市場参加者会合（銀行・証券）', '低', '—', '—'),
    ('未定', '🇨🇳 中', '外貨準備高（11月）', '低', '—', '3兆4051億ドル（要確認）'),
    ('25:00', '🇺🇸 米', 'NY連銀 消費者調査 1年先期待インフレ率（11月）', '—', '3.85%（要確認）', '3.91%（要確認）'),
    ('27:00', '🇺🇸 米', '3年債入札（580億ドル）', 'A', '—', '—'),
    ('27:00', '🇧🇷 伯', '貿易収支（週次）（要確認）', '低', '—', '+31.03億ドル'),
    ('29:00', '🇺🇸 米', '消費者信用残高（10月）', 'C', '+130.0億ドル（+141億〜142億ドルの見方あり・要確認）', '+278.39億ドル'),
    ('翌06:45', '🇳🇿 NZ', '第3四半期製造業売上高 前期比', '△', '—', '+0.8%（+3.1%の見方あり・要確認）'),
]
cal_rows = '\n'.join(
    f'            <tr><td>{t}</td><td>{c}</td><td>{n}</td><td>{r}</td><td>{fc}</td><td>{pv}</td></tr>'
    for t, c, n, r, fc, pv in CAL)

# 中銀ファンダメンタルズ（週次更新）
FUND = [
    ('FRB', '🇺🇸 USD', '3.75–4.00%', 'var(--red)', 'タカ派（12/9の利上げは完全に織り込み、焦点は来年の見通し）',
     '誘導目標レンジは3.75〜4.00%。次回FOMCは12/9で、結果は日本時間12/10 04:00、ウォーシュ議長の会見は04:30。4.00〜4.25%への0.25%の利上げは完全に織り込まれ、0.5%の大幅利上げの確率は雇用統計の前の10%から3%へ下がった。11月の雇用者数は0.6万人減と予想外に減り、9月・10月分も合わせて7.8万人下方修正された。平均時給も前月比+0.2%に鈍り、来年の利上げの織り込みは「あと4回近く」から「少なくとも2回」へ後退した。それでも1月の連続利上げは8割程度織り込まれている。9月の金利見通しの中央値は4.00〜4.25%で、今回の見通しで来年の利上げ回数が市場の想定より少なければドル売り、多ければドル買い。'),
    ('日銀', '🇯🇵 JPY', '1.25%', 'var(--blue)', 'タカ派（12/18会合での利上げ観測）',
     '無担保コール翌日物の誘導目標は1.25%、次回会合は12/18。11/30に植田総裁が物価高と円安への警戒を示し、12月利上げの観測が続く。12/3の日米財務相会談は円安への警戒を共有したが、協調介入には触れず、ドル円は160円台を保った。日本の当局は値動きの速さを重く見ており、160円台後半から161円台では介入への警戒が上値を抑える。今日は日銀の債券市場参加者会合、12/8は第3四半期GDPの改定値。'),
    ('ECB', '🇪🇺 EUR', '2.50%', 'var(--red)', 'タカ派寄り（独連銀総裁は追加引き締めに言及）',
     '預金ファシリティ金利は2.50%（主要リファイナンス金利2.65%）、次回理事会は12/17。11月のユーロ圏消費者物価は前年比3.7%と10月の4.0%から鈍り、急ピッチの利上げ観測は後退した。一方で12/4にはナーゲル独連銀総裁が「インフレ率は依然として高過ぎる」とし、追加の引き締めが必要になると述べた。今日は次期総裁に指名されたデコス氏が欧州議会の公聴会に出る。12/10からECBは発言を控える期間に入る。'),
    ('BOE', '🇬🇧 GBP', '4.00%', 'var(--red)', 'タカ派（12月利上げ観測、ただし委員の発言は割れる）',
     '11/5の会合で4.00%へ利上げ、次回は12/17。英国のインフレは来年初めに4%を超える見通しで、需要の底堅さを理由にあと2回の利上げを見込むエコノミストもいる。ただ委員の発言は割れ、12月の利上げが確実かどうかには疑問が出ている。ポンドドルは12/4に1.2919ドルまで下げて約20カ月ぶりの安値を付けた。今日はベイリー総裁（18:15）、ブリーデン副総裁（19:30）、ラムスデン副総裁（20:30）が相次いで話す。'),
    ('RBA', '🇦🇺 AUD', '4.85%', 'var(--red)', 'タカ派（12/8は据え置きで高い金利を長く保つ見通し）',
     '11/3の会合で4.85%へ利上げ、次回は12/8（声明12:30、ブロック総裁の会見13:30）。インフレの高止まりを理由に、今回は据え置きのうえで高い金利を長く保つ姿勢を示すとの見方が中心。12/4の豪ドル円は株安で106.78円から105.54円まで下げ、105.81円で引けた。投機筋の豪ドルの持ち高は売り越しに転じた。'),
    ('RBNZ', '🇳🇿 NZD', '2.75%', 'var(--red)', 'タカ派寄り（9月利上げ後は据え置き）',
     '9月に2.75%へ利上げした後は据え置き、次回は12/9（声明10:00、ブレマン総裁の会見11:00）。NZ総選挙後も現政権が多数派を保つ見通しで、物価安定を軸にした運営が続く。会合前の市場予想は要確認。12/4のNZドル円は株安で86.42円まで下げた。'),
    ('BOC', '🇨🇦 CAD', '2.50%', 'var(--red)', 'タカ派転換（10月利上げ、雇用の改善で利上げ姿勢を支える）',
     '10/28の会合で2.50%へ利上げ、次回は12/9（声明23:45、マックレム総裁の会見24:30）。12/4の11月雇用統計は雇用者数が2.39万人増と予想を上回り、失業率は6.4%と予想の6.6〜6.7%を下回った。フルタイムの雇用が4.72万人増えたことで、カナダドルは対ドルで買われ、カナダ円は113.23円まで上げた。'),
    ('SNB', '🇨🇭 CHF', '0.00%', 'var(--muted)', 'ハト派〜中立（据え置き継続、フラン高を警戒）',
     '2025年6月に0.00%へ下げて以降据え置き、次回は12/10（声明17:30、シュレーゲル総裁の会見18:00）。ドルスイスは12/4の米雇用統計の後、0.8542フランから0.8490フランまで下げた。今日は17:00に11月の失業率と外貨準備高が出る。'),
]
fund_rows = '\n'.join(f'''            <tr>
              <td>{b}</td><td>{c}</td><td><strong>{r}</strong></td>
              <td style="color:{col};">{s}</td>
              <td style="font-size:12px;">{bg}</td>
            </tr>''' for b, c, r, col, s, bg in FUND)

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
        <h3>米雇用者数の減少でドルは週末に売られたが、FOMCでの利上げの見方は崩れていない。今週はドル円が160.38円を割るか、161.17円を超えるかをFOMCの金利見通しで確かめる週</h3>
        <p>先週末の雇用統計は、雇用者数の減少と賃金の伸びの鈍化が重なり、米金利の低下を通じてドルを売らせた。それでもドル円の下げは80銭ほどで止まった。12/9の利上げはそのまま織り込まれ、米10年債利回りも5%台を保ったからだ。今週の主役は、日本時間12/10 04:00に出るFOMCの金利見通しになる。来年の利上げ回数が市場の想定より少なければドル売り、多ければドル買いが進む。今日は米国の主要指標がなく、ドル円は160.38円と161.17円の間で動きやすい。欧州時間は英中銀の3人の発言と次期ECB総裁の公聴会で、ポンドとユーロが先に動く。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>EUR/USD 🇪🇺🇺🇸</h3>
        <p>4時間足デイトレ適性は2位（12/4 05:14時点、スコア64・候補、ADX34.3、方向は下降）。ADXが30を超え、下向きの流れがはっきりしている。先週末はロンドンで1.0790ドルまで下げて2025年4月以来の安値を付けたが、米雇用統計の後は1.0860ドルまで買い戻され、1.0827ドルで引けた。今朝は1.0820ドル前後。戻りが1.0860ドルに届かずに15分・30分足で陰線が出れば売りを考え、1.0800ドル、その下の1.0790ドルを目安にする。1.0860ドルを明確に超えれば、下降の流れはいったん止まる。今日は22:30の次期ECB総裁の公聴会で、利上げに前向きな発言が出ればユーロ買いが入る。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--orange,#e67e22)">MEDIUM</h3>
        <p>VIXは21.68（+3.22）と、警戒の目安の20を再び上回った。オープンAIの売上高が社内目標を下回ったとの報道でAI関連株が売られ、半導体株指数は6.40%下げた。エヌビディアの四半期報告書の提出が遅れるとの見方も重なった。ビットコインは暗号技術の安全性への懸念で5万ドルを割った。今日の指標は小粒だが、今週はRBA（12/8）、FOMC・RBNZ・BOC（12/9）、SNBと米CPI（12/10）が続き、12/11には米国のつなぎ予算が期限を迎える。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>6件</h3>
        <p>独 製造業受注(16:00)、英 ベイリー英中銀総裁(18:15)、欧 第3四半期GDP確報値(19:00)、欧 デコス次期ECB総裁 公聴会(22:30)、米 NY連銀期待インフレ率(25:00)、米 3年債入札(27:00)。米国の主要な経済指標の発表はない。</p>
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
              <li>16:00 🇩🇪 独 製造業受注（10月）前月比 予想+1.0%・前回+4.4%（△）</li>
              <li>18:15 🇬🇧 英 ベイリー英中銀総裁 発言（◎）</li>
              <li>19:00 🇪🇺 欧 第3四半期GDP（確報値）前期比 予想+0.4%・前回+0.4%（×）</li>
              <li>19:30 🇬🇧 英 ブリーデン英中銀副総裁 発言（△）、20:30 ラムスデン英中銀副総裁 発言（△）</li>
              <li>22:30 🇪🇺 欧 デコス次期ECB総裁 欧州議会公聴会（時刻は要確認）</li>
              <li>25:00 🇺🇸 米 NY連銀 1年先期待インフレ率（11月）</li>
              <li>27:00 🇺🇸 米 3年債入札（580億ドル）（A）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>ドル円：160.38円と161.17円</strong>：先週末の安値は雇用統計直後の160.38円、高値は発表前の161.17円。今朝は160.70円付近で動いている。上は12/2の高値161.48円が最初の節目で、超えると162.00円が視野に入るが、161円台では介入への警戒で上値が重い。下は節目の160.00円、割り込むと21日移動平均線の159.53円が目安。今日は米国の指標がないため、15分・30分足で160.38〜161.17円のどちらかを抜けた方向についていく。ドル円1カ月物の予想変動率は7.69%から7.20%へ下がり、急な値動きへの備えは減っている。</li>
              <li><strong>今週のFOMC：利上げより金利見通し</strong>：12/9の会合で4.00〜4.25%への利上げは確実視されている。焦点は同時に出る政策金利の見通しで、9月時点の来年末の中央値は4.00〜4.25%（今回の利上げで打ち止め）だった。市場は1月の連続利上げを8割程度織り込んでおり、見通しの中央値が市場に届かなければ米金利の低下でドル売り、届けばドル買い。FRB高官は12/10まで発言を控えている。</li>
              <li><strong>ポンド：英中銀の3人の発言</strong>：今日は18:15のベイリー総裁を皮切りに、ブリーデン副総裁、ラムスデン副総裁が続けて話す。12/17の利上げが確実かどうか疑問が出ているなかで、利上げに前向きな発言が出ればポンド買い、慎重ならポンド売り。ポンドドルは先週末に1.2919ドルまで下げた後、1.3014ドルまで戻した。1.30ドル台を保てるかが目安になる。</li>
              <li><strong>ユーロ：次期ECB総裁の公聴会</strong>：次期総裁に指名されたデコス氏が今夜、欧州議会の公聴会に出る。先週末はナーゲル独連銀総裁が追加の引き締めに言及し、ユーロの下げを和らげた。デコス氏が物価への警戒を示せば、ユーロドルは1.0860ドルを試す。</li>
              <li><strong>AI株とリスク回避の円買い</strong>：先週末はオープンAIの売上高の報道で日経平均が1,665円安となり、東京時間に円が買われた。今週からナスダックの23時間取引が始まり、日本時間の日中も米国株が売買される（開始時刻は要確認）。AI関連株の売りが東京時間に出れば、円買いがドル円を押し下げる。</li>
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
          <strong>VIX</strong>：21.68（+3.22）。AI関連株の売りで再び20を上回った。<strong>米国債利回り</strong>：10年債5.012%（-0.064）、2年債4.802%（-0.060）。雇用統計の下振れで10年債は一時4.99%台へ下げたが、5%台に戻して終えた。2-10年差は約+21bp。<strong>ドルインデックス（DXY）</strong>：104.94（-0.10）。雇用統計の前に105.31まで上げて年初来高値を更新した後、上げ幅を消した。<strong>金</strong>：NY金先物2月限は3日続伸し、3,780〜3,810ドル台で終えた（終値は要確認）。来年の米利上げ観測の後退とドル安で買われた。<strong>原油</strong>：WTI 1月限は83ドル台前半で続落（-1.2〜1.3ドル）。株安と暗号資産の急落でリスク資産が手放されたほか、来年の世界的な供給過剰への懸念も重しになった。イスラエルで反ネタニヤフ陣営が組閣を進めているとの報道もあり、中東の緊張が和らぐとの見方が出た（要確認）。<strong>株式</strong>：ダウ50,760.79ドル（-396.08）、S&amp;P500 7,297.07（-1.47%）、ナスダック24,186.78（-2.37%）、半導体株指数-6.40%。日経平均は59,944.73円（-1,665.17円）。<br><br><strong>政策金利（12/7確認）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、RBNZ・BOC・FRB 12/9（FOMCの結果は日本時間12/10 04:00）、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 7日 ベイリー英中銀総裁・次期ECB総裁公聴会・米3年債入札、8日 日本GDP改定値・RBA（12:30）・米10年債入札、9日 RBNZ（10:00）・中国CPI・ラガルドECB総裁・BOC（23:45）、10日 FOMC（04:00）・ウォーシュ議長会見（04:30）・SNB（17:30）・米CPI（22:30、予想 前月比+0.1%・コア+0.2%）・米30年債入札、11日 英GDP・米つなぎ予算の期限・ウォラーFRB理事とクックFRB理事の発言。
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
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア64・候補（2位）。ADX34.3、5日ADR 52.5pips（5年比77%）、4H方向は下降。先週末は1.0790ドルの安値から雇用統計で1.0860ドルまで戻した。戻りが1.0860ドルで止まるかを見て、止まれば15分・30分足の陰線で売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア75・適（1位）。ADX31.4、5日ADR 61.5pips（5年比104%）、4H方向は上昇。ただ先週末は雇用統計で0.8542フランから0.8490フランまで下げ、上昇の流れが試されている。0.8490フランを保てば押し目買い、割れれば見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア60・候補（3位）。ADX23.1、5日ADR 103.2pips（5年比95%）、4H方向は下降。先週末は株安で豪ドルが売られ、下げの流れが鈍った。明日12:30のRBAで高い金利を長く保つ姿勢が示されれば、豪ドル買いで下降の流れに戻る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>NZD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア45・見送り（4位）。ADX30.3、5日ADR 33.6pips（5年比64%）、4H方向は下降。方向ははっきりしているが値幅が小さい。12/9 10:00のRBNZで値幅が出るまで優先度は低い。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア43・見送り（5位）。ADX28.2、5日ADR 62.0pips（5年比55%）、4H方向は上昇。160.38円の安値を保ち、上昇の流れは残る。ただ161円台は介入への警戒、160円割れはFOMC待ちで、今日は160.38〜161.17円を抜けるまで手を出さない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/12/04 05:14 JST生成分のスコアを使用した。先週末の雇用統計による値動きは反映されていない。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-04 金）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は160円台後半で始まり、東京午前は雇用統計への期待でドル買いが進んだが、午後はAI関連株の急落で円が買われた。ロンドンでは米国の利上げ観測を背景にドルが全面的に買われ、161.17円の高値を付けた。NYでは雇用者数の予想外の減少でドルが売られて160.38円まで下げ、160.72円で週を終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：トランプ発言でドル買い、オープンAI報道で円買いへ（ドル円 高値161.13円）</div>
            午前は、トランプ大統領が「ウォーシュFRB議長から雇用統計が非常に強いと伝えられた」と明かしたことでドルが買われた。日米財務相会談が強い円安けん制にならなかったことも円売りを促した。ところが米紙が、オープンAIの売上高が社内目標を20%以上下回っていると報じると、韓国・台湾株とともに日経平均が急落し、高値から2,000円以上下げて1,665円安で引けた。ドル円は160.66円まで下げた。FRB議長はすでに発言を控える期間に入っており、トランプ発言の真偽が確かめられなかったことも、ドルの上値を重くした。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】ロンドン：ドル全面高、ユーロドルは1.08ドルを割り込む（ユーロドル 安値1.0790ドル）</div>
            欧州株が底堅く推移し、リスク回避の動きは一服した。雇用統計を前に、来年1月の米利上げの織り込みが7割を超えるとドルが全面的に買われ、ドル指数は年初来高値を更新した。ユーロドルは1.08ドルを割り込み、2025年4月以来の安値を付けた。ポンドドルも約20カ月ぶりの安値まで下げ、ドル円は161.17円まで上げた。雇用統計が強いという見方に賭けたドル買いが、発表前に積み上がっていた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：雇用者数が予想外の減少、ドル売りでも下げは80銭で止まる（ドル円 安値160.38円）</div>
            11月の雇用者数は予想の増加に反して減り、過去2カ月分も下方修正された。平均時給の伸びも鈍った。失業率は4.0%へ下がったが、労働参加率の低下によるもので、雇用の改善とは受け止められなかった。米10年債利回りが一時4.99%台へ下がり、発表前に積み上がったドル買いが巻き戻されて、ドル円は160.38円まで下げた。ただ来週の利上げの見方は変わらず、10年債利回りも5%台に戻したため、売りは長続きしなかった。ミシガン大学消費者信頼感指数の上振れもドルの下げを和らげた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】カナダは雇用が上振れ、欧州からは利上げ寄りの発言（カナダ円 高値113.23円）</div>
            同時刻に出たカナダの11月雇用統計は、雇用者数が予想を上回って増え、失業率も予想より低い6.4%だった。ドル売りとカナダドル買いが重なり、カナダ円は113.23円まで上げた。ユーロ圏では、ナーゲル独連銀総裁がインフレ率は依然として高過ぎるとし、追加の引き締めに言及した。ドル売りに欧州の利上げ寄りの発言が加わり、ユーロドルは1.0860ドルまで戻した。一方、豪ドル円は株安で105.54円まで下げ、資源国通貨の中でも明暗が分かれた。
          </div>
          <div class="handover">
            <strong>本日（12/7月）への引継ぎ：先週末は、雇用統計を前に積み上がったドル買いが、予想外の雇用減で巻き戻された一日だった。ドル円は160.72円、ユーロドルは1.0827ドル、ユーロ円は173.99円、ポンド円は208.73円、豪ドル円は105.81円で週を終えた。それでも12/9の利上げの見方は変わらず、ドル円の下げは小幅にとどまった。週明けの早朝はドル円が160.70円付近、ユーロドルが1.0820ドル前後で小動き。今日は米国の主要指標がなく、欧州時間の英中銀の発言と次期ECB総裁の公聴会でポンドとユーロが動き、ドル円は160.38〜161.17円の範囲でFOMCを待つ。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、25:00は12/8火01:00、27:00は03:00、29:00は05:00）。冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標、「—」は重要度の付与がない項目。</p>
      </div>

      <div class="panel full" id="fundamentals">
        <div class="panel-head">
          <h3>🏦 主要中銀ファンダメンタルズ（週次更新）</h3>
          <span>{TODAY} 現在</span>
        </div>
        <table class="fx-table">
          <thead><tr><th>中銀</th><th>通貨</th><th>政策金利</th><th>スタンス</th><th>背景・理由</th></tr></thead>
          <tbody>
{fund_rows}
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin:12px 0 0;">※ {TODAY}時点。政策金利は複数の情報で一致を確認。最新情報は各中銀の公式サイトでご確認ください。</p>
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
