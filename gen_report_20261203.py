# -*- coding: utf-8 -*-
"""FX日報 2026-12-03（木）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-03'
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

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）


HERO_SUB = ('12/2（水）のドル円は、ロンドンで161.48円まで上げたあと、米ADP雇用者数の下振れと日米財務相の会談が決まったことで伸び悩み、160円台後半で終えた。'
            '本日は夜の片山財務相とベッセント米財務長官の会談と24:00の米ISM非製造業景況指数が焦点で、161円台で円安へのけん制が強まるか、ドル買いが続くかを確かめる。')

CAL = [
    ('00:30', '🇺🇸 米', 'EIA週間原油在庫（発表済み）', 'BB', '+100万バレル', '+110.9万バレル'),
    ('09:00', '🇳🇿 NZ', 'ANZ商品価格指数（11月）前月比（要確認）', '低', '—', '+0.6%'),
    ('09:30', '🇦🇺 豪', '貿易収支（10月）', '◎', '+15.11億豪ドル（要確認）', '+28.26億豪ドル'),
    ('10:45', '🇨🇳 中', 'RatingDog PMI（11月）（要確認）', '○', '50.6〜50.7（要確認）', '50.8'),
    ('12:35', '🇯🇵 日', '10年利付国債入札', '○', '—', '—'),
    ('17:15', '🇪🇸 西', 'サービス業PMI（11月）（要確認）', '低', '56.1', '57.2'),
    ('17:45', '🇮🇹 伊', 'サービス業PMI（11月）（要確認）', '低', '51.8', '52.0'),
    ('17:50', '🇫🇷 仏', 'サービス業PMI（11月・改定値）', '×', '46.6', '46.6'),
    ('17:55', '🇩🇪 独', 'サービス業PMI（11月・改定値）', '×', '54.0', '54.0'),
    ('18:00', '🇪🇺 欧', 'サービス業PMI（11月・改定値）', '×', '51.2', '51.2'),
    ('18:00', '🇪🇺 欧', 'ラガルドECB総裁 発言', '◎', '要人発言', '—'),
    ('18:30', '🇬🇧 英', 'サービス業PMI（11月・改定値）', '△', '52.0', '52.0'),
    ('19:00', '🇪🇺 欧', '生産者物価指数（10月）前月比', '×', '+1.5%', '+2.5%'),
    ('19:00', '🇪🇺 欧', '生産者物価指数（10月）前年比（要確認）', '×', '+12.6%', '+11.1%'),
    ('19:18', '🇫🇷 仏', '10年債入札（要確認）', '低', '—', '—'),
    ('19:30', '🇺🇸 米', 'チャレンジャー人員削減予定数（11月）前年比', 'C', '—', '-71.3%'),
    ('22:30', '🇨🇦 加', '第3四半期 労働生産性 前期比', '△', '-0.3%（要確認）', '+1.0%'),
    ('22:30', '🇺🇸 米', '新規失業保険申請件数（前週分）', 'AA', '19.2万件', '18.9万件'),
    ('23:45', '🇺🇸 米', 'サービス業PMI（11月・改定値）', 'C', '54.7', '54.7'),
    ('24:00', '🇺🇸 米', 'ISM非製造業景況指数（11月）', 'S', '54.6', '54.5'),
    ('24:00', '🇺🇸 米', '製造業受注（10月）前月比', 'BB', '+0.4%', '+1.8%'),
    ('24:00', '🇺🇸 米', 'フアン・エヌビディアCEO 上院銀行委員会 公開公聴会', '—', 'イベント', '—'),
    ('24:30', '🇺🇸 米', 'EIA週間天然ガス貯蔵量', 'B', '-220億立方フィート（要確認）', '-240億立方フィート'),
    ('夜', '🇯🇵🇺🇸 日米', '片山財務相・ベッセント米財務長官 オンライン会談（時刻未定）', '—', 'イベント', '—'),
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
        <h3>ドル円は161円台半ばで上げ止まり、160円台後半へ。今日は夜の日米財務相会談と24:00の米ISM非製造業で、161円台を保てるかを確かめる</h3>
        <p>昨日のドル円は、ロンドンで円売りが勢いづき161.48円まで上げた。その後、米ADP雇用者数が予想を下回って米金利が下がり、さらに日米の財務相が今日会談すると明らかになったことで、上値を追う買いが止まった。今日は2つの経路でドル円に効く。1つは日米財務相の会談で、円安への懸念を共有する内容が出れば、介入の下地が整ったとみて円が買われる。もう1つは24:00のISM非製造業景況指数で、予想54.6を上回れば来週のFOMCに向けて米国の追加利上げ観測が続き、ドル買いが戻る。上方向の流れは残るが、会談の結果が出るまでは161円台の買いを控え、押し目を待つ。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>USD/JPY 🇺🇸🇯🇵</h3>
        <p>4時間足デイトレ適性は5位（12/3 00:41時点、スコア41・見送り、ADX26.5、方向は上昇）。5日ADRは59.9pipsで5年平均の54%と値幅は小さいが、方向ははっきり上向き。昨日は東京で160.43円まで下げてから戻し、ロンドンで161.48円の高値を付けた。ADPの下振れでは160.80円台まで下げ、160円台後半で終えた。今日は160.43円を割らずに15分・30分足で押し目を作れば陽線で買い、161.48円が上値の目安。会談で円安へのけん制が強まり160.43円を割れば、160.00円まで下げが広がる。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--red)">HIGH</h3>
        <p>ドル円は7月末の協調介入以来の161円台に入り、今夜は日米財務相の会談がある。ドル円1週間物の予想変動率は8%台へ上がり、急な値動きへの備えが増えている。24:00にはフアン・エヌビディアCEOの上院公聴会が始まり、AI関連株が売られれば円買いにつながる。米国株はダウが7日続伸した一方、ナスダックは下げた。ホルムズ海峡での船舶攻撃が続き、原油は87ドル近くで高止まりしている。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>7件</h3>
        <p>豪 貿易収支(09:30)、中 RatingDog PMI(10:45)、日 10年債入札(12:35)、欧 ラガルドECB総裁(18:00)、米 新規失業保険申請件数(22:30)、米 ISM非製造業景況指数(24:00)、米 製造業受注(24:00)。ほかに日米財務相会談（夜）とフアンCEO公聴会(24:00)。</p>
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
              <li>09:30 🇦🇺 豪 貿易収支（10月）予想+15.11億豪ドル・前回+28.26億豪ドル（◎）</li>
              <li>10:45 🇨🇳 中 RatingDog PMI（11月）前回50.8（○）</li>
              <li>12:35 🇯🇵 日 10年利付国債入札（○）</li>
              <li>18:00 🇪🇺 欧 ラガルドECB総裁 発言（◎）</li>
              <li>22:30 🇺🇸 米 新規失業保険申請件数 予想19.2万件・前回18.9万件（AA）</li>
              <li>24:00 🇺🇸 米 ISM非製造業景況指数（11月）予想54.6・前回54.5（S）</li>
              <li>24:00 🇺🇸 米 製造業受注（10月）予想+0.4%・前回+1.8%（BB）</li>
              <li>24:00 🇺🇸 米 フアン・エヌビディアCEO 上院銀行委員会 公開公聴会</li>
              <li>夜 🇯🇵🇺🇸 片山財務相・ベッセント米財務長官 オンライン会談（時刻未定）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>ドル円：日米財務相の会談</strong>：片山財務相は昨日、「いざとなれば断固たる措置を取ることに変わりない」と述べた。日本の当局は介入の判断基準を水準ではなく変動の速さや無秩序な動きとしてきた。7月末は日米が協調して円を下支えしており、今夜の会談で円安への懸念を共有すれば、次の介入に米国の同意があるとみて円が買われる。具体的な言及がなければ、ドル円は161円台を試し直す。</li>
              <li><strong>米国：ISM非製造業と明日の雇用統計</strong>：FRB高官は12/9のFOMCを控えて発言を控える期間にある。12月の利上げはほぼ織り込まれ、焦点は来年1月以降の連続利上げに移っている。昨日のADPは予想を下回ったが、米10年債利回りは5.07%と5%台を保った。今夜のISM非製造業と明日の雇用統計が強ければ、追加利上げ観測が強まりドル買いが続く。弱ければ米金利の低下とともにドル円の上値が重くなる。</li>
              <li><strong>米国株：フアンCEOの公開公聴会</strong>：今夜24:00から上院銀行委員会で公開の証言がある。下院では、エヌビディア製のAI半導体が中国へ流れたことを本人が認めたとの議員発言が出ている。証言で対中規制の強化が示されればAI関連株が売られ、リスク回避の円買いが出る。株が持ちこたえれば円売りの流れは続く。</li>
              <li><strong>ユーロ：1.0835ドルの安値とラガルド総裁</strong>：昨日のユーロドルは1.0835ドルまで下げ、昨年4月以来の安値を更新した。ECBは12月と来年3月の2回の利上げが短期金利にほぼ織り込まれている。今日18:00のラガルド総裁が利上げに慎重な姿勢を続ければ、ユーロ売りが続く。</li>
              <li><strong>ポンド：1.30ドルの節目</strong>：ポンドドルは2025年4月以来の安値を更新したが、1.30ドル台は保った。ブリーデン英中銀副総裁が12月の利上げは確実ではないと述べたことも重しになった。オプション市場では、明日の雇用統計の日に期限を迎える取引の約6割がポンド下落への備えに向かっている。</li>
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
          <strong>米国債利回り</strong>：10年債5.07%（+0.006）、2年債4.86%（+0.013）、30年債5.42%（+0.002）。ADPの下振れで一時下げたが、株の底堅さと原油高で前日水準に戻った。<strong>ドル指数</strong>：ロンドンで104.779まで上げ、前日の高値を上回った。<strong>金</strong>：NY金先物は3,679.50ドル（+51.80）。ADPの下振れで買い戻された。<strong>原油</strong>：WTI先物は86.99ドル（+0.58）。イランがホルムズ海峡で船舶への攻撃を続け、一時88.09ドルまで上げた。<strong>株式</strong>：ダウ51,257.32ドル（+321.99）、S&amp;P500 7,401.26（-2.94）、ナスダック24,689.01（-111.04）。AI関連株の買い戻しが一服した。VIXは18.37（-0.89）。CME日経平均先物は61,155円（大証終値比+405円）。<br><br><strong>政策金利（据え置き）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、FRB・RBNZ・BOC 12/9、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 12/3 日米財務相会談・米新規失業保険申請件数・米ISM非製造業景況指数・フアンCEO上院公聴会（日本時間12/4 00:00）、12/4 米雇用統計・加雇用統計・米ミシガン大学消費者信頼感指数 速報値。ラトニック米商務長官は12/17にエヌビディアに関して上院の委員会で聴取を受ける予定。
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
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア78・適。ADX30.2、5日ADR 65.3pips（5年比110%）、4H方向は上昇。米金利が5%台を保ち、ドル買いの流れに沿う。日米財務相の会談の影響を受けにくく、円絡みより素直に動く。押し目を15分・30分足の陽線で拾う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア74・適。ADX23.3、5日ADR 126.7pips（5年比116%）、4H方向は下降。ユーロは対ドルで昨年4月以来の安値にある。09:30の豪貿易収支と18:00のラガルド総裁で両通貨に材料があり、戻りを売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア61・候補。ADX17.5、5日ADR 96.2pips（5年比108%）、4H方向は上昇。昨日は豪GDPの下振れで106.21円まで下げたが戻し、NYでは106.8円台へ上げた。会談で円買いが出れば下げも大きいため、損切りを浅く置く。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア59・候補。ADX29.0、5日ADR 54.2pips（5年比80%）、4H方向は下降。昨日は1.0835ドルまで下げ、安値を更新した。戻りは前日の終値近くの1.0858ドル前後までを売り場とみる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り。ADX26.5、5日ADR 59.9pips（5年比54%）、4H方向は上昇。方向は上だが、今夜の日米財務相会談で急落の幅が読めない。会談の内容が出るまでは新規の買いを控え、160.43円を割らない押し目だけを狙う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは2026/12/03 00:41 JST生成分（本日分）のスコアを使用した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-02 水）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は160.80円台で始まり、東京午後に160.43円まで下げたがすぐに戻した。ロンドンでは円売りが勢いづいて161円台に乗せ、161.48円まで上げた。NYでは米ADP雇用者数の下振れと日米財務相の会談の決定で伸び悩み、160円台後半で取引を終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：けん制発言と円買いの場面も、すぐに戻す（ドル円 安値160.43円）</div>
            片山財務相は朝、「いざとなれば断固たる措置を取ることに変わりない」と述べたが、ドル円の反応は小さかった。午後はドル全般が売られたうえ、政権に近い立場のエコノミストがデフレに戻る心配は小さいと述べたことで円買いが入り、ドル円は急に下げた。ただ安値を付けるとすぐに買い戻され、160.80円台に戻した。豪州の第3四半期GDPは予想を下回り、豪ドル円は106.21円まで売られたが、午後には戻した。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】ロンドン：161円を上抜けて円売りが加速（ドル円 高値161.48円）</div>
            ロンドンに入るとドル円はクロス円とともに上げ、161円を上抜けた。7月30日以来のドル高・円安の水準で、目立った調整なく上値を伸ばした。ドル指数は前日の高値を上回ったが、ADPを前に値幅は小さかった。ドル円1週間物の予想変動率は8%台へ上がり、円安方向への備えが増えた。ユーロ圏の失業率は予想より悪く、ユーロドルは前日の終値近くでもみ合った。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：ADPの下振れと日米財務相の会談決定で伸び悩み（ドル円 終値160円台後半）</div>
            22:15の米11月ADP雇用者数は予想を下回り、前回分も下方修正された。米10年債利回りが下がり、ドル円は161円台前半から160.80円台まで急落した。その後は161.2円台まで戻したが、日米の財務相が今日、円安について会談すると明らかになり、戻り売りに押された。米10年債利回りは株の底堅さと原油高で前日水準に戻り、ドル円の下げは小さかった。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】ユーロ・ポンド：ドル高で安値を更新（ユーロドル 安値1.0835ドル）</div>
            ドル高が続き、ユーロドルは1.0835ドルまで下げて昨年4月以来の安値を更新した。ECBは12月と来年3月に利上げするとの見方が短期金利にほぼ織り込まれ、上乗せの材料が乏しい。ポンドドルも1.30ドルを試し、2025年4月以来の安値を付けた。英国の景気は底堅いが、英中銀副総裁の12月利上げは確実ではないとの発言とドル高が重なった。ユーロ円とポンド円はドル円とともに上げたあと押し戻された。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック5】株・原油・金：ナスダック反落、原油は高止まり（WTI 86.99ドル）</div>
            米国株はダウが7日続伸した一方、ナスダックはAI関連株の買い戻しが一服して下げた。下院では、フアンCEOがエヌビディア製AI半導体の中国への流入を認めたとの議員発言が出ており、市場は今夜の上院での公開証言を待っている。原油はイランによるホルムズ海峡での船舶攻撃が続き、続伸した。金はADPの下振れで買い戻された。
          </div>
          <div class="handover">
            <strong>本日（12/3木）への引継ぎ：昨日はロンドンで161円台半ばまで上げ、NYで押し戻された一日だった。ドル円は160円台後半、ユーロドルは1.08台前半、ポンドドルは1.30ドル台前半で引けた。ドル円の上昇は米金利の高止まりによるドル買いで、161円台では日本の当局の動きが最大の下振れ要因になる。今日は夜の日米財務相会談、22:30の新規失業保険申請件数、24:00のISM非製造業とフアンCEOの公聴会が続く。会談で円安への懸念が示されれば円が買われ、ISMが強ければドル買いが戻る。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:00は12/4金00:00、24:30は12/4金00:30）。冬時間のため米東部時間+14時間で換算。00:30の項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標、「—」はイベント。</p>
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
