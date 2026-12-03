# -*- coding: utf-8 -*-
"""FX日報 2026-12-04（金）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-04'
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


HERO_SUB = ('12/3（木）のドル円は、日米財務相会談を前にロンドンで160.18円まで下げたが、会談の内容がこれまでどおりにとどまり、米ISM非製造業景況指数の上振れでドル買いが戻って160円台後半で終えた。'
            '本日は22:30の米雇用統計が焦点で、強い結果で161円台へ戻るか、介入への警戒で上値を抑えられるかを確かめる。')

CAL = [
    ('00:00', '🇺🇸 米', 'ISM非製造業景況指数（11月）（発表済み・結果55.8）', 'S', '54.6', '54.5'),
    ('00:00', '🇺🇸 米', '製造業受注（10月）前月比（発表済み・結果+1.0%）', 'BB', '+0.4%', '+1.8%'),
    ('00:30', '🇺🇸 米', 'EIA週間天然ガス貯蔵量（発表済み）（要確認）', 'B', '-220億立方フィート', '-240億立方フィート'),
    ('13:30', '🇮🇳 印', 'インド準備銀行 政策金利発表（要確認）', '低', '5.75%（要確認）', '5.50%（要確認）'),
    ('16:45', '🇫🇷 仏', '鉱工業生産（10月）前月比', '△', '+0.4%（要確認）', '-0.5%'),
    ('16:45', '🇫🇷 仏', '鉱工業生産（10月）前年比（要確認）', '△', '—', '-1.3%'),
    ('16:45', '🇫🇷 仏', '製造業生産指数（10月）前月比（要確認）', '△', '—', '+0.5%'),
    ('18:30', '🇬🇧 英', '建設業PMI（11月）', '○', '44.3（要確認）', '43.6'),
    ('19:00', '🇮🇹 伊', '小売売上高（10月）前月比（要確認）', '低', '+0.1%', '+0.1%'),
    ('19:00', '🇪🇺 欧', '小売売上高（10月）前月比', '×', '+0.3%', '-0.7%'),
    ('19:00', '🇪🇺 欧', '小売売上高（10月）前年比', '×', '+0.3%（要確認）', '+0.4%'),
    ('22:30', '🇨🇦 加', '新規雇用者数（11月）', '◎', '+1.80万人（要確認）', '-0.47万人'),
    ('22:30', '🇨🇦 加', '失業率（11月）', '◎', '6.7%', '6.7%'),
    ('22:30', '🇺🇸 米', '非農業部門雇用者数（11月）', 'SS', '+9.0万人', '+16.5万人'),
    ('22:30', '🇺🇸 米', '失業率（11月）', 'SS', '4.1%', '4.1%'),
    ('22:30', '🇺🇸 米', '平均時給（11月）前月比', 'SS', '+0.3%', '+0.4%'),
    ('22:30', '🇺🇸 米', '平均時給（11月）前年比', 'SS', '+3.0%', '+3.1%'),
    ('22:30', '🇺🇸 米', '製造業雇用者数（11月）（要確認）', 'SS', '+1.5万人', '+1.9万人'),
    ('23:30', '🇩🇪 独', 'ナーゲル独連銀総裁 発言', '△', '要人発言', '—'),
    ('24:00', '🇨🇦 加', 'Ivey購買部協会指数（11月）', '○', '57.5（要確認）', '58.3'),
    ('24:00', '🇺🇸 米', 'ミシガン大学消費者信頼感指数（12月・速報値）', 'AA', '53.1（要確認）', '51.5'),
    ('24:00', '🇺🇸 米', 'ミシガン大学 1年先期待インフレ率（12月・速報値）（要確認）', '—', '—', '4.3%'),
    ('27:00', '🇧🇷 伯', '貿易収支（11月）（要確認）', '低', '—', '+93.18億ドル'),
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
        <h3>日米財務相会談は新しい手を示さず、ドル円は160円台後半へ戻した。今日は22:30の米雇用統計で、161円台へ戻るか、160.18円を割るかを確かめる</h3>
        <p>昨日のドル円は、会談を前に円の買い戻しが進み、ロンドンで160.18円まで下げた。会談では円安への警戒を日米で共有したものの、協調介入には触れず、ISM非製造業の上振れも加わってドル買いが戻った。今日の雇用統計は金利の経路でドル円に効く。雇用者数が予想の+9.0万人を大きく上回れば、来週のFOMCに続き1月も利上げとの見方が強まり、米金利とともにドル円は161円台へ戻る。予想を下回れば、米金利が下がって160.18円の安値を試す。上値では介入への警戒が残るため、161円台の高値は追わず、発表後の押し目を待つ。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>USD/JPY 🇺🇸🇯🇵</h3>
        <p>4時間足デイトレ適性は5位（12/4 05:14時点、スコア43・見送り、ADX28.2、方向は上昇）。5日ADRは62.0pipsで5年平均の55%と値幅は小さいが、方向は上向きが続く。昨日は東京で161.05円まで上げ、ロンドンで160.18円まで下げてからNYで160円台後半へ戻した。今日は雇用統計の後、160.18円を割らずに15分・30分足で押し目を作れば陽線で買い、161.05円、その上の161.48円（12/2の高値）が上値の目安。結果が弱く160.18円を割れば、160.00円まで下げが広がる。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--red)">HIGH</h3>
        <p>22:30に米雇用統計と加雇用統計が重なる。ドル円は161円近くにあり、日米の財務相が円安への警戒を確かめ合った直後で、急な値動きには当局の動きが重なりやすい。ドル円1週間物の予想変動率は昨日の東京で10%まで上がった。ビットコインは昨日、暗号技術の安全性への懸念で一時14%近く下げ、リスク回避の円買いを誘った。ドル指数は105台に乗せ、年初来高値を更新している。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>6件</h3>
        <p>英 建設業PMI(18:30)、加 雇用統計(22:30)、米 雇用統計(22:30)、独 ナーゲル独連銀総裁(23:30)、加 Ivey購買部協会指数(24:00)、米 ミシガン大学消費者信頼感指数 速報値(24:00)。ほかにインド準備銀行の政策金利発表(13:30)。</p>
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
              <li>13:30 🇮🇳 印 インド準備銀行 政策金利発表（要確認）</li>
              <li>18:30 🇬🇧 英 建設業PMI（11月）前回43.6（○）</li>
              <li>19:00 🇪🇺 欧 小売売上高（10月）前月比 予想+0.3%・前回-0.7%（×）</li>
              <li>22:30 🇨🇦 加 雇用統計（11月）失業率 予想6.7%・前回6.7%（◎）</li>
              <li>22:30 🇺🇸 米 雇用統計（11月）非農業部門雇用者数 予想+9.0万人・前回+16.5万人、失業率 予想4.1%、平均時給 前月比 予想+0.3%（SS）</li>
              <li>23:30 🇩🇪 独 ナーゲル独連銀総裁 発言（△）</li>
              <li>24:00 🇨🇦 加 Ivey購買部協会指数（11月）前回58.3（○）</li>
              <li>24:00 🇺🇸 米 ミシガン大学消費者信頼感指数（12月・速報値）前回51.5（AA）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>米国：雇用統計とFOMC</strong>：昨日の新規失業保険申請件数は18.1万件と予想を下回り、ISM非製造業は55.8と9カ月ぶりの高さになった。来週12/9のFOMCでの利上げは確実視され、焦点は1月以降も続くかに移っている。米大手銀の一つは、12月に加えて1月の利上げも予想に入れた。トランプ大統領は、ウォーシュFRB議長から雇用者数の大きな増加が見込まれると伝えられたと明かしている。雇用者数が予想を大きく上回れば、米10年債利回りは5.09%の昨日の高値を超え、ドル買いが進む。</li>
              <li><strong>ドル円：日米財務相会談のあと</strong>：片山財務相は会談後、為替の動きに高い警戒感をもって日米で連携し、ファンダメンタルズから外れた動きには断固たる措置を取ると述べた。これまでと同じ言い回しで、協調介入には触れなかったため、ドル円は買い戻された。日本の当局は水準より動きの速さを重く見ており、雇用統計の後に161円台へ一気に上げる場合は、介入への警戒で上値が重くなる。</li>
              <li><strong>ユーロ：1.08ドルの節目</strong>：ユーロドルは昨日1.0806ドルまで下げ、2025年4月以来の安値を更新した。11月のユーロ圏消費者物価は前年比3.7%と10月の4.0%から伸びが鈍り、ECBが急いで利上げを重ねるとの見方は後退した。1.08ドルを割り込めば、ユーロ売りが一段と進む。</li>
              <li><strong>ポンド：1.30ドル割れ</strong>：ポンドドルは昨日1.30ドルを割り込み、1.2953ドルまで下げた。英中銀の委員から逆向きの発言が続き、12/17の利上げが確実かどうか疑問が出ている。短期金融市場では12月の利上げを83%の確率で織り込んでいる。今日18:30の建設業PMIが弱ければ、ポンド売りが続く。</li>
              <li><strong>カナダ：雇用統計の同時発表</strong>：22:30には米国と同時にカナダの雇用統計が出る。前回の新規雇用者数は減少で、今回は増加への戻りが予想されている（予想値は要確認）。米国の結果が強く、カナダが弱ければ、ドルカナダは上へ振れやすい。</li>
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
          <strong>米国債利回り</strong>：10年債は5.076%で前日と同じ水準。ロンドンではリスク回避で下げたが、ISMの上振れで一時5.09%台まで上げた。2年債は4.86%前後。<strong>ドル指数</strong>：一時105.10まで上げ、年初来高値を更新した。2025年3月以来の高さ。<strong>金</strong>：NY金先物は3,700ドル台後半へ大きく上げた。ビットコインの急落でリスク回避の買いが入った。<strong>原油</strong>：WTI先物は84ドル台へ2ドル超下げた。ペルシャ湾岸諸国の石油輸出が戦争前の約85%まで戻ったと伝わり、利益確定の売りが出た。ホルムズ海峡周辺での船舶攻撃は続いている。<strong>株式</strong>：ダウ51,156.87ドル（-100.45）、S&amp;P500 7,405.98（+4.72）、ナスダック24,773.02（+84.01）。半導体株が買われた。フアンCEOの上院公聴会に株は落ち着いた反応だった。VIXは一時21.87まで上げ、18.46で終えた。日経平均は6日続伸し、AI関連株が買われた。<br><br><strong>政策金利（据え置き）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、FRB・RBNZ・BOC 12/9、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週・来週の焦点：</strong> 12/4 米雇用統計・加雇用統計・米ミシガン大学消費者信頼感指数 速報値。来週は12/8 RBA、12/9 FOMC・RBNZ・BOC、12/10 SNBと中銀の決定が続く。FRB高官はFOMCを控えて発言を控える期間にある。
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
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア75・適。ADX31.4、5日ADR 61.5pips（5年比104%）、4H方向は上昇。昨日のNYでは0.8476フランから0.8526フランまで上げた。米国の利上げ観測によるドル買いに素直に沿い、円絡みと違って介入の心配がない。雇用統計の後の押し目を15分・30分足の陽線で拾う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア64・候補。ADX34.3、5日ADR 52.5pips（5年比77%）、4H方向は下降。昨日は1.0806ドルまで下げて安値を更新した。ユーロ圏の物価の鈍化で追加利上げの見方が後退し、売りの流れがはっきりしている。戻りを売り、1.08ドル割れを狙う。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア60・候補。ADX23.1、5日ADR 103.2pips（5年比95%）、4H方向は下降。昨日の豪貿易収支は予想を上回り、中国のサービス業PMIも予想を上回った。ユーロの弱さと合わせて戻りを売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア43・見送り。ADX28.2、5日ADR 62.0pips（5年比55%）、4H方向は上昇。方向は上だが、雇用統計と介入への警戒が重なり、値幅が読みにくい。発表直後の売買は避け、160.18円を割らない押し目だけを狙う。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り。ADX25.9、5日ADR 51.6pips（5年比60%）、4H方向は下降。1.30ドルを割り込み、英中銀の12月利上げに疑問が出ている。1.30ドルへの戻りを売り場とみる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは2026/12/04 05:14 JST生成分（本日分）のスコアを使用した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-03 木）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は160.80円台で始まり、東京では官房長官の発言で円が買われる一方、米金利の上昇でドルも買われ、160円台後半でもみ合った。ロンドンでは日米財務相会談を前にした円の買い戻しにビットコインの急落が重なり、160.18円まで下げた。NYでは会談がこれまでどおりの内容で終わり、ISM非製造業の上振れでドル買いが戻って、160円台後半で取引を終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：官房長官の発言で円買いも、ドル高と打ち消し合う（ドル円 高値161.05円）</div>
            木原官房長官が午前、為替について米財務省と緊密に連携して適切に対応すると述べ、介入への警戒から円が買われた。ただ米10年債利回りが時間外で5.08%台へ上げ、ドル指数も105台に乗せたため、ドル高と円高が打ち消し合ってドル円は動けなかった。夕方にかけては円売りが出て、161円台を一時回復した。ドル円1週間物の予想変動率は10%まで上がり、週末に向けた介入への備えが増えた。クロス円は軒並み下げ、ポンドは対ドルで1.30ドルを割り込んだ。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】ロンドン：会談前の円買い戻しとビットコイン急落（ドル円 安値160.18円）</div>
            7月30日の大規模な介入の記憶が残るなか、会談を前に円売りの持ち高を減らす動きが出た。そこへ、AIや量子コンピューターの発展で暗号技術が破られるとの懸念からビットコインが急落し、米国株先物の下落、米金利の低下、原油安、金高と典型的なリスク回避の動きになった。ドル円は160.18円まで下げ、ドル指数も年初来高値を付けたあと上げ幅をほぼ消した。独仏のサービス業PMIは速報値から上方修正され、ユーロはわずかに買い戻された。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：会談はこれまでどおりの内容、ISMの上振れでドル買いが戻る（ドル円 160円台後半）</div>
            新規失業保険申請件数は予想を下回った。23時ごろから25分間開かれた日米財務相会談のあと、片山財務相は日米で高い警戒感をもって連携し、行き過ぎた動きには断固たる措置を取ると述べたが、協調介入には触れなかった。新しい内容がなかったことでドル円は買い戻された。続くISM非製造業景況指数は予想を上回って9カ月ぶりの高さとなり、新規受注も2021年12月以来の高さになった。米10年債利回りが一時5.09%台へ上げ、ドル円は160円台後半へ戻した。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】ユーロ・ポンド：ドル指数105台で安値を更新（ユーロドル 安値1.0806ドル）</div>
            ドル指数が105台に乗せるドル高のなかで、ユーロドルは2025年4月以来の安値を更新した。11月のユーロ圏の物価の伸びが鈍り、ECBの急ピッチな利上げの見方が後退したことが重しになっている。ポンドドルも1.30ドルを割り込み、1.2953ドルまで下げた。英中銀の委員の発言が割れ、12月の利上げが確実かどうか疑問が出ていることも、ポンドの戻りを抑えた。
          </div>
          <div class="handover">
            <strong>本日（12/4金）への引継ぎ：昨日は会談を前に下げ、会談を通過して戻した一日だった。ドル円は160円台後半、ユーロドルは1.08台前半、ポンドドルは1.29ドル台後半で引けた。日米の当局は新しい手を示さず、ドル円を動かす主役は米金利に戻った。今日は22:30の米雇用統計が最大の材料で、雇用者数が強ければ1月の利上げ観測とともにドル買いが進み、弱ければ米金利の低下でドル円は160.18円を試す。161円台では介入への警戒が上値を抑える。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:00は12/5土00:00、27:00は12/5土03:00）。冬時間のため米東部時間+14時間で換算。00:00〜00:30の項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標、「—」はイベント。</p>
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
