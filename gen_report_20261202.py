# -*- coding: utf-8 -*-
"""FX日報 2026-12-02（水）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-02'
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

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）


HERO_SUB = ('12/1（火）のドル円は、米求人件数とISM製造業景況指数の上振れで米10年債利回りが5%を超え、160円の節目を上抜けて160.90円まで上げた。'
            '本日は22:15の米ADP雇用者数が焦点で、7月末に日米が円買いに動いた水準の160円台で介入への警戒とドル買いのどちらが勝つかを確かめる。')

CAL = [
    ('06:30', '🇺🇸 米', 'API週間石油在庫統計（発表済み・要確認）', '低', '—', '—'),
    ('06:45', '🇳🇿 NZ', '住宅建設許可件数（10月）前月比（発表済み）', '△', '—', '-7.9%'),
    ('06:45', '🇳🇿 NZ', '第3四半期 貿易物価指数 前期比（発表済み・要確認）', '低', '+3.1%', '-9.0%'),
    ('08:50', '🇯🇵 日', 'マネタリーベース（11月）前年比', '低', '-11.2%（要確認）', '-13.6%'),
    ('09:30', '🇦🇺 豪', '第3四半期GDP 前期比', '◎', '+0.5%', '+0.4%'),
    ('09:30', '🇦🇺 豪', '第3四半期GDP 前年比', '◎', '+2.1%', '+2.1%'),
    ('14:00', '🇯🇵 日', '消費者態度指数（11月）', '低', '34.6（要確認）', '35.0'),
    ('16:30', '🇨🇭 ス', '消費者物価指数（11月）前月比', '△', '-0.2%', '+0.2%'),
    ('16:30', '🇨🇭 ス', '消費者物価指数（11月）前年比（要確認）', '△', '+1.4%', '+1.5%'),
    ('16:45', '🇫🇷 仏', '財政収支（10月）', '×', '—', '-1592億ユーロ'),
    ('17:00', '🇪🇸 西', '失業者数変化（11月）（要確認）', '低', '+1.42万人', '+4.31万人'),
    ('17:00', '🇧🇷 ブラジル', 'FIPE消費者物価指数（11月）（要確認）', '低', '—', '+0.44%'),
    ('17:40', '🇪🇺 欧', 'ラガルドECB総裁 発言（基調講演）', '◎', '要人発言', '—'),
    ('18:00', '🇮🇹 伊', '失業率（10月）（要確認）', '低', '6.3%', '6.3%'),
    ('19:00', '🇪🇺 欧', '失業率（10月）', '×', '6.5%', '6.5%'),
    ('19:05', '🇬🇧 英', 'マンMPC委員 発言', '△', '要人発言', '—'),
    ('21:00', '🇺🇸 米', 'MBA住宅ローン申請指数（前週比）（要確認）', 'C', '—', '+6.1%'),
    ('21:00', '🇧🇷 ブラジル', 'GDP（7-9月）前年比（要確認）', '低', '+1.2%', '+2.0%'),
    ('22:15', '🇺🇸 米', 'ADP雇用統計（11月）', 'AA', '+8.0万人', '+8.6万人'),
    ('24:30', '🇺🇸 米', 'EIA週間原油在庫', 'BB', '+100万バレル（要確認）', '+110.9万バレル'),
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
        <h3>強い米指標で米10年債利回りが5%を超え、ドル円は160円を上抜けて160.90円。今日は22:15の米ADP雇用者数でドル買いが続くかと、160円台での介入への警戒を確かめる</h3>
        <p>昨日の米国は、求人件数が773.9万件と予想を大きく上回り、ISM製造業景況指数も55.4と予想を上回った。米国の追加利上げ観測が強まり、米10年債利回りは5.05%へ上がった。ドル円が上がった理由は円売りよりもドル買いで、ユーロドルも昨年4月以来の安値へ下げた。今日の焦点は2つの経路でドル円に効く。1つは22:15のADP雇用者数で、予想+8.0万人を上回れば金曜の雇用統計への期待と米金利の上昇を通じてドル買いが続く。もう1つは日本の当局で、160円台は7月末に日米が円買いに動いた水準のため、けん制発言が出れば円が一気に買い戻される。ドル円は上方向でも、160円台での買いは15分・30分足で押しを待ち、急落に備えて損切りを浅く置く。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>USD/JPY 🇺🇸🇯🇵</h3>
        <p>4時間足デイトレ適性は11位（12/1 18:01時点、スコア23・見送り、ADX9.8、方向は上昇）。この数値は160円を上抜ける前のもので、昨夜の上昇は反映していない。昨日は159.51円から160.90円まで上げ、7月31日の高値160.88円をわずかに上回った。押し上げたのは米指標の上振れと米10年債利回りの5%超え。オプション市場では1カ月物の変動率が上がり、急な値動きへの備えが増えている。今日は160.00円を割らずに押し目を作れば15分・30分足の陽線で買い、目先は161円が上値の目安。当局のけん制発言で160.00円を割れば、昨日の東京の高値159.91円から159.51円の安値まで下げ幅が広がる。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--red)">HIGH</h3>
        <p>ドル円は7月末の協調介入以来の水準にあり、当局の発言や介入で数円単位の急落が起きる。オプション市場では円の上昇に備える買いも続く。米国株はダウ+0.40%、ナスダック+1.24%、半導体株指数+4.62%と上げ、リスク選好は続いている。フアン・エヌビディアCEOは下院の非公開聴取で対中輸出規制の順守を説明したが、国務長官は半導体の中国への迂回輸出を調べるべきだとした。ホルムズ海峡での船舶攻撃が続き、原油は86ドル台へ急伸した。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>5件</h3>
        <p>豪 第3四半期GDP(09:30)、ス CPI(16:30)、欧 ラガルドECB総裁(17:40)、米 ADP雇用統計(22:15)、米 週間原油在庫(24:30)</p>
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
            <div class="block-title">📌 必見経済指標（時刻順）</div>
            <ul class="points-list">
              <li>09:30 🇦🇺 豪 第3四半期GDP 前期比 予想+0.5%・前回+0.4%／前年比 予想+2.1%・前回+2.1%（◎）</li>
              <li>16:30 🇨🇭 ス 消費者物価指数（11月）前月比 予想-0.2%・前回+0.2%（△）</li>
              <li>17:40 🇪🇺 欧 ラガルドECB総裁 発言（◎）</li>
              <li>22:15 🇺🇸 米 ADP雇用統計（11月）予想+8.0万人・前回+8.6万人（AA）</li>
              <li>24:30 🇺🇸 米 EIA週間原油在庫 前回+110.9万バレル（BB）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>ドル円：160.00円と160.90円</strong>：昨日の高値160.90円は7月31日の高値160.88円をわずかに上回り、日米が協調して円を下支えした7月末以来の水準。160円台前半の売り注文を吸収して上げた。日本の当局は介入の判断基準を水準ではなく変動の速さや無秩序な動きとしてきたが、160円を超えたことで、けん制発言への警戒は強まる。15分・30分足で160.00円の上で押し目を作れば161.00円、160.00円を割れば159.91円、その下は159.51円を想定する。</li>
              <li><strong>米国：ADPと金曜の雇用統計</strong>：FRB高官は12/9のFOMCを控え発言を控える期間にある。市場は12月の利上げをほぼ織り込み、関心は来年1〜3月に0.25%か0.50%の追加利上げかに移っている。今日のADP、12/3の新規失業保険申請件数とISM非製造業景況指数、12/4の雇用統計が強ければ、追加利上げ観測が強まりドル買いが続く。</li>
              <li><strong>日銀：12月利上げの報道</strong>：昨日のロンドン時間に、日銀が12月利上げの公算が大きいとの関係者発言が報じられ、ドル円は159.80円から159.60円台へ下げたが、20銭ほどの動きで戻した。12月の利上げは織り込みが進んでおり、円買いを続けるには来年以降の利上げの道筋が要る。次回会合は12/18。</li>
              <li><strong>ユーロ：1.0852ドルの安値とラガルド総裁</strong>：昨日のユーロ圏11月CPIは前年比+3.7%、コアは+2.4%といずれも予想を下回った。ECBの12月利上げはほぼ確実視されたままだが、来年の追加利上げの見方は後退し、ユーロ売りが続いた。今日17:40のラガルド総裁が来年の利上げに慎重な姿勢を示せば、ユーロドルは1.0852ドルを割って下げを広げる。</li>
              <li><strong>豪ドル：09:30のGDP</strong>：ブロックRBA総裁は昨日、景気減速と労働市場の軟化を認めつつ、高インフレへの警戒を続けると述べ、豪ドルは売られなかった。豪ドル円は106.46円まで上げた。GDPが予想+0.5%を上回れば12/8のRBA会合に向けて豪ドル買い、下回れば利下げの見方が強まり豪ドル売り。</li>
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
          <strong>米国債利回り</strong>：10年債5.05%（+0.10）、2年債4.83%（+0.08）、30年債5.41%（+0.08）。強い米指標と追加利上げ観測で10年債が5%を超えた。日米金利差は2.38%（+0.08）に広がった。<strong>ドル指数</strong>：104.69（+0.30）。<strong>金</strong>：NY金先物は3,633.70ドル（-32.10）。米金利の上昇とドル高で売られた。<strong>原油</strong>：WTI先物は86.18ドル（+3.78）。原油輸出の回復で供給過剰の見方がある一方、ホルムズ海峡で船舶への攻撃が続き、供給不安が上回った。<strong>株式</strong>：ダウ51,024.85ドル（+201.12）、ナスダック24,783.44（+304.23）、半導体株指数+4.62%（いずれもNY午後2時台）。AI関連株の買い戻しが続いた。日経平均先物の夜間取引は61,230円（日中比+860円）。<br><br><strong>政策金利（据え置き）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、FRB・RBNZ・BOC 12/9、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 12/2 豪GDP・米ADP、12/3 米新規失業保険申請件数・米ISM非製造業景況指数・フアンCEO上院銀行委員会の公開公聴会（日本時間12/4 00:00）、12/4 米雇用統計・加雇用統計・米ミシガン大学消費者信頼感指数 速報値。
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
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア69・適。ADX25.5、5日ADR 62.3pips（5年比105%）、4H方向は上昇。米金利の上昇でドルが買われる流れに沿う。今日は16:30のスイスCPIが前月比-0.2%と予想どおりマイナスなら、SNBの緩和継続の見方でフラン売りが加わる。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア68・適。ADX23.2、5日ADR 128.3pips（5年比117%）、4H方向はレンジ。09:30の豪GDPと17:40のラガルド総裁で両方の通貨に材料がある。ユーロはインフレ鈍化で売られ、豪ドルは底堅く、下方向に傾きやすい。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア56・候補。ADX25.1、5日ADR 56.0pips（5年比82%）、4H方向は下降。昨日は1.0926ドルから1.0852ドルまで下げ、昨年4月以来の安値を更新した。戻りは1.0900ドル手前までを売り場とみる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア53・候補。ADX19.0、5日ADR 91.7pips（5年比103%）、4H方向はレンジ。株高とドル円の上昇で106.46円まで上げた。今日は09:30の豪GDPで方向が出る。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り。ADX18.8、5日ADR 54.1pips（5年比92%）、4H方向はレンジ。昨日は0.6658ドルまで上げたが、夜は米指標でドルが買われた。GDPの結果を見てから入る。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/12/01 18:01 JST生成分のスコアを使用した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。USD/JPYは12/1時点11位（スコア23・見送り、ADX9.8、方向は上昇）で、昨夜の160円突破は反映していない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-01 火）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は159.5円台で始まり、東京は株高と米金利の上昇で159.91円まで上げた。ロンドンは日銀の利上げ報道と月替わりのドル売りで一服したが、NYで米求人件数とISM製造業景況指数が予想を上回るとドル買いが強まり、160円を上抜けて160.90円まで上げ、160.8円台で取引を終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：株高と米金利の上昇で円売り（ドル円 高値159.91円）</div>
            ドル円は朝の159.51円を安値に、午前は159.60円前後で動きが細った。午後は日経平均の上昇でリスクを取る円売りが出て、米10年債利回りの上昇もドルを支え、159.91円まで上げた。ユーロドルは前日に昨年4月以来の安値を付けた反動で1.0897ドルまで戻したが、午後は上値が重かった。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】欧州：日銀の利上げ報道とドル売りの一服、ユーロ圏CPIは下振れ（ユーロドル 高値1.0926ドル）</div>
            ロンドン早朝に159.98円まで上げたあと、日銀が12月利上げの公算が大きいとの関係者発言が報じられ、ドル円は159.60円台へ下げた。ただ20銭ほどの動きで、159.70〜80円で持ち合った。11月の大幅なドル高の調整と月替わりでドルが売られ、ユーロドルは1.0926ドル、ポンドドルは1.3092ドルまで上げた。19:00のユーロ圏11月CPIは前年比+3.7%（予想+3.8%）、コアは+2.4%（予想+2.6%）と下振れたが、ドイツやフランスの鈍化で織り込まれており、ユーロは売られなかった。ブロックRBA総裁は景気の減速を認めつつ高インフレへの警戒を続け、豪ドル円は106.36円まで上げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：米求人件数とISMの上振れで160円突破（ドル円 高値160.90円）</div>
            00:00の米10月求人件数は773.9万件と予想743.2万件を大きく上回り、11月ISM製造業景況指数も55.4と予想55.0を上回った。雇用指数は54.2、新規受注指数は56.9へ上がった。10月建設支出も前月比+1.7%と予想を上回った。原油高と労働需要の強さで米国の追加利上げ観測が強まり、AI関連株の上昇で安全資産の米国債も売られ、10年債利回りは5.05%まで上がった。ドル円は160円台前半の売り注文をこなして7月末以来の160.90円まで上げた。一方、製造業PMI確報値は53.8と速報の54.5から下がった。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】ユーロ・ポンド：ドル高で安値を更新（ユーロドル 安値1.0852ドル）</div>
            NY時間のドル買いで、ユーロドルは1.0910ドルから1.0852ドルまで下げ、昨年4月以来の安値を更新した。ユーロ圏のコアとサービス価格の伸びが鈍ったことで、ECBが来年さらに利上げする必要は薄れたとの見方が広がった。ポンドドルもユーロにつられて1.30ドル割れに迫り、1.3016ドルまで下げた。英国は利上げ局面にあるが、ユーロとの連れ安が上回った。ユーロ円はドル円の上昇に支えられ、174.74円まで上げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック5】原油・株・半導体：ホルムズ海峡の緊張で原油急伸（WTI 86.18ドル）</div>
            ホルムズ海峡で船舶への攻撃が続き、供給不安から原油は3.78ドル高の86.18ドルまで上げた。原油高は米国のインフレ懸念を強め、追加利上げ観測とドル買いを後押しした。米国株はAI関連の買い戻しで上げ、半導体株指数は4.62%高。フアン・エヌビディアCEOは下院の非公開聴取で、適用される輸出管理の法律を順守してきたと説明した。国務長官はエヌビディア製の先端半導体が規制を回避して中国に渡った疑いを調べるべきだと述べた。
          </div>
          <div class="handover">
            <strong>本日（12/2水）への引継ぎ：昨日は朝から上げ、ロンドンで一服し、NYの米指標で160円を突き抜けた一日だった。ドル円は160.8円台、ユーロドルは1.086ドル台、ユーロ円は174円台後半で引けた。ドル円の上昇は米金利の上昇によるドル買いで、160円台では日本の当局の発言が最大の下振れ要因になる。今日は09:30の豪GDP、17:40のラガルド総裁、22:15の米ADP雇用者数が続く。ADPが強ければドル買いが続き、当局のけん制が出れば円が急伸する。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:30は12/3木00:30）。冬時間のため米東部時間+14時間で換算。06:45までの項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
