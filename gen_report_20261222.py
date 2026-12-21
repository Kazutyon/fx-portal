# -*- coding: utf-8 -*-
"""FX日報 2026-12-22（火）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-22'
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

# 12/21の終値（07:15時点の確定値）
UJ = '161.63'
EU = '1.0700'

HERO_SUB = (f'昨日12/21（月）はクリスマス週で取引が薄く、ドル円は161.42〜161.93円の狭い範囲で動き、{UJ}円で引けた。'
            '今日の山場は12/23（水）00:00の米消費者信頼感指数。その前に09:30の豪RBA議事要旨、16:00の英GDP確報値がある。')

SUMMARY_H3 = 'ドルの上げは持ち高の手じまいで一服。それでも米金利の上昇と介入警戒に挟まれ、ドル円は161円台から動けない'

SUMMARY_P = ('昨日は大きな材料がなく、年末を前に、これまで積み上げたドル買いを手じまう動きがユーロを押し上げた。'
             'ただFRBが利上げを続けるとの見方は崩れておらず、米国の10年債利回りは5%台に戻った。だからドルは売られても深くは下げない。'
             '円は、日銀が次の利上げを急がない姿勢を見せたため買われにくく、一方で162円に近づくと介入が警戒されて売られにくい。'
             '今日この均衡を動かす材料は、12/23（水）00:00の米消費者信頼感指数。予想より強ければ1月の連続利上げの見方が固まってドル買い、弱ければ手じまいのドル売りが続く。'
             '同じ12/23（水）の22:30に米PCE価格指数を控えており、結果に反応しても値動きは続きにくい。')

TOP_PAIR_H3 = 'GBP/USD 🇬🇧🇺🇸'
TOP_PAIR_P = ('4時間足デイトレ適性は2位（12/21 07:38時点、スコア65・適）。ADX38.1とトレンドは強く、方向は下降。5日ADRは68.1pipsで5年平均の80%。'
              '英中銀が12/17に予想外の据え置きを決め、追加利上げへの期待が後退したことがポンドの重しになっている。FRBは利上げを続ける見方が強く、政策の差がドル買い・ポンド売りを支える。'
              '昨日はドルの手じまい売りで1.28ドル台に乗せたが定着せず、1.27ドル台後半に押し戻された。'
              '今日は16:00に英第3四半期GDP確報値が出る。15分・30分足で1.28ドル台前半への戻りが止まり、陰線が出てから売る。'
              '1.28ドル台で足が固まる間は、ドルの手じまいが続いているので売らない。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('VIXは16.98（-0.41）と3日続けて下がり、ダウは4日続伸した。株式市場の不安は和らいでいる。'
          '一方で中東の緊張は続く。親イラン武装組織フーシ派がサウジアラビアの主要港を攻撃し、原油は81ドル台に上げた。'
          '12/22（火）にはイスラエルのアイゼンコット新首相が訪米してトランプ大統領と会談する予定で、大統領は会談の後にイランへの対応を判断すると述べている（日本時間の会談時刻は要確認）。'
          'ドル円の1週間物の予想変動率は4.4%付近と2021年12月以来の低さまで下がった。市場が値動きに備えていない分、突然の発言や介入が出たときの振れは大きくなる。')

KEY_COUNT = '6件'
KEY_P = ('豪 RBA議事要旨(09:30)、日銀 基調的なインフレ率の指標(14:00)、英 第3四半期GDP確報値・経常収支(16:00)、米 消費者信頼感指数(24:00)、米 リッチモンド連銀製造業指数(24:00)、米 20年債入札(27:00・要確認)。'
         'FRB高官の講演の予定はない。')

CAL = [
    ('09:30', '🇦🇺 豪', 'RBA議事要旨（12/7・8会合分）', '◎', '—', '—'),
    ('14:00', '🇯🇵 日', '日銀 基調的なインフレ率を捕捉するための指標（11月）前年比', '低', '—', '+2.3%（要確認）'),
    ('14:00', '🇪🇺 欧', '新車販売台数（11月）前年比（要確認）', '低', '—', '+2.6%'),
    ('16:00', '🇬🇧 英', '第3四半期GDP・確報値（前期比）', '○', '+0.7%', '+0.7%'),
    ('16:00', '🇬🇧 英', '第3四半期GDP・確報値（前年比）', '○', '+1.9%（要確認）', '+1.9%'),
    ('16:00', '🇬🇧 英', '第3四半期経常収支', '○', '-185億ポンド（-201億ポンドの見方あり・要確認）', '-199億ポンド'),
    ('16:00', '🇬🇧 英', '公共部門純借入額（11月）（要確認）', '低', '109億ポンド', '170億ポンド'),
    ('16:00', '🇬🇧 英', '第3四半期企業投資・確報値（前期比）（要確認）', '低', '+0.4%', '+0.4%'),
    ('16:02', '🇨🇳 中', '対内直接投資（11月）年初来前年比（時刻は要確認）', '低', '—', '-2.4%'),
    ('20:00', '🇧🇷 ブ', 'FGV消費者信頼感指数（12月）（要確認）', '低', '—', '83.5'),
    ('22:15', '🇺🇸 米', 'ADP週次雇用者数（要確認）', '低', '—', '+1,300人'),
    ('22:30', '🇨🇦 加', '新築住宅価格指数（11月）前月比（要確認）', '低', '-0.1%', '-0.2%'),
    ('23:00', '🇨🇳 中', 'CB景気先行指数（11月）前月比（要確認）', '低', '—', '-0.3%'),
    ('24:00', '🇺🇸 米', '消費者信頼感指数（12月）', 'AA', '101.8（101.5〜101.6の見方あり・要確認）', '103.3'),
    ('24:00', '🇺🇸 米', 'リッチモンド連銀製造業指数（12月）', 'C', '+4', '+3'),
    ('27:00', '🇺🇸 米', '20年債入札（130億ドル）（要確認）', 'AA', '—', '—'),
    ('未定', '🇺🇸 米', 'トランプ大統領・アイゼンコット・イスラエル新首相 会談（時刻は要確認）', '—', '要人発言', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:00は12/23水00:00、27:00は12/23水03:00）。冬時間のため米東部時間+14時間で換算。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、今週（12/21〜12/25）のFRB高官の講演・証言の予定はない。')

POINTS_LIST = '''              <li>09:30 🇦🇺 豪 RBA議事要旨（12/7・8会合分）（◎）</li>
              <li>14:00 🇯🇵 日銀 基調的なインフレ率を捕捉するための指標（11月）</li>
              <li>16:00 🇬🇧 英 第3四半期GDP・確報値 前期比 予想+0.7%・前回+0.7%、同時刻に経常収支（○）</li>
              <li>24:00 🇺🇸 米 消費者信頼感指数（12月）予想101.8（要確認）・前回103.3（AA）</li>
              <li>24:00 🇺🇸 米 リッチモンド連銀製造業指数（12月）予想+4・前回+3（C）</li>
              <li>27:00 🇺🇸 米 20年債入札 130億ドル（AA・要確認）</li>'''

OTHER_POINTS = f'''              <li><strong>ドル円：161.42円と161.93円</strong>：昨日の値幅は51銭にとどまり、{UJ}円で引けた。上は昨日の高値161.93円と節目の162.00円、その上は12/17の高値162.26円。下は昨日の安値161.42円、その下は12/18の安値160.78円が目安。161.90円と162.00円を超えた所には損切りの買い注文が並び、抜けると値が走る。ただ162円台は介入への警戒で売りも出やすい。範囲の中では手を出さず、15分・30分足で抜けた後の足の形を確かめてから動く。</li>
              <li><strong>12/23（水）00:00の米消費者信頼感指数</strong>：予想は101.8（要確認）と前回の103.3から低下。先週末のミシガン大学の指数は予想を上回って改善しており、こちらも強ければドル買いになる。昨日のシカゴ連銀全米活動指数は-0.15と1年ぶりの低さで、消費者心理まで弱ければ、手じまいのドル売りに理由が加わる。1月の利上げは市場で約83%織り込まれている。</li>
              <li><strong>09:30の豪RBA議事要旨</strong>：RBAは12/8に4.85%で据え置き、一定期間の引き締めが適切だとした。議事要旨で利上げを検討した跡が見えれば豪ドル買い、据え置きに異論がなければ豪ドルは伸び悩む。豪ドル円は株高を背景に104.90円付近まで戻している。</li>
              <li><strong>16:00の英GDP確報値</strong>：前期比+0.7%と前回から変わらない予想。下方に修正されれば、英中銀の2月の利上げ観測が弱まりポンド売りになる。ポンドはユーロに対しても売られており、昨日は英国の小売関連の調査の弱さも重しになった。</li>
              <li><strong>米長期金利と27:00の20年債入札</strong>：10年債利回りは5.01%と、12/9以来の5%台に戻った。入札の需要が弱ければ利回りがさらに上がってドルを支え、強ければドルの重しになる（入札時刻は要確認）。</li>
              <li><strong>今週の残りの予定</strong>：12/23（水）は08:50に日銀の議事要旨（10月分）、22:30に米PCE価格指数・米第3四半期GDP確報値・カナダGDP。コアPCEは前月比+0.2%（前回+0.3%）の予想で、今週最大の材料になる。12/24（木）は植田総裁の講演（10:05・要確認）、米国株は27:00までの短縮取引、ドイツは休場。12/25（金）は08:30に東京都区部CPI、日本以外のほとんどの市場が休場。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：16.98（-0.41）。3日続けて下がった。'
              '<strong>米国債利回り</strong>：10年債5.01%（+0.04）、2年債4.86%（+0.05）、30年債5.40%（+0.04）。主要な指標がないなか、株高で債券が売られ、10年債は12/9以来の5%台に戻った。'
              '<strong>ドルインデックス（DXY）</strong>：12/22（火）04:00過ぎで106.15（-0.14）。持ち高の手じまいでドルがやや売られた。'
              '<strong>金</strong>：NY金先物2月限は3,635.90ドル（-42.00）と続落。クリスマス前の手じまい売りと米金利の上昇が重しになった。'
              '<strong>原油</strong>：WTI 2月限は81.67ドル（+0.98）と上昇。フーシ派のサウジ主要港への攻撃や、ホルムズ海峡付近での船舶の被害で供給への不安が強まった。'
              '<strong>株式</strong>：ダウ49,799.83ドル（+225.20）、ナスダック25,017.29（+129.11）、S&amp;P500 7,349.16（+47.83）。日経平均は61,438.76円（+956.41）、CME日経平均先物は61,645円。'
              '<br><br><strong>地合い：</strong> 株高でリスクを取る動きは続いているが、為替の反応は鈍い。参加者が少なく、持ち高の調整が値動きの中心になっている。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア65・適（2位）。ADX38.1、5日ADR 68.1pips（5年比80%）、4H方向は下降。英中銀の据え置きで追加利上げへの期待が後退し、FRBとの政策の差がドル買いを支える。昨日は1.28ドル台に定着できなかった。戻りの陰線を待って売る。16:00の英GDP確報値の前後は値が飛ぶ。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア66・適（1位）。ADX48.8と12ペアで最も強いトレンド、5日ADR 115.4pips（5年比80%）、4H方向は下降。昨日は207.00円ちょうどで上げ止まり、206.46円で引けた。207円付近で戻りが止まったら売り、下は12/17の安値205.43円が目安。株高の円売りが強まる間は下げが止まりやすい。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア61・候補（3位）。ADX23.8、5日ADR 63.4pips（5年比93%）、4H方向は下降。昨日は手じまいの買い戻しで1.0718ドルまで上げ、{EU}ドルで引けた。上は12/18の高値1.0746ドル、下は同日の安値1.0664ドルが目安。戻りの途中なので、1.07ドル台前半で上げ止まってから売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り（9位）。ADX31.8、5日ADR 71.8pips（5年比64%）、4H方向はレンジ。昨日は161.42〜161.93円で膠着した。介入への警戒と薄商いで、範囲を抜けるまでは手を出さない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/21 07:38 JST生成分のスコアを使用した。12/21の値動きは反映されていない。'
             'EUR/AUD（4位）は4H方向がレンジ、EUR/JPY（5位）はポンド円と動きが重なるため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-21 月'

REVIEW_LEAD = ('ドル円は朝に161円半ばまで下げたが、日経平均が大きく上げると円が売られ、午後に161.93円の高値を付けた。'
               '162円を前に買いは続かず、ロンドンでは円の買い戻しとドル売りが重なって161.42円まで下げた。'
               f'NYでは米長期金利の上昇に支えられて下げ止まり、161円台後半でもみ合ったまま{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】クリスマス前の手じまいでドル売り、ユーロが買い戻された（ユーロドル 高値1.0718ドル）',
     '先週までの市場は、FRBの利上げが続くとみてドルを買い、ユーロを売ってきた。'
     '主要な中銀の会合が終わり、欧米の参加者が休暇に入り始めたことで、その持ち高をいったん利益に換える動きが出た。'
     '先週末の安値の手前でユーロドルが下げ止まると買い戻しが強まり、12月のユーロ圏消費者信頼感指数が予想を上回って8月以来の高さになったことも支えになった。'
     '米国ではシカゴ連銀全米活動指数が1年ぶりの低さに落ち込み、ドルの重しになった。'
     'ただ米国の10年債利回りが5%台に戻るとドル売りは一巡し、ユーロドルは1.07ドルちょうど付近へ押し戻された。手じまいが中心の動きで、ドル高の流れを変える材料が出たわけではない。'),
    ('【トピック2】ドル円はなぜ161円台で動けないのか（ドル円 高値161.93円・安値161.42円）',
     '下値を支えているのは金利の差である。FRBは1月も続けて利上げするとの見方が強く、日銀は先週の利上げの後も次の時期を示していない。'
     '上値を抑えているのは介入への警戒で、162円に近づくたびに買いが細る。'
     '株高で円を売る動きはあっても、休暇で参加者が減り、どちらの壁も抜ける勢いがない。'
     '値動きへの備えを示すオプションの予想変動率は、2021年12月以来の低さまで下がった。7月に4%台まで下がった直後には、政府・日銀の円買い介入が入っている。静かな相場が安全を意味するわけではない。'),
]

HANDOVER = ('本日（12/22火）への引継ぎ：昨日は、ドルの手じまい売りが出ても米金利の上昇が下値を支え、方向が出なかった一日だった。'
            f'ドル円は{UJ}円で引けた。今日の米消費者信頼感指数が、手じまいを続けさせるか、ドル買いに戻すかを決める。')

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
              <li>なし。主要市場はすべて通常取引。</li>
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
