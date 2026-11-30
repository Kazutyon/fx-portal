# -*- coding: utf-8 -*-
"""FX日報 2026-12-01（火）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-01'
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

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）


HERO_SUB = ('11/30（月）のドル円は、植田日銀総裁の円安けん制で159.38円まで下げたが、米長期金利の上昇と月末のドル買いで159.79円まで戻し、159.5円台で引けた。'
            '本日は19:00のユーロ圏CPIと24:00の米ISM製造業景況指数・求人件数が焦点で、昨年4月以来の安値にあるユーロドルの下げが続くかを確かめる。')

CAL = [
    ('08:30', '🇯🇵 日', '失業率（10月）', '×', '2.4%', '2.4%'),
    ('08:30', '🇯🇵 日', '有効求人倍率（10月）', '×', '1.19倍', '1.19倍'),
    ('08:50', '🇯🇵 日', '法人企業統計 設備投資（7-9月）前年比', '低', '+4.2%（要確認）', '+1.6%'),
    ('08:50', '🇯🇵 日', '法人企業統計 売上高（7-9月）前年比（要確認）', '低', '—', '+5.9%'),
    ('08:50', '🇯🇵 日', '法人企業統計 経常利益（7-9月）前年比（要確認）', '低', '—', '+24.6%'),
    ('09:01', '🇬🇧 英', 'BRC店舗物価指数（11月）前年比（要確認）', '低', '+2.3%', '+2.1%'),
    ('09:30', '🇦🇺 豪', '住宅建設許可件数（10月）前月比', '○', '-3.6%（-3.8%の見方あり・要確認）', '+5.1%'),
    ('09:30', '🇦🇺 豪', '第3四半期 経常収支', '○', '-250億豪ドル（-255億豪ドルの見方あり・要確認）', '-272億豪ドル'),
    ('09:30', '🇯🇵 日', '製造業PMI 確報値（11月）', '低', '53.7', '53.7'),
    ('10:45', '🇨🇳 中', 'RatingDog製造業PMI（11月）', '○', '51.4（51.7の見方あり）', '52.0'),
    ('14:00', '🇮🇳 印', '製造業PMI 確報値（11月）（要確認）', '低', '—', '56.0'),
    ('14:30', '🇦🇺 豪', '商品価格指数（11月）前年比（要確認）', '低', '—', '+12.5%'),
    ('16:00', '🇬🇧 英', 'ネーションワイド住宅価格（11月）前月比', '△', '-0.2%', '±0.0%'),
    ('16:00', '🇬🇧 英', 'ネーションワイド住宅価格（11月）前年比（要確認）', '△', '+0.1%', '+0.5%'),
    ('16:00', '🇹🇷 トルコ', 'GDP（7-9月）前年比（要確認）', '低', '+2.3%', '+2.3%'),
    ('16:30', '🇨🇭 ス', '小売売上高（10月）前年比', '△', '+1.8%（要確認）', '+1.6%'),
    ('17:15', '🇦🇺 豪', 'ブロックRBA総裁 発言', '◎', '要人発言', '—'),
    ('17:15', '🇪🇸 西', '製造業PMI（11月）（要確認）', '低', '52.5', '52.2'),
    ('17:30', '🇨🇭 ス', '製造業PMI（11月）', '×', '56.3（56.2の見方あり）', '56.7'),
    ('17:45', '🇮🇹 伊', '製造業PMI（11月）（要確認）', '低', '50.0', '49.4'),
    ('17:50', '🇫🇷 仏', '製造業PMI 確報値（11月）', '×', '47.9', '47.9'),
    ('17:55', '🇩🇪 独', '製造業PMI 確報値（11月）', '×', '55.0', '55.0'),
    ('17:55', '🇬🇧 英', 'ピルBOE理事（チーフエコノミスト）発言', '△', '要人発言', '—'),
    ('18:00', '🇪🇺 欧', '製造業PMI 確報値（11月）', '×', '52.9', '52.9'),
    ('18:00', '🇿🇦 南ア', 'GDP（7-9月）（要確認）', '低', '+0.9%', '+0.9%'),
    ('18:30', '🇬🇧 英', '製造業PMI 確報値（11月）', '△', '52.7', '52.7'),
    ('19:00', '🇪🇺 欧', '消費者物価指数（HICP）速報値（11月）前年比', '◎', '+3.8%（+4.0%の見方あり）', '+4.0%'),
    ('19:00', '🇪🇺 欧', '消費者物価指数（HICP）コア 速報値（11月）前年比', '◎', '+2.6%', '+2.6%（+2.5%の見方あり・要確認）'),
    ('20:00', '🇧🇷 ブラジル', 'FGV消費者物価指数（IPC-S）（要確認）', '低', '—', '+0.38%'),
    ('21:50', '🇬🇧 英', 'ブリーデンBOE副総裁 発言（22:00の見方あり・要確認）', '△', '要人発言', '—'),
    ('22:00', '🇧🇷 ブラジル', '製造業PMI（11月）（要確認）', '低', '—', '46.1'),
    ('23:30', '🇨🇦 加', '製造業PMI（11月）（要確認）', '低', '—', '49.6'),
    ('23:45', '🇺🇸 米', '製造業PMI 確報値（11月）', 'C', '54.5', '54.5'),
    ('24:00', '🇺🇸 米', 'ISM製造業景況指数（11月）', 'S', '55.0', '55.5'),
    ('24:00', '🇺🇸 米', 'ISM製造業 仕入価格指数（11月）（要確認）', '低', '71.4', '75.2'),
    ('24:00', '🇺🇸 米', 'JOLTS求人件数（10月）', 'AA', '743.5万件（745.0万件の見方あり）', '752.3万件'),
    ('24:00', '🇺🇸 米', '建設支出（10月）前月比', 'C', '+0.8%（+0.7%の見方あり）', '-1.9%'),
    ('24:00', '🇺🇸 米', 'ボウマンFRB副議長 発言（投票権あり）', 'A', '要人発言', '—'),
    ('24:10', '🇺🇸 米', 'RCM/TIPP景気楽観指数（12月）（要確認）', '低', '49.3', '48.5'),
    ('未定', '🇺🇸 米', '自動車販売（11月・2日までに）（要確認）', '低', '1570万台', '1554万台'),
    ('未定', '🇺🇸 米', 'フアン・エヌビディアCEO 下院3委員会の非公開聴取', '—', '要人発言', '—'),
    ('24:50', '🇳🇿 NZ', 'GDT乳製品価格指数（要確認）', '低', '—', '±0.0%'),
    ('30:30', '🇺🇸 米', 'API週間石油在庫統計（要確認）', '低', '—', '—'),
    ('30:45', '🇳🇿 NZ', '住宅建設許可件数（10月）前月比', '△', '—', '-7.9%'),
    ('30:45', '🇳🇿 NZ', '第3四半期 貿易物価指数 前期比（要確認）', '低', '+3.1%', '-9.0%'),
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
        <h3>植田総裁の円安けん制でも円買いは続かず、ドル円は159円台で膠着。今日はユーロ圏CPIと米ISMでユーロドルの1.0864ドル割れとドル円の159.79円超えを確かめる</h3>
        <p>昨日の植田総裁は「円安方向の動きが進んでいる」と述べ、12月会合も含めて毎回適切に判断するとして12月利上げを否定しなかった。円は一時買われたが、午後の会見で「物価の上振れリスクは足元で火が付くところまで至っていない」と述べると円買いは止まった。夜は米長期金利が4.98%まで上がり、月末の値決めのドル買いも入ってドル円は159.79円まで戻した。ユーロはドイツのインフレ鈍化とスペインの政権交代の見通しで売られ、ユーロドルは昨年4月以来の安値1.0864ドルを付けた。今日は19:00のユーロ圏CPIが予想+3.8%を下回ればユーロ売りが続き、上回れば売られ過ぎの反動で1.09ドル台へ戻す。24:00の米ISM製造業景況指数と求人件数が強ければドル買いで、ドル円は159.79円の上抜けから160円を試す。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>EUR/USD 🇪🇺🇺🇸</h3>
        <p>4時間足デイトレ適性は5位（11/30時点、スコア54・候補、ADX15.3、5日ADR 67.0pips・5年比98%、方向は下降）。昨日は1.0946ドルから1.0864ドルまで下げ、昨年4月以来の安値を付けた。下げた理由は3つ。フランスの格付け見通しの引き下げ、スペイン総選挙での政権交代の見通し、ドイツの11月CPIの下振れ（前年比+2.6%、予想+2.8%）。売られ過ぎを示すRSIは28まで下がっている。今日は19:00のユーロ圏CPIで方向が決まる。下振れなら1.0900ドルへの戻りを15分・30分足で売り、1.0864ドル割れを狙う。上振れなら1.0864ドルを守った反発で買い戻しが入り、1.0904〜1.0925ドルが戻りの目安。24:00の米ISMが強ければ、ユーロ売り・ドル買いが重なる。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--orange,#e67e22)">MEDIUM</h3>
        <p>VIXは21.88（前日比-1.93）と下がったが、警戒の目安の20を上回ったまま。今日はエヌビディアのフアンCEOが米下院3委員会の非公開聴取に出席し、議会関係者から対中半導体規制の強化を示す発言が出ればAI株が売られ円買いになる。ドル円は160円が意識され、為替介入への警戒で上値は重い。原油はイラクのOPEC脱退示唆で82ドル台へ下げた。トランプ大統領はイスラエルに新政権発足前のイラン攻撃を控えるよう求めた（要確認）。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>8件</h3>
        <p>豪 住宅建設許可・経常収支(09:30)、中 製造業PMI(10:45)、豪 ブロックRBA総裁(17:15)、欧 CPI速報値(19:00)、米 ISM製造業景況指数・JOLTS求人件数・ボウマンFRB副議長(24:00)、米 フアンCEO議会聴取(時刻未定)</p>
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
              <li>なし。今日は12月最初の営業日で、月初めの売買が出やすい。</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">📌 必見経済指標（時刻順）</div>
            <ul class="points-list">
              <li>09:30 🇦🇺 豪 住宅建設許可件数（10月）予想-3.6%・前回+5.1%／第3四半期経常収支 予想-250億豪ドル（○）</li>
              <li>10:45 🇨🇳 中 RatingDog製造業PMI（11月）予想51.4・前回52.0（○）</li>
              <li>17:15 🇦🇺 豪 ブロックRBA総裁 発言（◎）</li>
              <li>19:00 🇪🇺 欧 消費者物価指数 速報値（11月）前年比 予想+3.8%・前回+4.0%／コア 予想+2.6%（◎）</li>
              <li>24:00 🇺🇸 米 ISM製造業景況指数（11月）予想55.0・前回55.5（S）</li>
              <li>24:00 🇺🇸 米 JOLTS求人件数（10月）予想743.5万件・前回752.3万件（AA）</li>
              <li>24:00 🇺🇸 米 ボウマンFRB副議長 発言（A）</li>
              <li>時刻未定 🇺🇸 米 フアン・エヌビディアCEO 下院3委員会の非公開聴取</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>ドル円：159.38円と159.79円</strong>：昨日の安値は植田総裁の講演後の159.38円、高値は月末の値決めにかけての159.79円。21日線と200日線はどちらも159円ちょうど付近にあり、その上で底堅い。上は節目の160.00円で、160円台は政府・日銀の「防衛ライン」と意識され、介入への警戒で買いが続かない。15分・30分足で159.79円を上抜ければ160.00円手前まで、159.38円を割れば先週末安値の159.14円、その下は159.00円の移動平均線を想定する。</li>
              <li><strong>日銀：12月利上げの織り込み</strong>：短期金融市場は12月を含めて今後12カ月で2回程度の利上げを織り込み、到達点は1.75%程度とみている。一部の審議委員は中立金利を2.00%としており、日銀がこれを示せば円買いが強まる。ドル円の短期の変動率は低いままで、円の動きが出れば一気に値が飛びやすい。次回会合は12/18。</li>
              <li><strong>ユーロ：19:00のCPIと1.0864ドル</strong>：ドイツの11月CPIは前年比+2.6%（予想+2.8%）、EU基準でも+2.7%（予想+2.9%）と下振れた。ラガルド総裁は昨夜、慎重な政策運営が引き続き適切で、特定の金利の道筋を事前に約束しないと述べた。一方で短期金融市場は12月の0.25%利上げを織り込んだまま。ユーロ圏CPIが下振れれば利上げ観測が後退してユーロ売り、ユーロ円は24日の年初来安値173.19円を試す。</li>
              <li><strong>ポンド：1.3010ドルの年初来安値</strong>：ポンドドルは昨日1.3015ドルまで下げ、先週の安値1.3010ドルに迫った。短期金融市場は英中銀の利上げを来年までに3〜4回織り込むが、ポンドは買われていない。今日は17:55にピル理事、21:50にブリーデン副総裁が話す。1.3010ドルを割れば1.30ドル割れを試す。</li>
              <li><strong>今週の米国：雇用統計とフアンCEO</strong>：FRB高官は12/10まで発言を控える期間に入っているが、24:00にボウマン副議長の日程がある。今日のISMと求人件数、12/2のADP雇用者数、12/4の雇用統計（非農業部門雇用者数 予想+9万人）が12/9のFOMCの判断材料。フアンCEOは今日の非公開聴取のあと、日本時間12/4 00:00に上院銀行委員会の公開公聴会で証言する。</li>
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
          <strong>VIX</strong>：21.88（前日比-1.93）。株高で低下したが20を上回る。<strong>米国債利回り</strong>：10年債4.954%（+0.024）、2年債4.758%（+0.054）。10年債は一時4.98%まで上がったが、月末の持ち高調整で上げ幅を縮めた。2-10年差は+19bp（前日+22bp）に縮小。<strong>金</strong>：NY金先物2月限は3,665.80ドル（-2.70）。米利上げ観測とドル高で戻りを売られた。<strong>原油</strong>：WTI 1月限は82.40ドル（-0.68）。週末のOPECプラス会合で2027年の生産目標の決定が見送られ、生産枠の引き上げを求めるイラクが脱退を示唆したことが重し。<strong>株式</strong>：ダウは50,823.73ドル（+48.79）で5日続伸、ナスダックは+1.45%。日経平均は60,070.75円（+1,359.64円）で13日以来の6万円回復。日経平均先物の夜間取引は60,010円（日中比-220円）。<br><br><strong>政策金利（11/30確認・据え置き）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8、FRB・RBNZ・BOC 12/9、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 12/1 ユーロ圏CPI・米ISM製造業・米求人件数・フアンCEO下院聴取、12/2 豪GDP・米ADP、12/3 米ISM非製造業・フアンCEO上院証言（日本時間12/4 00:00）、12/4 米雇用統計・加雇用統計。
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
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア73・適。ADX23.4、5日ADR 137.4pips（5年比126%）、4H方向はレンジ。今日は17:15のブロックRBA総裁と19:00のユーロ圏CPIが続き、両方の通貨に材料がある。ユーロはインフレ鈍化と政治不安で売られ、豪ドルは利上げ観測で支えられており、下方向に傾きやすい。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア63・候補。ADX27.4、5日ADR 61.1pips（5年比92%）、4H方向は下降。昨日の加第3四半期GDPは前期比年率+2.2%と予想を上回り、10月の先行推計も前月比+0.2%とプラスに戻った。カナダドルが買われ、1.4268から1.4250カナダドルへ下げた。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア61・候補。ADX21.5、5日ADR 99.2pips（5年比111%）、4H方向はレンジ。昨日は米金利高のドル買いで豪ドルが対ドルで0.6600ドルまで売られ、豪ドル円は105円台半ばへ下げた。106.70円と107.00円に売り注文が並ぶ。今日は09:30の豪指標と17:15のブロック総裁が材料。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア58・候補。ADX21.3、5日ADR 63.7pips（5年比107%）、4H方向はレンジ。昨日のスイス第3四半期GDPは前期比-0.1%とマイナスに転じ、KOF景気先行指数も106.1と前回107.6から下げた。フランが売られ、0.8392から0.8431まで上げた。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア54・候補。ADX15.3、5日ADR 67.0pips（5年比98%）、4H方向は下降。昨日は1.0864ドルと昨年4月以来の安値を付けた。19:00のユーロ圏CPIと24:00の米ISMが続き、今日一番値が動きやすいペア。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/11/30 10:29 JST生成分のスコアを使用した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。USD/JPYは11/30時点11位（スコア24・見送り、ADX11.6、方向は上昇）。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-11-30 月）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は159.4円台で始まり、朝は株高で円が売られた。東京の午前は植田総裁が円安をけん制して円が買われたが、午後は日経平均の6万円回復で円売りに戻った。ロンドンはユーロ売りでドルが買われ、NYは米長期金利の上昇と月末の値決めで159.79円まで上げたあと伸び悩み、159.5円台で取引を終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：植田総裁が円安をけん制、ただ円買いは続かず（ドル円 安値159.38円）</div>
            名古屋での講演で植田総裁は、消費者物価が年度末にかけて3%を超えることもあり得ると述べ、「このところ円安方向の動きが進んでいる、動向を注視していきたい」と円安への警戒を示した。追加利上げは「次回会合を含め、毎回の会合で適切に判断する」とし、12月の利上げを排除しなかった。円が買われ、ドル円は昼前に159.38円まで下げた。ただ午後の会見では「これまでの利上げの影響は必ずしも出尽くしていない」「物価の上振れリスクは足元で火が付くところまで至っていない」と述べ、利上げを急ぐ姿勢は見えなかった。日経平均が1,359円高の60,070円で引けると円売りが戻り、東京終盤にはドル円が159.72円まで上げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】欧州：フランス・スペイン・ドイツの悪材料が重なり、ユーロドルは1.09ドル割れ（ユーロドル 安値1.0864ドル）</div>
            ユーロは朝から売られた。先週末にS&Pがフランスの格付け見通しを「ネガティブ」へ引き下げ、スペインでは総選挙に敗れたサンチェス暫定首相が党首を辞任し、右派連合への政権交代が見込まれる。22:00のドイツ11月CPIは前年比+2.6%と予想の+2.8%を下回り、ECBの利上げ観測を支える材料が弱まった。NY時間に米長期金利が上がるとドル買いも重なり、ユーロドルは23日の安値1.0881ドルを割り込んで昨年4月以来の安値を付けた。ユーロ円も173.51円まで下げた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：米長期金利の上昇と月末の値決めでドル買い（ドル円 高値159.79円）</div>
            23:45の米シカゴ購買部協会景気指数は57.4と予想を上回り、10年債利回りは4.98%まで上がって5%に迫った。日本時間01:00のロンドン16時の値決めに向けてドル買いが入り、ドル円は159.79円まで上げた。ただ160円が近づくと介入への警戒で買いは続かず、利回りが4.93%台へ下がるとドル円も159.56円まで押し戻された。ダラス連銀製造業活動指数は6.8と予想を下回り、新規受注がマイナスに転じた。カナダの第3四半期GDPは予想を上回り、カナダドルが買われた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック4】原油：OPECプラスの対立で82ドル台へ下げ（WTI 82.40ドル）</div>
            週末のOPECプラス会合では2027年の生産目標の決定が見送られた。生産枠の引き上げを求めるイラクがOPECからの脱退を示唆し、UAEに続いて脱退すれば供給が増えるとの見方から原油が売られた。WTIは一時84.85ドルまで上げたが、82.40ドルで引けた。原油安はインフレ懸念を和らげ、資源国通貨のカナダドルにとっては重しになる。
          </div>
          <div class="handover">
            <strong>本日（12/1火）への引継ぎ：昨日は植田総裁の円安けん制で円が買われたものの続かず、米金利高と月末のドル買いでドル円が159円台後半に戻した一日だった。ドル円は159.5円台、ユーロドルは1.087ドル台、ユーロ円は173円台後半で引けた。ドル円は159円ちょうどの移動平均線の上で底堅いが、160円手前では介入への警戒が上値を抑える。ユーロは悪材料が重なり、昨年4月以来の安値圏にある。今日は19:00のユーロ圏CPIでユーロの方向が決まり、24:00の米ISMと求人件数でドル全体が動く。フアンCEOの非公開聴取をめぐる報道で株が崩れれば円買いが出る。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:00は12/2水00:00、30:45は12/2水06:45）。冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
