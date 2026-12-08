# -*- coding: utf-8 -*-
"""FX日報 2026-12-08（火）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-08'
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


HERO_SUB = ('12/7（月）のドル円は、東京で160.98円まで上げたが161円の手前で止まり、FOMCを控えたドル売りと米ハイテク株安による円買いで160.21円まで下げ、160.34円で終えた。'
            '本日は12:30のRBAで豪ドルが先に動き、FOMC初日の米国は22:30の貿易収支と27:00の10年債入札で米金利の向きを確かめる。')

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('05:00', '🇺🇸 米', '消費者信用残高（10月）（発表済み・結果+61.5億ドル）', 'C', '+126億〜142億ドル（要確認）', '+278億ドル'),
    ('06:45', '🇳🇿 NZ', '第3四半期製造業売上高 前期比（発表済み）', '△', '—', '+3.1%'),
    ('08:30', '🇯🇵 日', '毎月勤労統計 現金給与総額（10月）前年比', '低', '+3.8%', '+4.6%'),
    ('08:30', '🇯🇵 日', '実質賃金（10月）前年比（要確認）', '低', '+1.1%', '+2.2%'),
    ('08:30', '🇯🇵 日', '家計支出（10月）前年比', '低', '-2.1%', '-6.8%'),
    ('08:50', '🇯🇵 日', '第3四半期GDP（改定値）前期比', '○', '±0.0%', '±0.0%'),
    ('08:50', '🇯🇵 日', '第3四半期GDP（改定値）前期比年率（要確認）', '○', '±0.0%', '-0.1%'),
    ('08:50', '🇯🇵 日', '第3四半期名目GDP（改定値）前期比（要確認）', '○', '+0.4%', '+0.4%'),
    ('08:50', '🇯🇵 日', '第3四半期GDPデフレーター（改定値）前年比', '○', '+2.4%', '+2.4%'),
    ('08:50', '🇯🇵 日', '国際収支 経常収支（10月）', '×', '+2兆7691億円（+2兆7627億円の見方あり・要確認）', '+2兆3723億円'),
    ('08:50', '🇯🇵 日', '国際収支 貿易収支（10月）（要確認）', '△', '-2167億円', '-1875億円'),
    ('08:50', '🇯🇵 日', '銀行貸出（11月）前年比', '低', '+5.2%（要確認）', '+5.2%'),
    ('09:01', '🇬🇧 英', 'BRC小売売上高調査（11月）前年比（要確認）', '低', '+1.3%', '+1.1%'),
    ('09:30', '🇦🇺 豪', 'NAB企業信頼感指数（11月）', '△', '—', '-15'),
    ('09:30', '🇦🇺 豪', 'NAB企業景況感指数（11月）（要確認）', '△', '—', '-2'),
    ('未定', '🇨🇳 中', '貿易収支（11月）ドル建て', '○', '+1220億ドル（+1200億〜1204億ドルの見方あり・要確認）', '+1052.8億ドル'),
    ('12:30', '🇦🇺 豪', 'RBA政策金利発表・声明', '◎', '4.85%（据え置き）', '4.85%（11月に0.25%利上げ）'),
    ('12:35', '🇯🇵 日', '30年利付国債入札', '○', '—', '—'),
    ('13:30', '🇦🇺 豪', 'ブロックRBA総裁 記者会見', '◎', '要人発言', '—'),
    ('14:00', '🇯🇵 日', '景気ウォッチャー調査 現状判断DI（11月）', '×', '45.6（45.5〜45.7の見方あり・要確認）', '46.1'),
    ('14:00', '🇯🇵 日', '景気ウォッチャー調査 先行き判断DI（11月）', '×', '46.1（要確認）', '46.5'),
    ('16:00', '🇩🇪 独', '鉱工業生産（10月）前月比', '△', '-0.1%', '+0.7%'),
    ('16:00', '🇩🇪 独', '鉱工業生産（10月）前年比（要確認）', '△', '+0.2%', '+0.4%'),
    ('16:45', '🇫🇷 仏', '貿易収支（10月）', '×', '-64億ユーロ（要確認）', '-73.1億ユーロ'),
    ('16:45', '🇫🇷 仏', '経常収支（10月）（要確認）', '×', '—', '-27億ユーロ'),
    ('19:30', '🇬🇧 英', '10年債入札（時刻は要確認）', '低', '—', '—'),
    ('20:00', '🇺🇸 米', 'NFIB中小企業楽観指数（11月）', 'C', '98.1（98.0の見方あり・要確認）', '97.8'),
    ('20:00', '🇧🇷 伯', 'FGV消費者物価指数 IPC-S（週次）（要確認）', '低', '—', '+0.48%'),
    ('21:00', '🇧🇷 伯', '小売売上高（10月）（要確認）', '低', '+1.8%', '+1.7%'),
    ('22:15', '🇺🇸 米', 'ADP週次雇用者数（要確認）', '低', '—', '+2.10万人'),
    ('22:30', '🇨🇦 加', '貿易収支（10月）', '○', '+49.0億カナダドル', '+53.5億カナダドル'),
    ('22:30', '🇺🇸 米', '貿易収支（10月）', 'A', '-1193億ドル', '-1050億ドル'),
    ('22:30', '🇺🇸 米', '第3四半期非農業部門労働生産性（改定値）前期比年率', 'BB', '+4.5%', '+3.6%'),
    ('22:30', '🇺🇸 米', '第3四半期単位労働費用（改定値）前期比年率', 'BB', '-1.4%', '-0.7%'),
    ('27:00', '🇺🇸 米', '10年債入札（390億ドル）', 'S', '—', '—'),
    ('30:30', '🇺🇸 米', 'API週間石油在庫（要確認）', '低', '—', '—'),
    ('終日', '🇺🇸 米', 'FOMC（1日目。結果は日本時間12/10 04:00）', '—', '—', '—'),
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
        <h3>ドル円は161円の手前で押し戻され、FOMCを前にドル買いがひと休みした。今日は12:30のRBAで豪ドルが動き、ドル円は160.21円と160.98円の間でFOMCの結果を待つ</h3>
        <p>昨日は、ドル買いの流れが161円の手前で止まった一日だった。上では介入への警戒と日銀の12月利上げの報道が円を支え、下ではFOMCでの利上げの見方がドルを支えている。今日の一つ目の材料はRBAで、据え置きは織り込み済みのため、声明と会見が来年の利上げに前向きなら豪ドル円は売られ過ぎの戻りで106円台へ、利上げ打ち止めをにじませれば105.20円の安値を試す。二つ目は米金利で、22:30の指標と27:00の10年債入札が弱く金利が下がれば、ドル円は160.21円を割って160円ちょうどへ下げる。入札が不調で金利が上がれば、160円台後半へ戻す。どちらでも161円より上では介入への警戒が強く、高値は追わない。</p>
      </div>
      <div class="card">
        <p class="label">最注目通貨</p>
        <h3>AUD/JPY 🇦🇺🇯🇵</h3>
        <p>4時間足デイトレ適性は2位（12/7 10:22時点、スコア67・適、ADX22.6、方向は下降）。5日ADRは95.9pipsで5年平均の107%と値幅が十分にある。昨日のNYでは105.6円前後まで下げ、20日移動平均線からの下への離れ方は主要通貨で最も大きい。今日は12:30のRBAで、声明が利上げの打ち止めをにじませれば、15分・30分足の戻りの陰線で売り、105.20円（11/30の安値）、その下の104.39円（11/25の安値）を目安にする。追加の利上げに含みを残せば、売られ過ぎの買い戻しで106円台へ戻るため、105.20円を割らないうちは売りを急がない。</p>
      </div>
      <div class="card">
        <p class="label">Market Risk</p>
        <h3 style="color:var(--orange,#e67e22)">MEDIUM</h3>
        <p>昨日の米国株は、エヌビディアが四半期報告書の提出を延ばし、内部統制の不備への懸念が出たことでハイテク株が売られた。ダウは3日続落、ナスダックは1.5%前後下げ、半導体株指数はNY午後に4%超下げた。欧米の株安は円買いを誘いやすい。今日は12:30のRBAと夜の米10年債入札があり、FOMCの結果は日本時間12/10（木）04:00に出て、04:30からウォーシュ議長の会見がある。ドル円は介入への警戒が強い161円の手前にあり、急な値動きには当局の動きが重なりやすい。</p>
      </div>
      <div class="card">
        <p class="label">本日の重要指標</p>
        <h3>8件</h3>
        <p>日 第3四半期GDP改定値(08:50)、中 貿易収支(時刻未定)、豪 RBA政策金利(12:30)、豪 ブロックRBA総裁 記者会見(13:30)、加 貿易収支(22:30)、米 貿易収支(22:30)、米 労働生産性改定値(22:30)、米 10年債入札(27:00)。FOMCは今日から2日間。</p>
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
              <li>イタリアが銀行休業日（要確認）。ほかの主要市場は通常取引。</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">📌 必見経済指標・イベント（時刻順）</div>
            <ul class="points-list">
              <li>08:50 🇯🇵 日 第3四半期GDP（改定値）前期比 予想±0.0%・前回±0.0%（○）</li>
              <li>時刻未定 🇨🇳 中 貿易収支（11月）前回+1052.8億ドル（○）</li>
              <li>12:30 🇦🇺 豪 RBA政策金利発表・声明 予想4.85%で据え置き（◎）</li>
              <li>13:30 🇦🇺 豪 ブロックRBA総裁 記者会見（◎）</li>
              <li>22:30 🇨🇦 加 貿易収支（10月）予想+49.0億カナダドル（○）</li>
              <li>22:30 🇺🇸 米 貿易収支（10月）予想-1193億ドル・前回-1050億ドル（A）</li>
              <li>22:30 🇺🇸 米 第3四半期非農業部門労働生産性（改定値）予想+4.5%・単位労働費用 予想-1.4%（BB）</li>
              <li>27:00 🇺🇸 米 10年債入札（390億ドル）（S）</li>
            </ul>
          </div>
          <div class="points-block">
            <div class="block-title">👁 その他注目点</div>
            <ul class="points-list">
              <li><strong>豪ドル：RBAは据え置きでも声明が焦点</strong>：RBAは前回11/3に0.25%利上げして4.85%とし、今回は据え置きが大方の予想。値動きを決めるのは声明と13:30のブロック総裁の会見で、来年の追加利上げに含みを残せば豪ドル買い、景気への配慮を強めれば豪ドル売り。豪ドル円は20日移動平均線より1%近く下にあり、売りが積み上がっている分、利上げ寄りの内容には買い戻しが大きく出る。</li>
              <li><strong>米国：FOMC初日、焦点は来年の金利見通し</strong>：今会合での0.25%の利上げはほぼ完全に織り込まれ、結果は日本時間12/10 04:00、ウォーシュ議長の会見が続く。焦点は同時に出る来年以降の金利見通しと反対票の数。先週末の雇用者数の減少と昨日のNY連銀調査での期待インフレ率の低下で、来年の追加利上げの見方は後退している。昨日の3年債入札は最高落札利回り4.819%と前回の4.627%を上回った。今夜の10年債入札が不調なら長期金利が上がり、ドルの下支えになる。</li>
              <li><strong>日本：日銀の12月利上げの報道</strong>：日銀が12/18の会合で政策金利を1.25%から1.50%へ上げる公算が大きいと伝わり、昨日の円買いの材料になった。米大手証券の一つは、市場は日銀の利上げの加速を十分に織り込んでいないとして、円買いの持ち高の維持を勧めている。08:50のGDP改定値が上方修正されれば、日銀の利上げの見方を支えて円買いが入る。</li>
              <li><strong>ユーロ：ECBは12/17の利上げの後</strong>：ストゥルナラス・ギリシャ中銀総裁は12月の利上げの可能性が高いとしつつ、その後は分からないと述べた。デコス次期ECB総裁は、物価の安定のために断固として行動する用意があると表明した。ユーロドルは先週の1.07ドル台からの買い戻しで1.0878ドルまで戻しているが、今日の独鉱工業生産が弱ければ、昨日の独製造業受注の予想外の減少と重なり、戻りが鈍る。</li>
              <li><strong>ポンド：英中銀の発言は空振り</strong>：昨日の英中銀・英金融行為監督機構の共催行事では、ベイリー総裁から金融政策への言及が伝わらなかった。英国の材料は12/11の10月GDPと12/17の英中銀会合に移っている。ポンドドルは1.30ドルを挟んだ動きが続く。</li>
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
          <strong>米国債利回り</strong>：NY午後の時点で10年債5.01%（前日比ほぼ変わらず）、2年債4.80%（+0.01）、30年債5.37%。3年債入札は最高落札利回り4.819%、応札倍率2.74倍。<strong>ドル指数</strong>：NY午後の時点で104.61（-0.29）。東京で105.06まで上げた後、FOMCを前にした持ち高の調整で続落した。<strong>金</strong>：NY金先物はNY午後の時点で3,786.30ドル（+3.00）。<strong>原油</strong>：WTI先物はNY午後の時点で82.08ドル（-1.07）と続落。在庫の増加と暖房需要の弱さで、需要の減速と来年の供給過剰が意識された。<strong>株式</strong>：ダウ50,420.61ドル（-340.18）、ナスダック23,826.04（-360.74）（終値は要確認）。エヌビディアの四半期報告書の提出延期と内部統制の不備への懸念でハイテク株が売られた。欧州株はまちまちで、半導体関連が売られた。日経平均先物は夜間取引で通常取引の終値より500円安い59,060円。<br><br><strong>政策金利（据え置き・12/7確認分を引き継ぎ）：</strong> FRB 3.75〜4.00％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 2.75％、BOC 2.50％、SNB 0.00％。次回会合はRBA 12/8（本日12:30）、RBNZ・BOC・FRB 12/9（FOMCの結果は日本時間12/10 04:00）、SNB 12/10、ECB・BOE 12/17、日銀 12/18。<br><br><strong>今週の焦点：</strong> 8日 日本GDP改定値・RBA・米貿易収支・米10年債入札、9日 RBNZ・BOC・FOMC2日目、10日 FOMCの結果公表（04:00）・ウォーシュ議長の会見（04:30）・SNB・米CPI、11日 英GDP・米国のつなぎ予算の期限。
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
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア67・適（2位）。ADX22.6、5日ADR 95.9pips（5年比107%）、4H方向は下降。昨日は欧米の株安による円買いで105.6円前後まで下げた。今日は12:30のRBAで値幅が出る。声明が利上げの打ち止め寄りなら戻り売り、105.20円が目安。利上げに含みを残せば106円台への買い戻しが先に来るため、戻りの頭を確かめてから売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア74・適（1位）。ADX26.4、5日ADR 66.1pips（5年比111%）、4H方向は上昇。ただ昨日はFOMCを前にしたドル売りで0.8509フランまで下げ、0.8525フランで引けた。0.8490フラン（先週末の安値）を保てば15分・30分足の陽線で押し目を買い、割れれば上昇の流れは崩れたとみて見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア63・候補（3位）。ADX30.7、5日ADR 56.2pips（5年比83%）、4H方向は下降。ただ昨日はドル売りで1.0878ドルまで戻し、1.0872ドルで引けた。下降の流れの中の戻りで、1.0880ドル前後で上値が止まり15分・30分足で陰線が出れば売り、1.0820ドルを目安にする。1.0880ドルを明確に超えれば見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア55・候補（5位）。ADX26.6、5日ADR 68.8pips（5年比80%）、4H方向は下降。昨日は1.3007ドルまで上げたが1.30ドルを保てず、1.2999ドルで引けた。英国の材料は12/11のGDPまで乏しく、1.30ドル台で上値が重ければ戻りを売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア46・見送り（9位）。ADX23.2、5日ADR 76.3pips（5年比68%）、4H方向は上昇。160.98円の高値から160.21円まで下げた。上は介入への警戒、下はFOMCでの利上げの見方に挟まれ、今日は160.21〜160.98円を抜けるまで手を出さない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
          </tbody>
        </table>
        <p style="font-size:11px;color:var(--muted);margin-top:10px;">※ 4時間足ランキングは本日分が未更新のため、2026/12/07 10:22 JST生成分のスコアを使用した。昨日の欧米時間の値動きは反映されていない。EUR/AUD（4位・候補）は4H方向がレンジのため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。</p>
      </div>

      <div class="panel wide" id="review">
        <div class="panel-head">
          <h3>📰 前日の相場振り返り（前営業日 2026-12-07 月）</h3>
          <span>前日の主要トピック</span>
        </div>
        <div class="report-body">
          <p>ドル円は160円台半ばで始まり、東京ではFOMCでの利上げの見方に支えられて160.98円まで上げたが、161円の手前で止まった。ロンドンではFOMCを前にした持ち高の調整でドルが売られ、NYでは米ハイテク株の下落で円が買われて160.21円まで下げ、160.34円で終えた。</p>
          <div class="topic">
            <div class="topic-title">【トピック1】東京：161円の手前で止まる（ドル円 高値160.98円）</div>
            先週末の雇用者数の減少を受けても、今週のFOMCでの利上げの見方は変わらず、ドル円は午前から底堅かった。FOMCの金利見通しで1月の連続利上げの見方が強まるとの思惑も、日米金利差を意識したドル買いを支えた。ただ161円台は介入への警戒が強く、昼前後の160.98円で上げが止まった。日銀が12月の会合で政策金利を1.50%へ上げる公算が大きいとの報道も円の支えになった。161円を前に買いが続かなかったのは、上値で円を買う理由が二つ重なっていたからだ。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック2】ロンドン：FOMC前の持ち高調整でドル売り（ドル指数 104.6台へ続落）</div>
            米国債の利回りに大きな動きはなかったが、FOMCを控えてドル買いの持ち高を減らす動きが広がり、ドル指数は続落した。先週末の弱い雇用統計も改めて意識された。ドル円は前日比マイナスに転じて160.28円付近まで下げ、ユーロドルは独連銀総裁のタカ派発言も支えに1.0877ドル付近へ上げた。第3四半期のユーロ圏GDP確報値は改定値から修正がなく、英中銀の総裁からも金融政策への言及はなかった。新しい材料がないなかで、積み上がったドル買いが先に軽くされた。
          </div>
          <div class="topic">
            <div class="topic-title">【トピック3】NY：ハイテク株安と期待インフレ率の低下で円買い（ドル円 安値160.21円）</div>
            エヌビディアが四半期報告書の提出を延ばし、内部統制の不備への懸念からハイテク株が売られ、欧米の株安でリスク回避の円買いが進んだ。NY連銀調査の1年先・3年先の期待インフレ率が下がり、10月の消費者信用残高の伸びも予想を下回ったことで、ドルも売られた。ドル円は160.21円まで下げたが、FOMCでの利上げの見方は変わらず、160円台前半で下げ止まった。3年債入札の利回りが前回を上回り、米2年債・10年債利回りが崩れなかったことも、ドルの下げを小さくした。
          </div>
          <div class="handover">
            <strong>本日（12/8火）への引継ぎ：昨日は、161円の手前でドル買いが止まり、FOMCを前に持ち高が軽くされた一日だった。ドル円は160.34円、ユーロドルは1.0872ドル、ユーロ円は174.33円、ポンドドルは1.2999ドル、ドルスイスは0.8525フランで引けた。今日はまず12:30のRBAで豪ドルが動く。声明が来年の利上げに含みを残せば豪ドル円は106円台へ戻り、打ち止めをにじませれば105.20円を試す。夜は米貿易収支と10年債入札で米金利の向きが決まり、金利が下がればドル円は160.21円を割って160円ちょうどへ、上がれば160円台後半へ戻す。FOMCの結果が出るまで、161円より上の買いは控える。</strong>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、27:00は12/9水03:00、30:30は12/9水06:30）。冬時間のため米東部時間+14時間で換算。05:00〜06:45の項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標、「—」はイベント。</p>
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
