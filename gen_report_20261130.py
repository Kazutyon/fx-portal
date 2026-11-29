# -*- coding: utf-8 -*-
"""FX日報 2026-11-30（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-11-30'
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

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）

HERO_SUB = ('先週末11/27（金）のドル円は、株高と米長期金利の上昇で159.14円から159.60円まで上げ、159.56円で週を終えた。'
            '本日は10:05からの植田日銀総裁の講演と記者会見が12月利上げの手がかりで、11月最後の営業日の月末の売買も重なる。')

CAL = [
    ('08:50', '🇯🇵 日', '鉱工業生産 速報値（10月）前月比', '×', '+2.1%（+2.0%の見方あり・要確認）', '+2.0%（要確認）'),
    ('08:50', '🇯🇵 日', '鉱工業生産 速報値（10月）前年比', '×', '+2.7%', '+1.7%'),
    ('08:50', '🇯🇵 日', '小売業販売額（10月）前年比', '×', '+2.7%', '+2.3%'),
    ('08:50', '🇯🇵 日', '百貨店・スーパー販売額（10月）前年比', '×', '—', '+1.7%'),
    ('09:00', '🇳🇿 NZ', 'ANZ企業信頼感（11月）', '○', '—', '52.5'),
    ('09:00', '🇦🇺 豪', 'MIインフレゲージ（11月）前月比（要確認）', '低', '—', '+0.5%'),
    ('09:30', '🇦🇺 豪', '民間部門信用（10月）前月比', '△', '+0.5%', '+0.6%'),
    ('09:30', '🇦🇺 豪', '家計支出（10月）前月比', '低', '+0.3%（要確認）', '+0.6%（要確認）'),
    ('09:30', '🇦🇺 豪', '第3四半期企業営業利益 前期比（要確認）', '低', '+1.4%', '+1.8%'),
    ('10:05', '🇯🇵 日', '植田日銀総裁 あいさつ（名古屋での金融経済懇談会）', '◎', '要人発言', '—'),
    ('10:30', '🇨🇳 中', '製造業PMI（11月）', '○', '49.4', '49.3'),
    ('10:30', '🇨🇳 中', '非製造業PMI（11月）', '○', '49.6', '49.7'),
    ('14:00', '🇯🇵 日', '新設住宅着工戸数（10月）前年比', '×', '-6.7%（-6.8%の見方あり・要確認）', '-2.7%'),
    ('14:00', '🇯🇵 日', '建設工事受注（10月）前年比（要確認）', '×', '—', '-11.1%'),
    ('未定', '🇯🇵 日', '植田日銀総裁 記者会見（午後）', '◎', '要人発言', '—'),
    ('16:00', '🇩🇪 独', '小売売上高（10月）前月比', '△', '+1.3%（+1.5%の見方あり・要確認）', '-2.0%'),
    ('16:00', '🇩🇪 独', '輸入物価指数（10月）前月比', '×', '+1.4%（+1.3%の見方あり・要確認）', '+2.1%'),
    ('16:30', '🇦🇹 オーストリア', 'コッハー・オーストリア中銀総裁 講演（要確認）', '低', '要人発言', '—'),
    ('17:00', '🇨🇭 ス', 'KOF景気先行指数（11月）', '△', '108.0（107.9の見方あり）', '107.6'),
    ('17:00', '🇨🇭 ス', '第3四半期GDP 前期比', '×', '+0.2%', '+1.9%'),
    ('18:30', '🇬🇧 英', '住宅ローン承認件数（10月）', '△', '5.30万件', '5.34万件'),
    ('18:30', '🇬🇧 英', '消費者信用残高（10月）', '×', '20億ポンド', '19億ポンド'),
    ('18:30', '🇬🇧 英', '住宅証券融資高（10月）（要確認）', '×', '35億ポンド', '39億ポンド'),
    ('18:30', '🇬🇧 英', 'マネーサプライM4（10月）前月比', '×', '+0.2%（要確認）', '+0.1%'),
    ('19:00', '🇮🇹 伊', '消費者物価指数 速報値（11月）前月比（要確認）', '低', '-0.2%', '+0.9%'),
    ('19:00', '🇯🇵 日', '外国為替平衡操作の実施状況（10/29〜11/26）', '低', '—', '—'),
    ('21:20', '🇭🇷 クロアチア', 'ジグマン・クロアチア中銀総裁 講演', '低', '要人発言', '—'),
    ('22:00', '🇩🇪 独', '消費者物価指数 速報値（11月）前月比', '○', '-0.3%', '-0.2%'),
    ('22:00', '🇩🇪 独', '消費者物価指数 速報値（11月）前年比', '○', '+2.7%（+2.8%の見方あり・要確認）', '+2.8%'),
    ('22:30', '🇨🇦 加', 'GDP（9月）前月比', '○', '-0.1%', '±0.0%'),
    ('22:30', '🇨🇦 加', '第3四半期GDP 前期比年率', '○', '+1.5%', '+3.3%（要確認）'),
    ('23:30', '🇪🇺 欧', 'ラガルドECB総裁 講演', '◎', '要人発言', '—'),
    ('23:45', '🇺🇸 米', 'シカゴ購買部協会景気指数（11月）', 'BB', '55.0（54.2の見方あり・要確認）', '55.3'),
    ('24:30', '🇺🇸 米', 'ダラス連銀製造業活動指数（11月）', 'C', '+10.5（+10.2の見方あり）', '+13.4'),
    ('25:30', '🇪🇺 欧', 'ラガルドECB総裁 欧州議会経済通貨委員会（ECON）公聴会', '◎', '要人発言', '—'),
]
cal_rows = '\n'.join(
    f'            <tr><td>{t}</td><td>{c}</td><td>{n}</td><td>{r}</td><td>{fc}</td><td>{pv}</td></tr>'
    for t, c, n, r, fc, pv in CAL)

# 中銀ファンダメンタルズ
FUND = [
    ('FRB', '🇺🇸 USD', '3.75–4.00%', 'var(--red)', 'タカ派（12月利上げはほぼ織り込み済み）',
     '誘導目標レンジは3.75〜4.00%、次回FOMCは12/9。12月の利上げはほぼ織り込まれ、27日には1月会合での連続利上げの織り込みも50%割れから65%前後へ上がった。28日から12/10まではFRB高官が発言を控える期間で、12/4の11月雇用統計（非農業部門雇用者数 予想+9万人、失業率 予想4.1%）とISM景況指数が12月判断の最後の材料。'),
    ('日銀', '🇯🇵 JPY', '1.25%', 'var(--blue)', 'タカ派（12月利上げの地ならしが焦点）',
     '無担保コール翌日物の誘導目標は1.25%、次回会合は12/18。26日に田村審議委員が中立金利（2%前後）へ早めに近づける必要を述べた。27日の11月東京都区部CPIは総合が前年比+2.8%と予想+3.1%を下回り、生鮮食品を除くコアは+2.9%で予想どおり。本日10:05の植田総裁の講演と午後の記者会見で12月利上げに踏み込めば円買い、慎重なら円売り。'),
    ('ECB', '🇪🇺 EUR', '2.50%', 'var(--red)', 'タカ派寄り（ただし仏・西のインフレ鈍化で利上げ観測が後退）',
     '預金ファシリティ金利は2.50%（主要リファイナンス金利2.65%）、次回理事会は12/17。10月会合の議事要旨は利上げ寄りだったが、27日のフランスCPI（前年比+2.9%、予想+3.4%）とスペインCPI（同+4.1%、予想+4.7%）が大きく下振れ、追加利上げの根拠は弱まった。S&Pは同日、フランスの格付け見通しを「安定的」から「ネガティブ」へ引き下げた。12/1のユーロ圏CPIと本日のラガルド総裁の講演が次の材料。'),
    ('BOE', '🇬🇧 GBP', '4.00%', 'var(--red)', 'タカ派（12月追加利上げを織り込み）',
     '11/5の会合で4.00%へ利上げ、次回は12/17。英インフレの高止まりを背景に12月の追加利上げが織り込まれている。12/1にブリーデン副総裁とピル・チーフエコノミストの発言機会があり、利上げ姿勢を確かめる場になる。'),
    ('RBA', '🇦🇺 AUD', '4.85%', 'var(--red)', 'タカ派（IMFは追加利上げへの備えを求める）',
     '11/3の会合で4.85%へ利上げ、次回は12/8。10月CPIの上振れと第3四半期の民間設備投資の大幅増で早期利下げ観測は後退し、27日にはIMFが豪中銀に追加利上げの準備をしておくよう求めた。12/2の第3四半期GDPが12月会合前の最後の大きな材料。'),
    ('RBNZ', '🇳🇿 NZD', '2.75%', 'var(--red)', 'タカ派寄り（政権維持の見通しで物価安定重視が続く）',
     '9月に2.75%へ利上げした後は据え置き、次回は12/9。27日に確定したNZ総選挙は連立与党が過半数を割ったが、新党のオポチュニティ党の協力で多数派を保つ見通し。中銀の責務に「雇用の最大化」を戻す野党への政権交代がなくなり、物価安定を軸にしたタカ派寄りの運営が続くとの見方でNZドルは買い戻された。'),
    ('BOC', '🇨🇦 CAD', '2.50%', 'var(--red)', 'タカ派転換（10月利上げ後）',
     '10/28の会合で2.50%へ利上げ、次回は12/9。本日22:30の9月GDP（前月比 予想-0.1%）と第3四半期GDP（前期比年率 予想+1.5%）、12/4の11月雇用統計が12月会合の判断材料。'),
    ('SNB', '🇨🇭 CHF', '0.00%', 'var(--muted)', 'ハト派〜中立（フラン高を警戒）',
     '2025年6月に0.00%へ下げて以降据え置き、次回は12/10。株高でフラン買いは一服し、ドルスイスは27日に0.8345から0.8374まで上げた。本日17:00の第3四半期GDP（前期比 予想+0.2%）で景気の減速を確かめる。'),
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
        <h3>株高と米金利高で円売り・ドル買いのまま週明けへ。今日は植田総裁の講演が円の向きを決め、ドル円は159.14円と159.60円のどちらを抜けるか</h3>
        <p>先週末のドル円は、東京CPIの下振れで円が買われる場面はなく、日経平均の1,211円高で円が売られた。NY時間は米10年債利回りが4.88%台から4.93%台へ上がってドルが買われ、159.60円の高値に届いた。ただ連休中で参加者が少なく、160円へ向かう勢いはなかった。ユーロはフランスとスペインのインフレ鈍化で売られ、ユーロドルは1.0936ドルまで下げた。今日は10:05の植田総裁の講演が12/18の利上げにどこまで触れるかで円が動く。踏み込めば円買いで159.14円割れ、慎重なら円売りで159.60円の上抜けを試す。11月最後の営業日で、ロンドン16時（日本時間翌01:00）の値決めにかけて月末のドル売買が出やすい。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>AUD/JPY 🇦🇺🇯🇵</h3>
        <p>4時間足デイトレ適性は2位（11/27時点、スコア74・適、ADX29.0、5日ADR 103.7pips・5年比116%、方向はレンジ）。27日は105.54円から106.56円まで上げ、106.08円で引けた。上げた理由は2つ。1つ目は株高で円が売られたこと。2つ目はNZ総選挙で政権が維持される見通しになりオセアニア通貨が買われたことと、IMFが豪中銀に追加利上げの準備を求めたこと。今日は植田総裁の講演で円側が動く。タカ派なら106.08円割れから105.54円を目安に戻り売り、慎重なら106.56円の上抜けを15分・30分足で確かめて買いを考える。12/2の豪GDPと12/8の豪中銀会合が控える。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--orange,#e67e22)">MEDIUM</h3>
        <p>VIXは23.81（前日比-2.99）と下がったが、警戒の目安の20を上回ったまま。今日は月末で、植田総裁の発言が円を大きく動かし得る。27日はフーシ派のサウジの製油所攻撃で原油が一時86ドル台に上げ、中東の緊張は続く。週末のOPECプラス閣僚級会合は現行の生産目標の維持で原則合意したとされる（要確認）。今週は12/1と12/3にエヌビディアのフアンCEOが米議会に出席し、AI株の不安が再燃すれば円買い。12/4は米雇用統計。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>8件</h3>
        <p>日 植田日銀総裁 講演(10:05)・記者会見(午後)、中 製造業・非製造業PMI(10:30)、独 CPI速報値(22:00)、加 GDP(22:30)、欧 ラガルドECB総裁(23:30・25:30)、米 シカゴPMI(23:45)</p>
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
              <li>なし。米国は感謝祭の連休明けで参加者が戻る。今日は11月最後の営業日。</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">📌 必見経済指標（時刻順）</div>
            <ul class="points-list">
              <li>10:05 🇯🇵 日 植田日銀総裁 あいさつ（名古屋での金融経済懇談会）（◎）</li>
              <li>10:30 🇨🇳 中 製造業PMI（11月）予想49.4・前回49.3／非製造業PMI 予想49.6・前回49.7（○）</li>
              <li>午後（時刻未定）🇯🇵 日 植田日銀総裁 記者会見（◎）</li>
              <li>22:00 🇩🇪 独 消費者物価指数 速報値（11月）前月比 予想-0.3%・前年比 予想+2.7%（○）</li>
              <li>22:30 🇨🇦 加 GDP（9月）前月比 予想-0.1%、第3四半期GDP 前期比年率 予想+1.5%（○）</li>
              <li>23:30 🇪🇺 欧 ラガルドECB総裁 講演（◎）</li>
              <li>23:45 🇺🇸 米 シカゴ購買部協会景気指数（11月）予想55.0・前回55.3（BB）</li>
              <li>25:30 🇪🇺 欧 ラガルドECB総裁 欧州議会経済通貨委員会（ECON）公聴会（◎）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>ドル円：159.14円と159.60円</strong>：先週末の安値は東京昼前の159.14円、高値はNY時間の159.60円。27日は200日移動平均線の158.99円を上抜けて引けた。今朝は159.48〜159.56円で動いている。159.10円の下には損切りの売り注文が控え、割り込むと下げが速まりやすい。上は節目の160.00円で、160円が近づくと為替介入への警戒で上値は重い。15分・30分足で159.60円を上抜ければ160.00円手前まで、159.14円を割れば158.99円の200日線、その下は24日安値の158.75円を想定する。</li>
              <li><strong>植田総裁：12月利上げの地ならしがあるか</strong>：12/18の日銀会合まで3週間を切った。先週は田村審議委員が利上げペースの加速を支持した一方、東京CPIの総合は前年比+2.8%と予想+3.1%を下回った。講演と記者会見で利上げに前向きな表現が出れば円買い、物価の鈍化を理由に慎重さを見せれば円売り。19:00には10/29〜11/26の為替介入の実績が公表される。</li>
              <li><strong>ユーロ：インフレ鈍化とフランスの格付け</strong>：27日はフランスCPIが前年比+2.9%（予想+3.4%）、スペインCPIが+4.1%（予想+4.7%）と下振れ、ECBの追加利上げ観測が後退した。S&Pはフランスの格付け見通しを「ネガティブ」へ下げた。ユーロドルは1.10ドル手前で上値を抑えられ1.0936ドルで引け、今朝は1.0932〜1.0945ドル。1.0920ドルには買い注文が厚い。22:00の独CPIが下振れればユーロ売りが続き、ユーロ円は174.36円の安値を試す。上は175.00〜175.10円に売り注文が並ぶ。</li>
              <li><strong>月末の値決め</strong>：今日は11月最後の営業日。先週末もロンドン16時の値決めに絡んだドル買いが出た。今日も日本時間翌01:00にかけて、月末のドルの売買で値が飛びやすい。</li>
              <li><strong>今週の米国：雇用統計とフアンCEOの証言</strong>：FRB高官は12/10まで発言を控えるため、ドルは指標で動く。12/1のISM製造業景況指数（予想55.0）、12/2のADP雇用者数（予想+8.0万人）、12/4の雇用統計（非農業部門雇用者数 予想+9万人、失業率 予想4.1%）が12/9のFOMCの判断材料。フアンCEOは12/1に米下院の非公開聴取、日本時間12/4 00:00に上院銀行委員会の公開公聴会で証言する。AI株が崩れれば円買いが戻る。</li>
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
          <strong>VIX</strong>：23.81（前日比-2.99）。株高で低下したが20を上回る。<strong>米国債利回り</strong>：10年債4.934%（+0.086）、2年債4.704%（+0.069）。株高で安全資産の米国債が売られた。2-10年差は約+23bp。<strong>ドルインデックス（DXY）</strong>：104.01（+0.35）。ユーロ安とポンド安でドルが全面高。<strong>金</strong>：NY金先物12月限は3,650.00ドル（+84.30）。株高で換金売りが後退し、値頃感の買いも入った。<strong>原油</strong>：WTI 1月限は83ドル台前半。フーシ派のサウジアラムコのジャザン製油所への攻撃で一時86ドル台半ばまで上げたが、NY時間に売り戻された。<strong>株式</strong>：ダウは50,774.94ドル（+591.99）で4日続伸、ナスダックは+2.31%、半導体株指数は+4.69%。日経平均は58,711.11円（+1,211.95円）。<br><br><strong>政策金利（11/30確認）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、FRB・RBNZ・BOC 12/9、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 30日 植田総裁講演・中国PMI・独CPI・加GDP・ラガルド総裁、12/1 ユーロ圏CPI・米ISM製造業・米求人件数・フアンCEO下院聴取、12/2 豪GDP・米ADP、12/3 米ISM非製造業・フアンCEO上院証言（日本時間12/4 00:00）、12/4 米雇用統計・加雇用統計・トランプ大統領のレーガン国防フォーラム演説・OECD経済見通し。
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
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア80・最適。ADX29.1、5日ADR 68.7pips（5年比116%）、4H方向は下降。ただ27日は株高でフラン買いが一服し、米金利高のドル買いで0.8345から0.8374まで反発した。下降トレンドの戻りか転換かを17:00のスイスGDPと株の動きで確かめる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア74・適。ADX29.0、5日ADR 103.7pips（5年比116%）、4H方向はレンジ。27日は株高とオセアニア通貨高で106.56円まで上げ106.08円引け。今日は植田総裁の講演で円側が動く。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア66・適。ADX28.7、5日ADR 62.8pips（5年比94%）、4H方向は下降。今日22:30の9月GDPと第3四半期GDPが直接の材料。下振れならカナダドル売りで下降の流れが止まる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア59・候補。ADX17.9、5日ADR 133.5pips（5年比122%）、4H方向はレンジ。値幅は大きいがトレンドは弱い。仏・西のインフレ鈍化でユーロが売られる一方、豪ドルは利上げ観測で支えられ、下方向に傾きやすい。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア54・候補。ADX26.0、5日ADR 53.6pips、4H方向はレンジ。27日はNZドル高に連れて0.6667ドル付近まで上げた。0.6680ドルには売り注文が厚く、超えると損切りの買いが出やすい。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/11/27 11:19 JST生成分のスコアを使用した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。USD/JPYは11/27時点10位（スコア35・見送り、ADX13.1、方向は上昇）。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-11-27 金）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <div class="topic">
            <div class="topic-title">【トピック1】東京：CPIの下振れは材料にならず、株高で円売り（ドル円 159.14円→159.38円）</div>
            08:30の11月東京都区部CPIは総合が前年比+2.8%と予想の+3.1%を下回り、生鮮食品を除くコアは+2.9%で予想どおりだった。12月利上げ観測を崩すほどの内容ではなく、円買いは広がらなかった。ドル円は正午にかけてドル売りで159.14円まで下げたが、午後はエヌビディアへの不安の後退でアジア株が大きく上げ、日経平均が1,211円高の58,711円で引けると円売りが強まった。この時点のドル円は159.38円。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】オセアニア通貨が上昇：NZは政権維持の見通し、豪はIMFが利上げへの備えを要求</div>
            NZ総選挙の結果が確定し、連立与党は過半数を割った。NZドル円は一時86.92円まで下げたが、新党のオポチュニティ党が連立与党を支持する見通しが伝わると急反発し、87.64円付近まで上げた。中銀の責務に「雇用の最大化」を戻すことを掲げる野党への政権交代がなくなり、中銀のタカ派寄りの運営が続くと受け止められた。豪ドルもIMFが豪中銀に追加利上げの準備を求めたことで買われ、豪ドル円は106.56円まで上げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】ロンドン：仏・西のインフレが大きく鈍化し、ユーロ売り（ドル円 159.57円）</div>
            フランスの11月CPIは前年比+2.9%（予想+3.4%）、スペインは+4.1%（予想+4.7%）と、どちらも予想を大きく下回った。原油安によるエネルギー価格の下落とサービス価格の鈍化が理由。ECBの追加利上げ観測が後退し、ユーロは対ポンドでも売られた。欧州株高で円売りは続き、ドル円はロンドン序盤に159.57円まで上げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】NY：米長期金利の上昇でドル全面高、ドル円は159.60円で週を終える</div>
            AI関連株が買い戻され、ナスダックは2.31%高、ダウは591ドル高となった。株高で安全資産の米国債が売られ、10年債利回りは4.88%台から4.93%台へ上がった。10月の米卸売在庫が前月比+0.9%と予想の+0.5%を上回ったこともドル買いを後押しした。1月FOMCでの連続利上げの織り込みは65%前後まで上がった。ドル円は159.60円まで上げて159.56円で引け、ユーロドルは1.0931ドルまで下げた。ブラックフライデーの短縮取引で参加者は少なく、160円を試す勢いはなかった。
          </div>
          <div class="handover">
            <strong>本日（11/30月）への引継ぎ：先週末は株高と米金利高で円とユーロが売られ、ドルが買われた一日だった。ドル円は159.56円、ユーロドルは1.0936ドル、ユーロ円は174.36円、豪ドル円は106.08円で週を終えた。ドル円は200日線の158.99円を上回って引けたが、160円手前では介入への警戒が上値を抑える。週末にS&Pがフランスの格付け見通しを引き下げ、OPECプラスは現行の生産目標の維持で原則合意したとされる（要確認）。今朝のドル円は159円台半ばで小動き。今日は10:05の植田総裁の講演で円の方向が決まり、夜は独CPIとラガルド総裁でユーロ、月末の値決めでドル全体が動く。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、25:30は12/1火01:30）。冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
