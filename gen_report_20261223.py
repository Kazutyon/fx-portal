# -*- coding: utf-8 -*-
"""FX日報 2026-12-23（水）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-23'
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

# 12/22の終値（07:03時点の確定値）
UJ = '161.68'
EU = '1.0700'

HERO_SUB = (f'昨日12/22（火）は米消費者信頼感指数が予想を大きく下回ったが、ドル売りは続かず、ドル円は161.37〜161.80円の狭い範囲で動いて{UJ}円で引けた。'
            '今日の山場は22:30の米PCE価格指数。同じ時刻に米GDP確報値とカナダGDPも重なる。')

SUMMARY_H3 = '弱い米指標でもドルは崩れず、答えは22:30の米PCE価格指数に持ち越された'

SUMMARY_P = ('昨日の米消費者信頼感指数は急低下したが、ドル売りは一時的だった。FRBの1月利上げを決めるのは消費者の心理より物価だと市場がみているためで、原油高が物価を押し上げることもドルを支えた。'
             '今日はその物価を測るPCE価格指数が出る。コアが予想より強ければ、1月の利上げがほぼ固まってドル買いになる。'
             'ただ利上げはすでに8割以上織り込まれており、上げ幅は限られる。予想より弱ければ、その織り込みがはがれてドル売りになり、こちらの方が値動きは大きくなる。'
             '円は、米国の半導体規制をめぐる株安が再び広がれば買われる。クリスマス前で取引が普段の半分ほどに減っているため、発表直後の値は飛びやすい。')

TOP_PAIR_H3 = 'GBP/JPY 🇬🇧🇯🇵'
TOP_PAIR_P = ('4時間足デイトレ適性は1位（12/22 10:42時点、スコア66・適）。ADX46.1と12ペアで最も強いトレンドで、方向は下降。5日ADRは116.1pipsで5年平均の80%。'
              '英中銀が12/17に利上げを見送ったうえ、昨日は第3四半期GDP確報値が前期比+0.6%へ下方修正され、ポンドを買う理由が減っている。日銀は12/18に利上げしており、政策の向きの差がポンド売り・円買いを支える。'
              '昨日は朝の206.77円から205.90円まで下げたが、欧州株高で206円台後半へ戻した。'
              '15分・30分足で207円手前の戻りが止まり、陰線が出てから売る。最初の目安は昨日の安値205.90円、その下は12/17の安値205.43円。'
              '207円の上で足が固まれば売らない。22:30の米指標の直前は新しく持たない。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow,#f1c40f)'
RISK_P = ('22:30に米PCE価格指数、米GDP確報値、耐久財受注、カナダGDPが重なる。参加者が少ない週の発表で、値が飛びやすい。'
          'ドル円の1週間物の予想変動率は4.08%付近と2020年2月以来の低さまで下がり、市場は値動きにほとんど備えていない。'
          '株式市場では、対中半導体の輸出規制を強める法案が米議会を通り、半導体株指数が4%を超えて下げた。VIXは17.35（+0.35）。'
          '中東ではタンカーへの攻撃が続き、イランが報復を宣言した。原油は84ドル台と12/3以来の高さ。'
          'トランプ大統領とイスラエルのアイゼンコット首相の初会談は12/23（水）07:00開始の予定で、結果は（要確認）。')

KEY_COUNT = '8件'
KEY_P = ('日銀 議事要旨(08:50)、米 PCE価格指数・個人所得・個人支出(22:30)、米 第3四半期GDP確報値(22:30)、米 新規失業保険申請件数(22:30・要確認)、米 耐久財受注(22:30)、加 GDP(22:30)、米 新築住宅販売件数(24:00)、米 週間原油在庫(24:30)。'
         'FRB高官の講演の予定はない。')

CAL = [
    ('06:30', '🇺🇸 米', 'API週間石油統計（要確認）', '低', '—', '—'),
    ('08:50', '🇯🇵 日', '日銀 金融政策決定会合議事要旨（10/29・30会合分）', '○', '—', '—'),
    ('10:10', '🇯🇵 日', '日銀 国債買い入れオペ（残存3-5年・5-10年・物価連動債）（要確認）', '低', '—', '—'),
    ('15:00', '🇯🇵 日', '工作機械受注（11月）前年比', '×', '—', '+46.2%'),
    ('16:00', '🇩🇪 独', '輸入物価指数（11月）前月比', '×', '-0.2%（-0.4%の見方あり・要確認）', '+1.8%'),
    ('16:00', '🇩🇪 独', '輸入物価指数（11月）前年比', '×', '+11.5%（要確認）', '+12.2%'),
    ('16:02', '🇨🇳 中', '対内直接投資（11月）年初来前年比（要確認）', '低', '—', '-2.4%'),
    ('18:00', '🇨🇭 ス', 'UBS景気期待指数（12月）（要確認）', '低', '—', '2.3'),
    ('20:00', '🇧🇷 ブ', 'FGV消費者物価指数 IPC-S（要確認）', '低', '—', '+0.76%'),
    ('20:00', '🇧🇷 ブ', 'FGV建設コスト（12月）（要確認）', '低', '—', '+0.3%'),
    ('21:00', '🇧🇷 ブ', '拡大消費者物価指数 IPCA-15（12月）前年比（要確認）', '低', '+5.00%', '+4.64%'),
    ('21:00', '🇺🇸 米', 'MBA住宅ローン申請指数 前週比', 'C', '—', '-0.9%'),
    ('22:30', '🇨🇦 加', 'GDP（10月）前月比', '○', '+0.2%', '-0.3%'),
    ('22:30', '🇨🇦 加', 'GDP（10月）前年比', '○', '+1.7%（+1.4%の見方あり・要確認）', '+1.3%'),
    ('22:30', '🇺🇸 米', '新規失業保険申請件数（発表日は12/24の情報もあり・要確認）', 'AA', '19.0万件', '18.1万件'),
    ('22:30', '🇺🇸 米', '個人所得（11月）前月比', 'S', '+0.3%', '+0.7%'),
    ('22:30', '🇺🇸 米', '個人支出（11月）前月比', 'S', '+0.3%', '+0.3%'),
    ('22:30', '🇺🇸 米', 'PCE価格指数（11月）前月比（要確認）', 'S', '0.0%', '+0.3%'),
    ('22:30', '🇺🇸 米', 'PCE価格指数（11月）前年比', 'S', '+3.7%', '+3.8%'),
    ('22:30', '🇺🇸 米', 'PCEコア価格指数（11月）前月比', 'S', '+0.2%', '+0.3%'),
    ('22:30', '🇺🇸 米', 'PCEコア価格指数（11月）前年比', 'S', '+3.3%', '+3.3%'),
    ('22:30', '🇺🇸 米', '第3四半期GDP・確報値（前期比年率）', 'AA', '+4.3%', '+4.3%'),
    ('22:30', '🇺🇸 米', '第3四半期 個人消費・確報値（前期比年率）', 'AA', '+4.1%（+4.0%の見方あり・要確認）', '+4.2%'),
    ('22:30', '🇺🇸 米', '第3四半期 GDPデフレーター・確報値', 'AA', '+1.9%', '+1.9%'),
    ('22:30', '🇺🇸 米', '第3四半期 コアPCEデフレーター・確報値', 'AA', '+2.5%', '+2.5%'),
    ('22:30', '🇺🇸 米', '耐久財受注（11月）前月比', 'A', '-0.7%（-0.5%の見方あり・要確認）', '+0.2%'),
    ('22:30', '🇺🇸 米', '耐久財受注 除輸送用機器（11月）前月比', 'A', '+0.5%（+0.4%の見方あり・要確認）', '+0.5%'),
    ('24:00', '🇺🇸 米', '新築住宅販売件数（11月）', 'A', '65.0万件（65.5万件の見方あり・要確認）', '70.1万件'),
    ('24:30', '🇺🇸 米', '週間原油在庫', 'BB', '-90万バレル（要確認）', '-207.4万バレル'),
    ('26:00', '🇺🇸 米', '週間天然ガス貯蔵量', 'B', '-1000億立方フィート（要確認）', '-550億立方フィート'),
    ('27:30', '🇨🇦 加', 'カナダ中銀 議事要旨（12/9会合分）（要確認）', '低', '—', '—'),
    ('未定', '🇺🇸 米', '住宅建築許可件数・確報値（11月）（要確認）', '低', '—', '119.1万件'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:00は12/24木00:00、27:30は12/24木03:30）。冬時間のため米東部時間+14時間で換算。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、今週（12/21〜12/25）のFRB高官の講演・証言の予定はない。')

POINTS_LIST = '''              <li>08:50 🇯🇵 日銀 議事要旨（10/29・30会合分）（○）</li>
              <li>22:30 🇺🇸 米 PCE価格指数・個人所得・個人支出（11月）コアPCE前月比 予想+0.2%・前回+0.3%、コアPCE前年比 予想+3.3%・前回+3.3%（S）</li>
              <li>22:30 🇺🇸 米 第3四半期GDP・確報値 予想+4.3%・前回+4.3%（AA）</li>
              <li>22:30 🇺🇸 米 新規失業保険申請件数 予想19.0万件・前回18.1万件（AA・発表日は要確認）</li>
              <li>22:30 🇺🇸 米 耐久財受注（11月）前月比 予想-0.7%（要確認）・前回+0.2%（A）</li>
              <li>22:30 🇨🇦 加 GDP（10月）前月比 予想+0.2%・前回-0.3%（○）</li>
              <li>24:00 🇺🇸 米 新築住宅販売件数（11月）予想65.0万件（要確認）・前回70.1万件（A）</li>
              <li>24:30 🇺🇸 米 週間原油在庫（BB）</li>'''

OTHER_POINTS = f'''              <li><strong>22:30の米PCE価格指数</strong>：FRBが最も重く見る物価指標で、今週最大の材料。1月の利上げは市場で約85%織り込まれている。コア前月比が+0.3%以上なら、利上げの見方が固まってドル買い。+0.1%以下なら織り込みがはがれてドル売り。予想どおりの+0.2%なら1月の見方は変わらず、値動きは短く終わる。同じ時刻に指標が重なるので、最初の足には乗らず、15分足が確定してから向きを判断する。</li>
              <li><strong>ドル円：161.37円と161.80円</strong>：昨日の値幅は43銭で、{UJ}円で引けた。上は昨日の高値161.80円、12/21の高値161.93円、12/17の高値162.26円。下は昨日の安値161.37円、その下は12/18の安値160.78円。162円台は介入への警戒で買いが細る。22:30までは範囲の中の動きなので手を出さない。</li>
              <li><strong>対中半導体の輸出規制法案</strong>：米議会の上下両院を通り、トランプ大統領の判断を待っている。署名すれば中国の対抗措置への不安から株が売られ、円が買われる。署名しなければ半導体株が買い戻され、円は売られる。発表の時刻は決まっていない。</li>
              <li><strong>中東と原油</strong>：原油高は米国の物価と金利を押し上げるので、ドルの支えになる。米国とイスラエルの首脳会談で対イランの軍事行動に話が進めば、原油高とドル買いが強まる。外交を優先する姿勢が出れば、原油が下げてドルの支えが一つ減る。</li>
              <li><strong>08:50の日銀議事要旨</strong>：10月会合の内容で、12/18に利上げを決めた後では古い材料になる。追加利上げをどこまで進めるかの議論が載っていれば円買いの理由になるが、本命は12/24（木）10:05の植田総裁の講演。</li>
              <li><strong>カナダドル</strong>：22:30のカナダGDPと米国の指標が同時に出るため、ドルカナダは向きが読みにくい。原油高はカナダドルの支えになる。</li>
              <li><strong>今週の残りの予定</strong>：12/24（木）は10:05に植田総裁の講演、米国株は12/25（金）03:00までの短縮取引、ドイツは休場。12/25（金）は08:30に東京都区部CPI（生鮮食品を除く前年比の予想+3.2%）、日本以外のほとんどの市場が休場。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：17.35（+0.35）。半導体株の下げで小幅に上がった。'
              '<strong>米国債利回り</strong>：10年債5.02%（ほぼ横ばい）、2年債4.85%（ほぼ横ばい）、30年債5.42%（+0.02）。消費者信頼感指数が弱くても金利は下がらなかった。20年債入札は最高落札利回り5.440%、応札倍率2.80倍（前回2.63倍）と順調だった。'
              '<strong>ドルインデックス（DXY）</strong>：12/23（水）04:00過ぎで106.12（-0.04）。'
              '<strong>金</strong>：NY金先物2月限は3,607.30ドル（-28.60）と続落。米金利の高止まりと半導体株の急落を受けて売られた。'
              '<strong>原油</strong>：WTI 2月限は84.34ドル（+2.67）と続伸。タンカーへの攻撃が相次ぎ、イランが要人殺害への報復を宣言したことで、供給への不安が強まった。'
              '<strong>株式</strong>：ダウ49,781.23ドル（-18.60）、ナスダック24,745.98（-271.30）、S&amp;P500 7,318.07（-31.09）。日経平均は61,013.60円（-425.16）、CME日経平均先物は60,930円。'
              '<br><br><strong>地合い：</strong> 売られたのは半導体株に偏り、ダウと欧州株は底堅い。市場全体がリスクを避ける動きにはなっていない。為替は参加者が少なく、22:30の指標まで方向が出にくい。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア66・適（1位）。ADX46.1、5日ADR 116.1pips（5年比80%）、4H方向は下降。英GDPの下方修正と英中銀の利上げ見送りがポンドの重し。207円手前で戻りが止まったら売り、目安は205.90円、その下は205.43円。株が買い戻されると円が売られて下げが止まる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア63・候補（2位）。ADX36.3、5日ADR 84.9pips（5年比78%）、4H方向は下降。豪中銀は議事要旨で、当面は引き締めを保つ必要があるとした。ECBは利上げの大部分を終えたとみられており、金利の差が豪ドル買いを支える。戻りの陰線で売る。株安が広がると豪ドルが売られるので、その日は見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア57・候補（3位）。ADX31.2、5日ADR 62.8pips（5年比73%）、4H方向は下降。昨日は1.2742ドルまで下げた後に1.2813ドルまで戻し、1.28ドル付近でもみ合った。PCEが強ければ1.28ドル台を保てず売り、弱ければ1.2813ドルを超えて下降の流れが崩れる。22:30の結果を見てから入る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア46・見送り（6位）。ADX27.4、5日ADR 68.3pips（5年比61%）、4H方向は上昇。値幅は昨日43銭まで縮んだ。22:30のPCEで161.37〜161.80円を抜け、15分足が範囲の外で確定するまでは手を出さない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/22 10:42 JST生成分のスコアを使用した。12/22の日中以降の値動きは反映されていない。'
             'EUR/GBP（4位）は5日ADRが34.6pipsと値幅が小さく、EUR/JPY（5位）は4H方向がレンジのため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-22 火'

REVIEW_LEAD = ('ドル円は朝に161.80円の高値を付けた後、日経平均の下げとともに円が買われ、ロンドンの序盤に161.37円まで下げた。'
               '欧州株が堅調に始まると買い戻され、161円台半ばに戻した。'
               f'NYでは弱い米指標にも反応が続かず、狭い範囲でもみ合ったまま{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】米消費者信頼感が急低下、それでもドルはなぜ崩れなかったのか（ユーロドル 高値1.0720ドル・安値1.0675ドル）',
     '12月の米消費者信頼感指数は92.2と、予想の101.8を大きく下回った。生活費の高さと、職を得にくくなったという回答の増加が心理を冷やした。'
     '発表直後はドルが売られたが、すぐに止まった。'
     '市場が知りたいのはFRBが1月も利上げするかどうかで、それを左右するのは翌日に出るPCE価格指数だからである。'
     '原油高で物価が下がりにくくなるとの見方も、米国の金利とドルを支えた。'
     'クリスマス前で取引量が普段の半分ほどに減り、新しく持ち高を作る参加者が少なかったことも、値動きを小さくした。ユーロドルは1.07ドルちょうどと、前日と同じ水準で引けた。'),
    ('【トピック2】半導体の規制強化で株安・円買い、ロンドンで巻き戻し（ポンド円 安値205.90円）',
     '米議会が、中国向けの先端半導体の輸出規制を強める法案を可決した。'
     '東京ではこれをきっかけに半導体株が売られ、日経平均は午後に下げ幅を広げた。株を避けて円に戻す動きが出て、ドル円もユーロ円も下げた。'
     'ポンド円は、英国の第3四半期GDP確報値が下方修正されたことも重なり、下げが大きくなった。'
     'ただ売りは半導体に偏り、欧州株は上昇して始まったため、円買いはロンドンで巻き戻された。'
     'NYでも半導体株は大きく下げたが、ダウはほぼ横ばいで、円買いは再燃しなかった。トランプ大統領が署名するかどうかは決まっておらず、この材料はまだ終わっていない。'),
]

HANDOVER = ('本日（12/23水）への引継ぎ：昨日は、弱い指標でもドルが売られず、株安でも円買いが続かない一日だった。'
            f'ドル円は{UJ}円で引けた。どちらに動くかは22:30の米PCE価格指数で決まる。それまでは範囲の中の動きを追わない。')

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
