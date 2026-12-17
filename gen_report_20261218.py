# -*- coding: utf-8 -*-
"""FX日報 2026-12-18（金）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-18'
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

HERO_SUB = ('12/17（木）は英中銀が予想外の据え置き、ECBは予想どおり利上げと対応が割れた。'
            'ドル円は日銀を前にした円買い戻しで161.05円まで急落後、161円半ばに戻した。今日は12/18（金）正午前後の日銀と15:30の植田総裁会見が山場。')

SUMMARY_H3 = '日銀の利上げは織り込み済み。植田総裁が来年の追加利上げに前向きなら円買い、慎重なら円売りが戻る'

SUMMARY_P = ('日銀は12/18（金）正午前後に政策金利を1.25%から1.50%へ引き上げる見込みで、市場はほぼ完全に織り込んでいる。'
             '焦点は15:30の植田総裁会見で、来年以降どこまで金利を上げるかの道筋に踏み込むかどうかになる。'
             '12/17（木）のドル円急落は、日銀を前に投機筋が積み上げた円の売り持ちを減らした動きとみられ、介入やレートチェックの情報は出ていない。'
             '一方、FRBは来年も利上げを続ける姿勢を崩しておらず、米長期金利は4.98%台まで上がってドルを支えている。'
             'このため、植田総裁が利上げ後も金融環境は緩和的と述べて早めの追加利上げをにおわせれば円買いが強まり、161.05円を割り込む。'
             '反対に、追加利上げの時期について慎重な言葉が続けば、円の売り持ちが再び積み上がり、162円台を試す。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('4時間足デイトレ適性は10位・見送り（12/17 09:58時点、スコア48、ADX31.6、方向は上昇）。5日ADRは63.5pipsで5年平均の57%と値幅は小さい。'
              'ただ12/17（木）は日銀を前にした円買い戻しで、162.26円から161.05円まで1円超下げ、161円半ばで引けた。'
              '前回7月末に介入が入った164円付近が近く、上値では介入への警戒が強い。'
              '正午前後の結果発表から15:30の会見終了までは持ち高を取らない。会見後の最初の30分足が161.05円を割って引ければ、15分足の戻りで陰線を待って売る。'
              '162円台を回復して引ければ、15分足の押し目で陽線を確かめて買うが、162.26円の手前では利益を確定する。週末で持ち越しは避ける。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow,#f1c40f)'
RISK_P = ('12/18（金）は日銀の結果（正午前後）と植田総裁会見（15:30）が続き、ドル円は介入の警戒水準に近い161〜162円台にある。'
          '12/17（木）は英中銀が予想外に据え置き、ECBは利上げと、中銀会合の結果で通貨が大きく振れた。'
          '原油はホルムズ海峡付近でのタンカー攻撃が続いてWTIが80.91ドルまで上がり、米長期金利を押し上げている。'
          '米国株はナスダックが4%超上げるなど急反発し、投資家の不安は和らいだ。週末を前に、持ち高を手じまう動きで値が飛びやすい。')

KEY_COUNT = '9件'
KEY_P = ('日本 全国CPI(08:30)、日銀 政策金利発表(正午前後)、植田日銀総裁 会見(15:30)、英 小売売上高(16:00)、加 小売売上高(22:30)、米 第3四半期経常収支(22:30)、米 景気先行指数・ミシガン大学消費者信頼感指数確報値(24:00)、ボウマンFRB副議長 パネル討論(25:00)。'
         '山場は正午前後の日銀と15:30の会見。06:45のNZ貿易収支は-13.41億NZドルと前回から赤字が縮んだ。')

KEY_EVENTS_ITEMS = [
    '08:30 🇯🇵 日本 全国消費者物価指数（11月）',
    '正午前後 🇯🇵 日銀 政策金利発表・声明',
    '15:30 🇯🇵 植田日銀総裁 記者会見',
    '16:00 🇬🇧 英 小売売上高（11月）',
    '22:30 🇨🇦 加 小売売上高（10月）',
    '22:30 🇺🇸 米 第3四半期経常収支',
    '24:00 🇺🇸 米 景気先行指数（11月）',
    '24:00 🇺🇸 米 ミシガン大学消費者信頼感指数・確報値（12月）',
    '25:00 🇺🇸 ボウマンFRB副議長 パネル討論（金融規制・監督）',
]

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('06:00', '🇳🇿 NZ', 'ANZ消費者信頼感指数（12月）（要確認）', '×', '—', '100.2'),
    ('06:45', '🇳🇿 NZ', '貿易収支（11月）', '○', '結果 -13.41億NZドル（予想-16.3億NZドル・要確認）', '-28.4億NZドル（-27.72億NZドルから修正）'),
    ('06:45', '🇳🇿 NZ', '食品価格指数（11月）前月比（要確認）', '低', '—', '-0.4%'),
    ('08:30', '🇯🇵 日', '全国消費者物価指数（11月）前年比', '◎', '+2.5%（+2.6%の見方あり・要確認）', '+2.3%'),
    ('08:30', '🇯🇵 日', '全国消費者物価指数・生鮮食品除く（11月）前年比', '◎', '+2.6%', '+2.2%'),
    ('09:00', '🇳🇿 NZ', 'ANZ企業信頼感（12月）', '○', '—', '57.0'),
    ('09:01', '🇬🇧 英', 'GfK消費者信頼感調査（12月）', '×', '-21', '-22'),
    ('正午前後', '🇯🇵 日', '日銀 政策金利発表・声明（時刻未定）', '◎', '1.50%（25bp利上げ）', '1.25%'),
    ('15:30', '🇯🇵 日', '植田日銀総裁 記者会見', '◎', '要人発言', '—'),
    ('16:00', '🇬🇧 英', '小売売上高（11月）前月比', '◎', '-0.3%', '+0.7%'),
    ('16:00', '🇬🇧 英', '小売売上高（11月）前年比（要確認）', '◎', '+2.4%', '+2.3%'),
    ('16:00', '🇬🇧 英', '小売売上高・自動車燃料除く（11月）前月比（要確認）', '◎', '-0.5%', '+0.9%'),
    ('16:00', '🇬🇧 英', '小売売上高・自動車燃料除く（11月）前年比（要確認）', '◎', '+2.6%', '+2.5%'),
    ('16:00', '🇩🇪 独', 'GfK消費者信頼感調査（1月）', '×', '-29.8（-29.7の見方あり・要確認）', '-30.2'),
    ('16:00', '🇩🇪 独', '生産者物価指数（11月）前月比', '×', '-0.1%', '+1.4%'),
    ('16:00', '🇩🇪 独', '生産者物価指数（11月）前年比（要確認）', '×', '+8.1%', '+8.1%'),
    ('16:45', '🇫🇷 仏', '生産者物価指数（11月）（要確認）', '△', '—', '前月比+1.3%・前年比+8.2%'),
    ('18:00', '🇪🇺 欧', '経常収支（10月）（要確認）', '低', '102億ユーロ', '125億ユーロ'),
    ('19:30', '🇷🇺 露', 'ロシア中銀 政策金利発表（要確認）', '低', '—', '14.00%'),
    ('20:00', '🇬🇧 英', 'CBI製造業受注指数（12月）', '×', '-13', '-12'),
    ('20:15', '🇪🇺 欧', 'EU首脳会議（2日目）（要確認）', '低', '—', '—'),
    ('20:30', '🇮🇳 印', '外貨準備高（先週）（要確認）', '低', '—', '—'),
    ('20:30', '🇧🇷 ブ', '経常収支（11月）（要確認）', '低', '—', '-39.66億ドル'),
    ('20:30', '🇧🇷 ブ', '海外直接投資（11月）（要確認）', '低', '—', '90.86億ドル'),
    ('22:30', '🇨🇦 加', '小売売上高（10月）前月比', '◎', '-1.5%（-1.4%の見方あり・要確認）', '+0.8%'),
    ('22:30', '🇨🇦 加', '小売売上高・自動車除く（10月）前月比', '◎', '-1.1%', '+1.0%'),
    ('22:30', '🇺🇸 米', '第3四半期経常収支', 'BB', '-3350億ドル（-3280億ドルの見方あり・要確認）', '-2460億ドル'),
    ('23:00', '🇧🇪 ベ', 'ベルギー中銀 企業景況感（12月）（要確認）', '低', '-14.1', '-14.7'),
    ('24:00', '🇺🇸 米', '景気先行指数（11月）前月比', 'A', '-0.1%', '-0.3%'),
    ('24:00', '🇺🇸 米', 'ミシガン大学消費者信頼感指数・確報値（12月）', 'A', '55.8', '55.7'),
    ('24:00', '🇺🇸 米', 'ミシガン大学 1年先期待インフレ率・確報値（12月）（要確認）', 'A', '—', '3.5%'),
    ('25:00', '🇺🇸 米', 'ボウマンFRB副議長 パネル討論（議題は金融規制・監督）', 'AA', '要人発言', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:00は12/19土00:00、25:00は12/19土01:00）。日銀の発表時刻は会合の終了しだいで、正午前後を目安とした。'
            '冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            'ボウマン副議長の25:00の予定は、FRBの公式予定表で金融規制・監督をテーマとするパネル討論と確認したため、金融政策の材料には含めていない。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。')

POINTS_LIST = '''              <li>08:30 🇯🇵 日本 全国消費者物価指数（11月）生鮮食品除く 予想+2.6%・前回+2.2%、総合 予想+2.5%前後・前回+2.3%（◎）</li>
              <li>正午前後 🇯🇵 日銀 政策金利発表 予想1.50%（25bp利上げ）・現行1.25%（◎）</li>
              <li>15:30 🇯🇵 植田日銀総裁 記者会見（◎）</li>
              <li>16:00 🇬🇧 英 小売売上高（11月）前月比 予想-0.3%・前回+0.7%（◎）</li>
              <li>22:30 🇨🇦 加 小売売上高（10月）前月比 予想-1.5%前後・前回+0.8%（◎）</li>
              <li>22:30 🇺🇸 米 第3四半期経常収支 予想-3350億ドル前後・前回-2460億ドル（BB）</li>
              <li>24:00 🇺🇸 米 景気先行指数（11月）予想-0.1%、ミシガン大学消費者信頼感指数・確報値（12月）予想55.8（A）</li>
              <li>25:00 🇺🇸 ボウマンFRB副議長 パネル討論（議題は金融規制・監督、AA）</li>'''

OTHER_POINTS = '''              <li><strong>日銀：利上げは織り込み済み、焦点は来年の道筋</strong>：1.25%から1.50%への利上げはほぼ確実視されている。市場が見ているのは、植田総裁が中立金利に向けた来年以降の利上げの進め方をどう語るかになる。原油高と円安で輸入物価が上がっており、総裁が物価の上振れに警戒を強めれば円買いが進む。一方、週末を前にドル円を急落させるような強いメッセージは出さないとの見方も多い。投機筋の円の売り越しは12/14時点で2万8621枚と、12/8時点の4倍超に膨らんでおり、慎重な言葉が出れば円の売り持ちは再び増える。</li>
              <li><strong>ドル円：161.05円と162.26円が目先の上下の節目</strong>：12/17（木）は東京朝の162.26円を高値に、ロンドン時間に日銀を前にした円の買い戻しで161.05円まで急落した。介入やレートチェックの情報は出ておらず、持ち高の調整とみられている。その後は米長期金利の上昇と米国株の急反発で161.6円台まで戻した。前回7月末に日米が介入した164円付近に近づくほど、当局の発言への警戒が強まる。</li>
              <li><strong>ポンド：英中銀は据え置きでも2月の利上げを残す</strong>：英中銀は12/17（木）に政策金利を4.00%で据え置いた。投票は据え置き5、利上げ4と割れた。ベイリー総裁はエネルギー価格の下落と弱い経済指標を重く見て据え置きに回ったが、利上げの再開を予想すると述べた。ポンドドルは1.2715ドルまで下げた後、発表前の1.27ドル台後半に戻した。16:00の小売売上高は前月比-0.3%と減少の予想で、予想より弱ければ2月の利上げ観測が後退してポンド売りが進む。</li>
              <li><strong>ユーロ：ECBは物価見通しを上げ、3月の追加利上げを織り込む</strong>：ECBは12/17（木）に預金金利を2.50%から2.75%へ引き上げた。エネルギー価格の上昇が長引いているとして、2026〜2028年のインフレ見通しを引き上げた。連続利上げは約束しなかったが、短期金融市場は3月の追加利上げをほぼ織り込んでいる。ラガルド総裁は2月に退任する予定で、次の利上げは新総裁のもとで判断される。ユーロドルは1.07ドル台前半を回復したが、下げトレンドの中の戻りにとどまっている。</li>
              <li><strong>米国：雇用は強く、住宅と製造業は弱い</strong>：12/17（木）の新規失業保険申請件数は18.1万件と予想の19.5万件を下回り、1969年以来の低水準となった（要確認）。一方、12月のフィラデルフィア連銀製造業景況指数は2.3と予想の12.0を大きく下回り、11月の住宅着工件数・建設許可件数はいずれも119.1万件と大きく落ち込んだ。FRBは雇用の強さとインフレを重く見て来年も利上げを続ける姿勢で、ドルの下支えになっている。12/18（金）の米指標は小粒で、ボウマン副議長の25:00の予定は金融規制・監督の討論のため、金利の材料には含めない。</li>'''

MARKET_ENV = ('<strong>米国債利回り</strong>：2年債4.813%（+0.104）、10年債4.987%（+0.084）、30年債5.373%（+0.064）。原油高と米国株の買い戻しで米国債が売られた。英中銀が2月の利上げに含みを残し、ECBの3月利上げ観測が強まったことも米金利を押し上げた。'
              '<strong>欧州・日本の国債</strong>：英10年債5.046%（+0.068）、独10年債3.195%（+0.087）、日本10年債2.662%（+0.105）とそろって上昇。'
              '<strong>原油</strong>：WTI（2月限）は80.91ドル（+2.97ドル）と続伸。ホルムズ海峡付近でタンカーへの攻撃が続き、供給がひっ迫するとの懸念が残っている。攻撃を受けるリスクから輸送コストも高止まりしている。'
              '<strong>株式</strong>：ダウ48,973.79（+1,057.37）、S&amp;P500 7,196.60（+222.52）、ナスダック24,420.18（+971.68、+4.14%）と急伸。前日の切り返しを受けてIT・ハイテク株の買い戻しが加速した。欧州株も英FT100が+0.95%、独DAXが+1.42%とそろって上げた。金は3,734.60ドル（+95.80ドル）と反発。'
              '<br><br><strong>政策金利（本日は前日値を引き継ぎ、12/17の英欧の決定を反映）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.75％（12/17に0.25ポイント利上げ）、BOE 4.00％（12/17に据え置き）、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '12/17（木）にメキシコ中銀は6.25%で据え置いた。次回会合は日銀 12/18（金）、FRB・BOC 2027年1月、英中銀 2027年2月。'
              '<br><br><strong>来週の予定：</strong> 12/24（木）はクリスマスイブで欧州の一部市場が休場、12/25（金）はクリスマスで主要市場が休場となる。年末に向けて市場参加者が減り、値が飛びやすくなる。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア76・適（5位）。ADX46.0、5日ADR 82.3pips（5年比96%）、4H方向は下降。英中銀の予想外の据え置きで1.2715ドルまで下げた後、2月の利上げに含みが残り1.27ドル台後半に戻した。16:00の小売売上高が予想より弱ければ、15分・30分足の戻りで陰線を待って売る。1.2794ドルを上抜けて30分足が引ければ売りは見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア82・最適（2位）。ADX31.6、5日ADR 75.9pips（5年比114%）、4H方向は上昇。FRBの利上げ継続観測と米長期金利の上昇でドルが支えられる一方、WTIの80ドル台への上昇はカナダドルの支え。22:30の小売売上高は大幅な減少の予想で、予想より弱ければ15分・30分足の押し目で陽線を確かめて買う。原油が急伸する場面では買いを控える。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア81・最適（3位）。ADX30.8、5日ADR 75.7pips（5年比111%）、4H方向は下降。ECBが物価見通しを上げ、3月の追加利上げが織り込まれたことで1.0724ドルまで戻した。4時間足の下降の流れは崩れておらず、1.0724ドルの手前で15分足の陰線が出れば戻り売り、1.0724ドルを上抜けて30分足が引ければ売りは見送る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-c">C</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア48・見送り（10位）。ADX31.6、5日ADR 63.5pips（5年比57%）、4H方向は上昇。日銀と植田総裁会見で方向が決まる。15:30の会見が終わるまでは入らず、会見後の30分足が161.05円を割るか162円台を回復するかを確かめてから、15分足の戻り・押し目で入る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/17 09:58 JST生成分のスコアを使用した。12/17の英欧中銀会合後の値動きは反映されていない。'
             'USD/CHF（1位・最適）はドル主導の動きが他のドルストレートと重なるため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-17 木'

REVIEW_LEAD = ('ドル円は東京朝に162.26円まで上げたが、介入への警戒で上値は重く、162円台前半でもみ合った。'
               'ロンドンでは英欧中銀の発表を前にドル売りの調整が入り、ユーロドルは1.07ドル台に乗せた。'
               '21:00の英中銀は予想外の据え置き、22:15のECBは予想どおりの利上げと結果が割れ、ポンドが売られユーロが買われた。'
               '同じころ、日銀を前にした円の買い戻しでドル円は161.05円まで急落したが、NYでは米長期金利の上昇と株高で買い戻され、161円半ばで引けた。')

TOPICS = [
    ('【トピック1】英中銀は予想外の据え置き、ECBは利上げと物価見通しの引き上げ（ポンドドル 安値1.2715ドル・ユーロドル 高値1.0724ドル）',
     '英中銀は12/17（木）、0.25ポイントの利上げが有力とされていた中で、政策金利を4.00%に据え置いた。投票は据え置き5、利上げ4の僅差だった。'
     '前日の英CPIを含め、物価と景気の指標が予想を下回り続けたため、ベイリー総裁はエネルギー価格の下落と弱いデータを重く見た。発表直後にポンドは売られたが、総裁が利上げの再開を予想すると述べ、2月の利上げに含みを残したことで、ポンドドルは発表前の水準に戻した。'
     '一方のECBは予想どおり預金金利を2.75%へ引き上げた。中東の紛争でエネルギー価格の上昇が長引き、短期的にはインフレ圧力が強まるとして、2026〜2028年のインフレ見通しを引き上げた。'
     '連続利上げは約束しなかったが、市場は3月の追加利上げをほぼ織り込み、ユーロは買われた。英中銀とECBの姿勢の差から、ユーロポンドは0.8410台まで上げた。'),
    ('【トピック2】ドル円は日銀を前に円の買い戻しで急落、米金利の上昇で161円半ばに戻す（ドル円 安値161.05円）',
     'ロンドン昼からNY朝にかけて円買いが急に強まり、ドル円は161円台後半から161.05円まで下げた。介入やレートチェックの情報はなく、日銀を前にファンドが円の売り持ちをまとめて減らしたとみられている。'
     '投機筋は直前まで円の売り持ちを増やしており、その巻き戻しが値幅を広げた。'
     'その後、米国の指標は住宅と製造業が大きく悪化したものの、新規失業保険申請件数が18.1万件と予想を下回り、FRBの利上げ継続の見方は崩れなかった。'
     '原油高と米国株の急反発で米10年債利回りが4.98%台まで上がり、ドル円は161.6円台まで買い戻された。'),
]

HANDOVER = ('本日（12/18金）への引継ぎ：昨日は英欧中銀の結果でポンドが売られユーロが買われ、ドル円は日銀を前にした円の買い戻しで下げた一日だった。ドル円は161円半ばで引けた。'
            '今日の日銀と植田総裁会見が、円の売り持ちを再び積み上げさせるか、円買いを続けさせるかを決める。')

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
