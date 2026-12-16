# -*- coding: utf-8 -*-
"""FX日報 2026-12-16（水）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-16'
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

HERO_SUB = ('12/15（火）は米PPIのコアの伸びが強くドル円は162.14円と7/30以来の高値を付けたが、米国株の5日続落で米金利が下がり161.67円まで押し戻された。'
            '弱い雇用統計でポンドは売られた。今日は16:00の英CPIと22:30の米小売売上高が材料。')

SUMMARY_H3 = 'ドル高は米株安で一服。今日の米小売売上高で、FRBの利上げ観測が続くかを確かめる'

SUMMARY_P = ('昨日はPPIのコアが前月比で予想の倍の伸びとなり、FRBの追加利上げの見方からドルが買われた。'
             'ところが米国株が5日続けて下げると、安全な米国債に資金が移って短い年限の金利が下がり、ドルはユーロやポンドに対して売り戻された。'
             'ウィリアムズNY連銀総裁が来年も追加利上げが必要との見方を示したため、ドルの下げは小幅で止まった。'
             '今日12/16（水）22:30の米小売売上高は前月比横ばいが予想されている。消費が予想より強ければ1月の利上げの見方が固まってドル買いが戻り、弱ければ株安と重なって利上げの織り込みが減り、ドルの買い持ちを減らす動きが続く。'
             '23:00のボウマンFRB副議長の講演は題目に金融政策を含んでおり、同じ材料として効く。')

TOP_PAIR_H3 = 'USD/CHF 🇺🇸🇨🇭'
TOP_PAIR_P = ('4時間足デイトレ適性は1位（12/15 23:44時点、スコア85・最適、ADX29.7、方向は上昇）。5日ADRは73.0pipsで5年平均の123%。'
              'FRBの政策金利は4.00〜4.25%、SNBは0.00%で、主要国の中で金利差が最も大きい組み合わせの一つになっている。SNBはフラン高には為替介入で対応する姿勢で、フランを買い上げる材料が乏しい。'
              '一方で、株安の日は安全資産としてフランが買われやすく、12/15（火）のNYでは0.8694フランから0.8666フランまで下げた。'
              '今日は22:30の米小売売上高と23:00のボウマン講演が山場。発表前は15分・30分足の押し目で陽線を待って買い、22:30以降は最初の30分足の向きを確かめてから入る。米株が大きく下げる日は押し目買いを控える。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('ドル指数は12/15（火）のロンドンで一時106台に乗せ、昨年3月以来の高値を付けた。ドル買いの偏りは大きいままで、米株安や弱い米指標が出ると巻き戻しが速い。'
          'ダウは786ドル安で5日続落し、AI関連投資の採算への不安が続いている。'
          'ドル円は7月末に日米当局が協調介入して以来の高値圏にあり、162円台では介入への警戒が強い。'
          '豪中銀のケント総裁補佐は「介入を行う能力を維持している」と述べ、NZ中銀の幹部も必要なら介入する姿勢を示しており、豪ドル・NZドルの売りにも当局のけん制がかかっている。'
          '12/17（木）の英中銀・ECB、12/18（金）の日銀と中銀会合が続き、週後半ほど値が飛びやすい。')

KEY_COUNT = '9件'
KEY_P = ('英 消費者物価指数(16:00)、独 PMI速報値(17:30)、ユーロ圏 PMI速報値(18:00)、英 PMI速報値(18:30)、米 小売売上高(22:30)、米 ボウマンFRB副議長 講演(23:00)、米 鉱工業生産(23:15)、米 PMI速報値(23:45)、NZ 第3四半期GDP(翌06:45)。'
         '山場は16:00の英CPIと22:30の米小売売上高。')

KEY_EVENTS_ITEMS = [
    '16:00 🇬🇧 英国 消費者物価指数（CPI・11月）',
    '17:30 🇩🇪 独 製造業・サービス業PMI速報値（12月）',
    '18:00 🇪🇺 ユーロ圏 製造業・サービス業PMI速報値（12月）',
    '18:30 🇬🇧 英国 製造業・サービス業PMI速報値（12月）',
    '22:30 🇺🇸 米小売売上高（11月）',
    '23:00 🇺🇸 ボウマンFRB副議長 講演（金融政策と銀行監督）',
    '23:15 🇺🇸 米鉱工業生産（11月）',
    '23:45 🇺🇸 米 製造業・サービス業PMI速報値（12月）',
    '翌06:45 🇳🇿 NZ第3四半期GDP',
]

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('06:45', '🇳🇿 NZ', '第3四半期経常収支', '○', '結果 -93.34億NZドル（予想-93.0億、-91.4億の見方あり）', '-18.44億NZドル（-16.7億から修正）'),
    ('07:00', '🇦🇺 豪', '製造業PMI速報値（12月）（要確認）', '低', '—', '48.7'),
    ('07:00', '🇦🇺 豪', 'サービス業PMI速報値（12月）（要確認）', '低', '—', '46.2'),
    ('08:30', '🇦🇺 豪', 'ウエストパック景気先行指数（11月）', '△', '—', '-0.03%'),
    ('08:50', '🇯🇵 日', '貿易収支（11月）', '×', '-6,021億円（-5,809億円の見方あり・要確認）', '-4,765億円'),
    ('08:50', '🇯🇵 日', '輸出（11月）前年比（要確認）', '低', '+15.1%', '+20.5%'),
    ('08:50', '🇯🇵 日', '輸入（11月）前年比（要確認）', '低', '+25.0%', '+21.6%'),
    ('08:50', '🇯🇵 日', 'コア機械受注（10月）前月比', '×', '+1.5%（+1.6%の見方あり）', '-0.3%'),
    ('08:50', '🇯🇵 日', 'コア機械受注（10月）前年比', '×', '+10.2%（+9.8%の見方あり・要確認）', '+13.4%'),
    ('09:30', '🇯🇵 日', '製造業PMI速報値（12月）', '低', '53.5（要確認）', '53.6（53.7の見方あり・要確認）'),
    ('09:30', '🇯🇵 日', 'サービス業PMI速報値（12月）（要確認）', '低', '—', '50.9'),
    ('10:10', '🇯🇵 日', '日銀 国債買い入れオペ（残存1-3年・3-5年・25年超）（要確認）', '低', '—', '—'),
    ('13:30', '🇯🇵 日', '第3次産業活動指数（10月）前月比', '×', '+0.7%', '-0.5%'),
    ('14:00', '🇮🇳 印', '製造業・サービス業PMI速報値（12月）（要確認）', '低', '—', '55.7・56.0'),
    ('16:00', '🇬🇧 英', '消費者物価指数（11月）前年比', '◎', '+3.7%（+3.8%の見方あり）', '+3.6%'),
    ('16:00', '🇬🇧 英', '消費者物価指数（11月）前月比（要確認）', '◎', '-0.1%', '+0.5%'),
    ('16:00', '🇬🇧 英', '消費者物価指数コア（11月）前年比', '◎', '+2.9%', '+2.8%'),
    ('16:00', '🇬🇧 英', '生産者物価指数・産出（11月）前月比', '○', '-0.1%', '+0.5%（+0.4%の見方あり・要確認）'),
    ('16:00', '🇬🇧 英', '生産者物価指数・産出（11月）前年比（要確認）', '○', '+5.0%', '+5.1%'),
    ('16:00', '🇬🇧 英', '生産者物価指数・投入（11月）前月比（要確認）', '低', '-0.5%', '+2.2%'),
    ('16:00', '🇬🇧 英', '小売物価指数（11月）前年比', '○', '+4.5%', '+4.2%'),
    ('16:00', '🇬🇧 英', '小売物価指数（11月）前月比（要確認）', '○', '-0.2%', '+0.6%'),
    ('16:15', '🇯🇵 日', '訪日外客数（11月）（要確認）', '低', '—', '391.25万人'),
    ('17:15', '🇫🇷 仏', '製造業PMI速報値（12月）', '○', '48.0（47.9の見方あり・要確認）', '47.6（47.9の見方あり・要確認）'),
    ('17:15', '🇫🇷 仏', 'サービス業PMI速報値（12月）', '○', '48.1', '47.7（46.6の見方あり・要確認）'),
    ('17:30', '🇩🇪 独', '製造業PMI速報値（12月）', '◎', '54.8', '55.1（55.0の見方あり）'),
    ('17:30', '🇩🇪 独', 'サービス業PMI速報値（12月）', '○', '54.5（54.6・55.0の見方あり・要確認）', '55.1（54.0の見方あり・要確認）'),
    ('18:00', '🇪🇺 欧', '製造業PMI速報値（12月）', '◎', '52.9（53.0の見方あり）', '53.0（52.9の見方あり）'),
    ('18:00', '🇪🇺 欧', 'サービス業PMI速報値（12月）', '○', '51.6', '51.4（51.2の見方あり）'),
    ('18:30', '🇬🇧 英', '製造業PMI速報値（12月）', '◎', '52.9', '53.0（52.7の見方あり・要確認）'),
    ('18:30', '🇬🇧 英', 'サービス業PMI速報値（12月）', '○', '53.0', '53.3（52.0の見方あり・要確認）'),
    ('18:30', '🇬🇧 英', '住宅価格指数（10月）前年比（要確認）', '低', '+1.0%', '+1.2%'),
    ('19:00', '🇮🇹 伊', '貿易収支（10月）（要確認）', '低', '28.7億ユーロ', '20.8億ユーロ'),
    ('19:00', '🇪🇺 欧', '貿易収支（10月）（時刻・数値とも要確認）', '×', '-96億ユーロ（-52億の見方あり）', '-103億ユーロ（-87億の見方あり）'),
    ('20:00', '🇧🇷 ブ', 'FGV消費者物価指数（IPC-S・先週）（要確認）', '低', '—', '0.66%'),
    ('21:00', '🇺🇸 米', 'MBA住宅ローン申請指数（要確認）', 'C', '—', '-0.8%'),
    ('22:30', '🇺🇸 米', '小売売上高（11月）前月比', 'S', '±0.0%', '+0.2%'),
    ('22:30', '🇺🇸 米', '小売売上高・除自動車（11月）前月比', 'S', '-0.1%', '+0.6%'),
    ('23:00', '🇺🇸 米', 'ボウマンFRB副議長 講演「金融政策と銀行監督・規制」（投票権あり）', 'AA', '要人発言', '—'),
    ('23:00', '🇨🇭 ス', 'SNB 四半期報告（要確認）', '低', '—', '—'),
    ('23:15', '🇺🇸 米', '鉱工業生産（11月）前月比', 'A', '+0.1%（0.0%の見方あり）', '-0.4%'),
    ('23:15', '🇺🇸 米', '設備稼働率（11月）', 'B', '76.8%（76.7%の見方あり）', '76.4%'),
    ('23:45', '🇺🇸 米', '製造業PMI速報値（12月）', 'AA', '54.0', '53.8（54.5の見方あり・要確認）'),
    ('23:45', '🇺🇸 米', 'サービス業PMI速報値（12月）', 'A', '54.5', '53.8（54.7の見方あり・要確認）'),
    ('24:00', '🇺🇸 米', '企業在庫（10月）前月比', 'C', '+0.7%', '+0.5%'),
    ('24:00', '🇺🇸 米', 'NAHB住宅市場指数（12月）', 'C', '25', '25'),
    ('24:30', '🇺🇸 米', '週間原油在庫', 'BB', '+210万バレル（要確認）', '+236.1万バレル'),
    ('翌06:45', '🇳🇿 NZ', '第3四半期GDP 前期比', '◎', '+0.5%', '+0.2%'),
    ('翌06:45', '🇳🇿 NZ', '第3四半期GDP 前年比', '◎', '+2.1%', '+2.6%'),
]

POINTS_LIST = '''              <li>16:00 🇬🇧 英 消費者物価指数（11月）前年比 予想+3.7%・前回+3.6%、コア 予想+2.9%・前回+2.8%（◎）</li>
              <li>17:30 🇩🇪 独 製造業PMI速報値（12月）予想54.8・前回55.1（◎）</li>
              <li>18:00 🇪🇺 欧 製造業PMI速報値（12月）予想52.9前後・前回53.0（◎）、サービス業 予想51.6（○）</li>
              <li>18:30 🇬🇧 英 製造業PMI速報値（12月）予想52.9（◎）、サービス業 予想53.0（○）</li>
              <li>22:30 🇺🇸 米 小売売上高（11月）前月比 予想±0.0%・前回+0.2%、除自動車 予想-0.1%・前回+0.6%（S）</li>
              <li>23:00 🇺🇸 米 ボウマンFRB副議長 講演「金融政策と銀行監督・規制」（投票権あり）（AA）</li>
              <li>23:15 🇺🇸 米 鉱工業生産（11月）前月比 予想+0.1%前後・前回-0.4%（A）</li>
              <li>23:45 🇺🇸 米 製造業PMI速報値（12月）予想54.0（AA）、サービス業 予想54.5（A）</li>
              <li>翌06:45 🇳🇿 NZ 第3四半期GDP 前期比 予想+0.5%・前回+0.2%（◎）</li>'''

OTHER_POINTS = '''              <li><strong>英CPI：12/17の英中銀の利上げを左右</strong>：16:00の11月CPIは前年比+3.7%と10月の+3.6%から伸びが高まる予想。英中銀は12/17（木）21:00に4.00%から4.25%への利上げが見込まれているが、12/15（火）の雇用統計で失業率が4.7%に上がり、利上げの織り込みは7割台にとどまる。CPIが予想を上回れば利上げの見方が固まってポンドが買い戻され、下回れば据え置きの見方が増えてポンド売りが続く。ポンドドルは12/15（火）に1.2813ドルと昨年4月以来の安値を付けた。</li>
              <li><strong>米小売売上高とボウマン講演：1月の利上げの見方を試す</strong>：12/16（水）22:30の11月小売売上高は前月比横ばい、除自動車は-0.1%が予想されている。FRBは12/9に4.00〜4.25%へ利上げし、ウィリアムズNY連銀総裁は12/15（火）の講演で、インフレが鈍っておらず来年も引き締めが必要との見方を示した。消費が強ければドル買いが戻り、弱ければ米株安と重なってドルの持ち高調整が進む。23:00のボウマンFRB副議長の講演は題目が「金融政策と銀行監督・規制」で、利上げへの言及があればドルが動く。</li>
              <li><strong>ドル円：162円台は定着せず</strong>：12/15（火）はロンドンで162.09円、NYのPPI後に162.14円まで上げたが、株安で米金利が下がり161.67円まで押し戻された。ユーロ円やポンド円は売られており、円だけが売られる形ではない。7月末の協調介入以来の高値圏で、162円台では介入への警戒が強い。日銀は12/18（金）に1.50%への利上げがほぼ確実視されているが、来年の利上げは緩やかとの見方が多い。上は162.14円、下は161.67円が目安で、介入警戒のある上値は追わない。</li>
              <li><strong>豪ドル・NZドル：安値更新と当局のけん制</strong>：豪ドルは12/15（火）に0.6438ドル、豪ドル円は104.13円と年初来安値を付け、NZドルは0.5340ドルと2009年以来の安値まで売られた。FRBの利上げ継続とRBAの当面の据え置き見通しの差が売りの理由。ケントRBA総裁補佐は介入を行う能力を維持していると述べ、NZ中銀の幹部も必要なら介入する姿勢を示した。下げの流れは続いているが、安値圏では当局の発言で急に買い戻される。翌06:45のNZ第3四半期GDPもNZドルの材料。</li>
              <li><strong>ユーロ：ECBの利上げ前の買い戻し</strong>：12/17（木）のECBは利上げが確実視され、市場は来年もう1回の利上げを高い確率で織り込んでいる。一方で、来年3月までに物価の二次的な波及が起きていないことが分かれば追加利上げは見送られ、この織り込みは行き過ぎとの指摘も出ている。12/15（火）は会合前の持ち高調整でユーロが買い戻された。今日はユーロ圏のPMI速報値が来年の利上げの見方を左右する。</li>'''

MARKET_ENV = ('<strong>ドル指数</strong>：12/15（火）のロンドンで一時106台に乗せ、昨年3月以来の高値を付けた後、NYでは米金利の低下で上げ幅を縮めた。'
              '<strong>米国債利回り</strong>：2年債4.675%（-0.036）、10年債4.833%（-0.010）。米国株の下げで短い年限の金利が下がり、2年債と10年債の差は+15bpとやや広がった。'
              '<strong>欧州債</strong>：英10年債4.969%（-0.018）は弱い雇用統計で低下、独10年債3.107%（+0.014）は上昇。'
              '<strong>原油</strong>：WTIは76.08ドル（-1.44ドル）と反落。イスラエルの政権交代で中東のリスクが和らいだとの見方と、来年の供給過剰見通しが重し。トランプ米大統領はイスラエルの新首相との会談後に対イランの対応を判断すると述べた（会談の日時は要確認）。'
              '<strong>株式</strong>：ダウ47,713.51（-786.04）と5日続落、S&amp;P500 6,893.46（-91.12）、ナスダック23,106.43（-202.32）。オラクルは決算を受けて上げたが、AI関連投資への不安は消えていない。欧州株もそろって下げた。金はドル安と米金利低下で反発。'
              '<br><br><strong>政策金利（12/14確認・本日は前日値を引き継ぎ）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '次回会合はBOE・ECB 12/17（木）、日銀 12/18（金）、FRB・BOC 2027年1月。'
              '<br><br><strong>今週の残り：</strong> 17日 NZ第3四半期GDP（06:45）・豪雇用統計（09:30）・英中銀（21:00）・ECB（22:15、ラガルド総裁会見22:45）・米新規失業保険申請件数とフィラデルフィア連銀製造業景気指数（22:30）、'
              '18日 日本全国CPI（08:30）・日銀（昼ごろ）・植田総裁会見（15:30）。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア85・最適（1位）。ADX29.7、5日ADR 73.0pips（5年比123%）、4H方向は上昇。FRB 4.00〜4.25%とSNB 0.00%の金利差が支え。12/15（火）のNYは株安でフランが買われ0.8666フランまで下げた。15分・30分足の押し目で陽線を待って買い、米株が大きく下げる日は控える。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア83・最適（2位）。ADX29.3、5日ADR 79.9pips（5年比120%）、4H方向は上昇。BOCは12/9の利上げで区切りを示し、カナダCPIも鈍った。原油安はカナダドルの重し。12/15（火）のNYは1.4396まで下げてから1.4417へ戻した。USD/CHFと同じくドルの向きで動くため、両方を同時に持たない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア74・適（3位）。ADX43.3、5日ADR 55.9pips（5年比95%）、4H方向は下降。12/15（火）に0.6438ドルと年初来安値。FRBとRBAの方針の差で売られているが、RBAが介入の能力に触れており、安値更新の場面での売りは追わない。15分・30分足の戻りで陰線を待って売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア67・適（7位）。ADX37.1、5日ADR 70.7pips（5年比83%）、4H方向は下降。12/15（火）は弱い雇用統計で1.2813ドルと昨年4月以来の安値を付け、NYで1.2863ドルまで戻した。16:00の英CPIの後、最初の30分足の向きを確かめてから入る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/15 23:44 JST生成分のスコアを使用した。12/15のNY後半の値動きは反映されていない。'
             'USD/JPY（8位・候補）は5日ADRが5年平均の64%と値幅が小さく、162円台の介入警戒と12/18の日銀を控えて外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-15 火'

REVIEW_LEAD = ('ドル円は161.8円付近で始まり、東京は162円手前の売りに抑えられて161.70〜162.00円の狭い範囲で動いた。'
               'ロンドンでドル買いが再開して162円台に乗せ、NYでは米PPIの後に7/30以来の高値を付けた。'
               'その後は米国株の下げで米国債が買われ、金利の低下とともにドルが売られて161.67円まで下げ、161.86円で引けた。')

TOPICS = [
    ('【トピック1】NY：米PPIのコアが予想を上回り、ドル円は7/30以来の高値（ドル円 高値162.14円）',
     '11月のPPIは総合が前月比-0.1%と予想どおりで、前年比は+5.7%と予想を下回った。一方、変動の大きい食品とエネルギーを除くコアは前月比+0.4%と予想の倍に伸びた。'
     'FRBがまだ利上げを続けるという見方に沿う数字で、発表後はドルが買われた。'
     'ただ、FRBが重視するPCE価格指数の計算に入る項目は、法律関連サービスを除くと伸びが小さく、物価の加速を示す内容ではないとの受け止めも広がった。'
     'このため米国債の利回りの反応は小さく、ドル買いは長く続かなかった。'),
    ('【トピック2】NY：米国株の5日続落で米金利が低下、ドルは対ユーロ・ポンドで反落（ユーロドル 高値1.0779ドル）',
     'ダウは786ドル安と5日続けて下げた。オラクルは決算を受けて上げたが、AI関連の巨額投資が採算に合うのかという不安は残り、売りが止まらなかった。'
     '株安で安全な米国債に資金が移り、2年債の利回りが下がると、ドルが売られた。'
     'ユーロはアジアで昨年3月以来の安値を付けていたが、12/17（木）のECB理事会を前に売り持ちを減らす動きも重なって買い戻された。'
     'ウィリアムズNY連銀総裁が、インフレは鈍っておらず来年も追加の引き締めが必要との見方を示すと、ドルの下げは止まった。'),
    ('【トピック3】ロンドン：英雇用統計が弱く、ポンドは昨年4月以来の安値（ポンドドル 安値1.2813ドル）',
     '8-10月の失業率は4.7%と予想の4.6%から上がり、雇用者数や賃金の伸びも鈍った。'
     '英中銀は12/17（木）に利上げするとみられているが、景気の弱さが続けば据え置きもあり得るとの見方が増え、利上げの織り込みは前日の73.6%付近から71.7%付近へ下がった。'
     'ポンドは対ドルだけでなく対ユーロでも売られた。NYではドル安に連れて戻したが、ポンド円は208円付近と年初来安値圏のままだった。'),
]

HANDOVER = ('本日（12/16水）への引継ぎ：昨日は、米PPIでドル円が162円台に乗せたものの定着せず、米国株の下げで米金利が下がり、ドルがユーロやポンドに対して戻された一日だった。'
            'ドル円は161.86円、ユーロドルは1.076ドル台、ポンドドルは1.285ドル付近で引け、東京の朝のドル円は161.80円前後。')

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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:00は12/17木00:00、24:30は00:30、翌06:45は12/17木06:45）。冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
