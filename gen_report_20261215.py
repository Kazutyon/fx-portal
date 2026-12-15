# -*- coding: utf-8 -*-
"""FX日報 2026-12-15（火）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-15'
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

HERO_SUB = ('12/14（月）はFRB高官の利上げ発言でドルが全面高となり、ドル円は161.98円と7/30以来の高値を付けたが、162円を前に介入への警戒で伸び悩んだ。'
            'カナダCPIの鈍化でカナダドルは売られた。今日は16:00の英雇用統計と22:30の米PPIが材料。')

SUMMARY_H3 = 'FRBの利上げが続くとの見方でドル全面高。今日の米PPIはその見方を試す材料になる'

SUMMARY_P = ('昨日の相場を動かしたのは、FRBの利上げがまだ続くという見方だった。週末から週明けにかけてFRB高官が相次いで「インフレは高すぎる」と述べ、1月の連続利上げを市場は8割を超える確率で織り込んだ。'
             '日銀や英中銀、ECBも今週利上げする見通しだが、来年の利上げのペースはFRBより緩やかとみられており、金利差が広がる通貨としてドルが買われた。'
             '今日12/15（火）22:30の米PPIは、原油安で前月比マイナスが予想されている。予想より強ければ利上げの見方が固まりドル買いが続き、弱ければドル買いの持ち高が減らされる。'
             'ドル円だけは介入への警戒が上値を抑えており、ドル高の流れはユーロドルやドルカナダの方が素直に出ている。')

TOP_PAIR_H3 = 'USD/CAD 🇺🇸🇨🇦'
TOP_PAIR_P = ('4時間足デイトレ適性は2位（12/14 17:39時点、スコア71・適、ADX22.4、方向は上昇）。5日ADRは75.7pipsで5年平均の114%。'
              '12/14（月）のカナダ11月CPIは前年比+2.4%と予想の+2.6%を下回り、10月の+3.1%から大きく鈍った。BOCの追加利上げの見方が後退し、ドルカナダは1.4439カナダドルと昨年3月以来の高値を付けた。'
              'FRBは利上げを続け、BOCは区切りを示しているため、金利差の向きが4Hの上昇の流れと一致する。'
              '今日は22:15に住宅着工件数、22:30に卸売売上高と米PPIが重なる。発表前は15分・30分足の押し目で陽線を待って買い、22:30以降は最初の30分足の向きを確かめてから入る。米PPIが弱くドルが売られる日は押し目が深くなる。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('ドル指数は105.95と年初来の高値を更新し、ドル買いが一方向に偏っている。'
          'ドル円は7/30以来の高値で、7月末に日米当局が協調介入した水準に近づいており、162円の手前では介入への警戒が強い。投機筋の円の売り持ちは小さく、介入が入っても円の買い戻しが続きにくいとの見方もある。'
          '米国株は12/14（月）に上昇して始まったが下げに転じ、ダウは小幅安となった。AI関連企業の業績への不安は残っている。'
          'フーシ派によるサウジアラビアへの攻撃が続き、原油は反発した（中東情勢の詳細は要確認）。今週は12/17（木）の英中銀・ECB、12/18（金）の日銀と中銀会合が続き、週後半ほど値が飛びやすい。')

KEY_COUNT = '8件'
KEY_P = ('中 鉱工業生産・小売売上高(11:00)、英 失業率(16:00)、独 ZEW景況感調査(19:00)、米 ボウマンFRB副議長 録画の開会挨拶(21:00)・上院で証言(24:00)、米 生産者物価指数(22:30)、米 NY連銀製造業景気指数(22:30)、米 ウィリアムズNY連銀総裁 発言(27:15)、NZ 第3四半期経常収支(翌06:45)。'
         '山場は22:30の米PPI。')

KEY_EVENTS_ITEMS = [
    '11:00 🇨🇳 中国 鉱工業生産・小売売上高（11月）',
    '16:00 🇬🇧 英国 雇用統計（失業率）',
    '19:00 🇩🇪 独ZEW景況感調査（12月）',
    '21:00 🇺🇸 ボウマンFRB副議長 FSB会合で録画の開会挨拶',
    '22:30 🇺🇸 米生産者物価指数（PPI・11月）',
    '22:30 🇺🇸 NY連銀製造業景気指数（12月）',
    '24:00 🇺🇸 ボウマンFRB副議長 上院銀行委員会で証言',
    '27:15 🇺🇸 ウィリアムズNY連銀総裁 発言',
    '翌06:45 🇳🇿 NZ第3四半期経常収支',
]

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('07:30', '🇦🇺 豪', 'ケントRBA総裁補佐 発言', '△', '要人発言', '—'),
    ('08:30', '🇦🇺 豪', 'ウエストパック消費者信頼感指数（12月）', '△', '—', '78.2（前月比-2.7%）'),
    ('10:30', '🇨🇳 中', '新築住宅価格（11月）前月比', '低', '—', '-0.15%'),
    ('10:30', '🇨🇳 中', '中古住宅価格（11月）前月比（要確認）', '低', '—', '-0.24%'),
    ('11:00', '🇨🇳 中', '鉱工業生産（11月）前年比', '○', '+5.0%（+5.1%の見方あり・要確認）', '+4.8%'),
    ('11:00', '🇨🇳 中', '小売売上高（11月）前年比', '○', '+0.8%', '+0.4%'),
    ('11:00', '🇨🇳 中', '固定資産投資（都市部・1-11月）前年比', '○', '-8.4%（-8.3%の見方あり・要確認）', '-8.1%'),
    ('11:00', '🇨🇳 中', '調査失業率（11月）', '低', '5.1%', '5.1%'),
    ('11:00', '🇨🇳 中', '不動産投資（11月）（要確認）', '低', '-22.1%', '-21.6%'),
    ('11:00', '🇨🇳 中', '国家統計局 記者会見', '低', '—', '—'),
    ('16:00', '🇬🇧 英', 'ILO失業率（8-10月）', '◎', '4.6%', '4.6%（4.5%の見方あり・要確認）'),
    ('16:00', '🇬🇧 英', '失業保険申請件数（11月）', '◎', '2.53万件（要確認）', '3.32万件'),
    ('16:00', '🇬🇧 英', '平均賃金（8-10月）前年比（要確認）', '低', '3.4%', '3.6%'),
    ('16:00', '🇬🇧 英', 'HMRC給与所得者数（11月）（要確認）', '低', '-1.0万人', '-3.4万人'),
    ('16:00', '🇩🇪 独', '卸売物価指数（11月）前月比（要確認）', '低', '+0.5%', '+0.4%'),
    ('16:30', '🇨🇭 ス', '生産者輸入価格（11月）前月比', '△', '+0.4%（要確認）', '+0.9%'),
    ('19:00', '🇩🇪 独', 'ZEW景況感調査（12月）', '○', '+31.0（+30.8〜+31.5と割れる・要確認）', '+35.6'),
    ('19:00', '🇪🇺 欧', 'ZEW景況感調査（12月）', '△', '+23.0（+23.3の見方あり・要確認）', '+26.5'),
    ('19:00', '🇪🇺 欧', '鉱工業生産（10月）前月比', '△', '-0.1%', '+0.2%'),
    ('19:00', '🇪🇺 欧', '鉱工業生産（10月）前年比（要確認）', '△', '-1.1%', '-1.5%'),
    ('19:00', '🇨🇦 加', '中古住宅販売件数（11月）（時刻は要確認）', '△', '—', '+0.3%'),
    ('19:30', '🇮🇳 印', '貿易収支（11月）（要確認）', '低', '-315.68億ドル', '-398.80億ドル'),
    ('20:00', '🇧🇷 ブ', 'COPOM議事録（要確認）', '低', '—', '—'),
    ('21:00', '🇺🇸 米', 'ボウマンFRB副議長 FSB会合で録画の開会挨拶（投票権あり）', 'AA', '要人発言', '—'),
    ('22:15', '🇨🇦 加', '住宅着工件数（11月）', '○', '25.00万件（24.8万件の見方あり・要確認）', '24.46万件'),
    ('22:15', '🇺🇸 米', 'ADP週次雇用者数（要確認）', '低', '—', '0.90万人'),
    ('22:30', '🇨🇦 加', '卸売売上高（10月）前月比', '△', '-1.8%（-1.7%の見方あり・要確認）', '+0.7%'),
    ('22:30', '🇺🇸 米', '生産者物価指数（11月）前月比', 'S', '-0.1%', '+0.3%'),
    ('22:30', '🇺🇸 米', '生産者物価指数（11月）前年比', 'S', '+5.9%（+5.8%の見方あり・要確認）', '+6.5%'),
    ('22:30', '🇺🇸 米', '生産者物価指数コア（11月）前月比', 'S', '+0.2%', '+0.3%'),
    ('22:30', '🇺🇸 米', '生産者物価指数コア（11月）前年比（要確認）', 'S', '+5.1%', '+5.0%'),
    ('22:30', '🇺🇸 米', 'NY連銀製造業景気指数（12月）', 'A', '+10.0（+10.4の見方あり・要確認）', '+7.8'),
    ('24:00', '🇺🇸 米', 'ボウマンFRB副議長 上院銀行委員会で証言（投票権あり）', 'AA', '要人発言', '—'),
    ('24:50', '🇳🇿 NZ', 'GDT乳製品価格指数（要確認）', '低', '—', '-3.6%'),
    ('27:15', '🇺🇸 米', 'ウィリアムズNY連銀総裁 発言（投票権あり）', 'AA', '要人発言', '—'),
    ('28:20', '🇨🇦 加', 'マックレムBOC総裁 発言（要確認）', '低', '要人発言', '—'),
    ('29:00', '🇳🇿 NZ', 'ウエストパック消費者信頼感（要確認）', '低', '—', '89.5'),
    ('翌06:00', '🇺🇸 米', '対米証券投資（10月）ネット長期フロー', 'C', '1,642億ドル（要確認）', '1,553億ドル'),
    ('翌06:00', '🇺🇸 米', '対米証券投資（10月）ネットフロー合計（要確認）', 'C', '—', '2,610億ドル'),
    ('翌06:45', '🇳🇿 NZ', '第3四半期経常収支', '○', '-95.0億NZドル（-91.4億の見方あり・要確認）', '-16.7億NZドル'),
    ('未定', '🇨🇳 中', 'マネーサプライ・人民元建て新規融資・社会融資総量（11月、12/15までに）（要確認）', '低', '—', '—'),
]

POINTS_LIST = '''              <li>11:00 🇨🇳 中 鉱工業生産（11月）前年比 予想+5.0%・前回+4.8%（○）</li>
              <li>11:00 🇨🇳 中 小売売上高（11月）前年比 予想+0.8%・前回+0.4%（○）</li>
              <li>16:00 🇬🇧 英 ILO失業率（8-10月）予想4.6%（◎）</li>
              <li>19:00 🇩🇪 独 ZEW景況感調査（12月）予想+31.0前後・前回+35.6（○）</li>
              <li>21:00 🇺🇸 米 ボウマンFRB副議長 FSB会合で録画の開会挨拶（投票権あり）（AA）</li>
              <li>22:30 🇺🇸 米 生産者物価指数（11月）前月比 予想-0.1%・前回+0.3%、コア 予想+0.2%・前回+0.3%（S）</li>
              <li>22:30 🇺🇸 米 NY連銀製造業景気指数（12月）予想+10.0前後・前回+7.8（A）</li>
              <li>24:00 🇺🇸 米 ボウマンFRB副議長 上院銀行委員会で証言（投票権あり）（AA）</li>
              <li>27:15 🇺🇸 米 ウィリアムズNY連銀総裁 発言（投票権あり）（AA）</li>
              <li>翌06:45 🇳🇿 NZ 第3四半期経常収支 予想-95.0億NZドル（○）</li>'''

OTHER_POINTS = '''              <li><strong>米PPI：1月の利上げの見方を試す</strong>：12/15（火）22:30の11月PPIは、原油安で前月比-0.1%と下落が予想され、コアは+0.2%。FRBは12/9に4.00〜4.25%へ利上げし、市場は1月の連続利上げを8割を超える確率で織り込んでいる。ムサレム・セントルイス連銀総裁はインフレを2%に戻すにはあと数回の利上げが必要と述べた。PPIが予想を上回ればドル買いが続き、下回れば利上げの確率が下がってドルの持ち高調整が出る。12/16（水）22:30の小売売上高と合わせて、ドル高が続くかどうかの分かれ目になる。12/16（水）03:15のウィリアムズNY連銀総裁の発言も同じ材料になる。</li>
              <li><strong>ドル円：162円手前の介入警戒</strong>：12/14（月）は東京の161.33円付近を安値に、ロンドンで161.98円まで上げ、NYでは介入への警戒で161.70円付近まで押し戻された。7月末に日米当局が協調介入して以来の高値圏で、162.00円の手前では売りが出やすい。日銀は12/18（金）に1.50%への利上げがほぼ確実視されているが、来年の利上げは緩やかとの見方が多く、金利差の面では円は買われにくい。上は161.98円と162.00円、下は161.33円が目安で、介入警戒のある上値は追わない。</li>
              <li><strong>英雇用統計：12/17の英中銀の利上げを左右</strong>：16:00の失業率は4.6%が予想されている。英中銀は12/17（木）21:00に4.00%から4.25%への利上げが見込まれるが、織り込みは7割台にとどまる。エネルギー価格が下がっており、雇用が弱ければ据え置きの見方が増える。ポンドドルは12/14（月）に1.2841ドルと昨年4月以来の安値を付け、ポンド円も207.68円と11/25以来の安値まで下げた。弱い結果ならポンド売りが続く。</li>
              <li><strong>ユーロ：ECBの打ち止め観測と後任人事</strong>：ユーロドルは12/14（月）に1.0737ドルと昨年3月以来の安値を付けた。12/17（木）のECBは2.75%への利上げが確実視されているが、来年の利上げは見方が割れ、今回で打ち止めとの予想もある。ECBは12/14にラガルド総裁の後任としてデ・コス前スペイン中銀総裁を起用する案を支持した（就任は2027年2月）。19:00のZEWが前回から下がる予想で、ユーロの戻りは鈍い。</li>
              <li><strong>中国の指標とG20</strong>：11:00に中国の11月の鉱工業生産・小売売上高などが出る。G20首脳会議は12/15（火）まで米国で開かれ、米中首脳の会談も予定されているが、通商での新たな発表は見込まれていない。</li>'''

MARKET_ENV = ('<strong>ドル指数</strong>：105.95と年初来の高値を更新し、昨年3月以来の水準。FRBの連続利上げの織り込みでドルが主要通貨に対して全面高。'
              '<strong>米国債利回り</strong>：12/14（月）は米国株が下げに転じたことで米国債が買われ、長期金利は低下した。2年債と10年債の利回りの差は約2年ぶりの小ささまで縮んだ。'
              '<strong>欧州債</strong>：英10年債4.987%（-0.043）、独10年債3.093%（-0.031）と米国債につれて低下。'
              '<strong>原油</strong>：WTIは77ドル台で反発。フーシ派によるサウジアラビアへの攻撃が続き、サウジの国王・皇太子のG20欠席が伝わった。OPEC月報ではサウジの11月の原油生産量が日量930万バレルと前月から12%減った。'
              '<strong>株式</strong>：日経平均は12/14（月）の東京で1,000円を超える上昇。米国株はダウが小幅高で始まった後に下げに転じ、ナスダックもマイナス圏で推移した。欧州株はまちまち。'
              '<br><br><strong>政策金利（12/14確認・本日は前日値を引き継ぎ）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '次回会合はBOE・ECB 12/17（木）、日銀 12/18（金）、FRB・BOC 2027年1月。'
              '<br><br><strong>今週の残り：</strong> 16日 英CPI（16:00）・ユーロ圏・英・米のPMI速報値・米小売売上高（22:30）、17日 NZ第3四半期GDP（06:45）・豪雇用統計（09:30）・英中銀（21:00）・ECB（22:15、ラガルド総裁会見22:45）、'
              '18日 日本全国CPI（08:30）・日銀（昼ごろ）・植田総裁会見（15:30）。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア71・適（2位）。ADX22.4、5日ADR 75.7pips（5年比114%）、4H方向は上昇。カナダCPIの鈍化でBOCの追加利上げの見方が後退し、昨年3月以来の高値1.4439を付けた。15分・30分足の押し目で陽線を待って買う。22:30の米PPIが弱くドルが売られる日は押し目が深くなるので、発表後の最初の30分足を確かめる。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア75・適（1位）。ADX25.7、5日ADR 68.2pips（5年比115%）、4H方向は上昇。12/14（月）は0.8640から0.8681フランまで上げた。SNBは0.00%で据え置き、フラン高には介入で対応する姿勢で、金利差の面ではドル買いが続きやすい。押し目の陽線で買い、USD/CADと同じくドルの向きに左右されるため、両方を同時に持たない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア67・適（3位）。ADX25.8、5日ADR 67.1pips（5年比99%）、4H方向は下降。12/14（月）は1.0737ドルと昨年3月以来の安値。ECBは12/17に利上げするが来年は打ち止めとの見方もあり、FRBとの差でユーロが売られている。19:00のZEWの後、15分・30分足の戻りで陰線を待って売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア45・見送り（8位）。ADX24.3、5日ADR 73.6pips（5年比66%）、4H方向は上昇。12/14（月）は161.33〜161.98円で動き、介入への警戒で162円に届かなかった。上値を追う形になりやすく、12/18の日銀を控えて見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/14 17:39 JST生成分のスコアを使用した。12/14のNYの値動きは反映されていない。'
             'AUD/USD（4位）はドルの方向が同じでEUR/USDと値動きが重なるため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-14 月'

REVIEW_LEAD = ('ドル円は先週末の終値161.38円付近で始まった。東京では午後に日経平均が大きく上げて円売りが進み、161.60円台へ。'
               'ロンドンではFRB高官のタカ派発言が改めて意識され、ドルが全面高となって161.98円まで上げた。NYでは162円を前に介入への警戒が強まり、161.70円付近で引けた。')

TOPICS = [
    ('【トピック1】ロンドン：FRB高官のタカ派発言でドル全面高、ドル指数は年初来高値（ドル円 高値161.98円）',
     '週末に伝わったカシュカリ・ミネアポリス連銀総裁、ウォラー理事、グールズビー・シカゴ連銀総裁の発言は、いずれもインフレへの警戒を示し、追加利上げを否定しなかった。'
     '東京では反応が小さかったが、ロンドン勢が入るとこれらの発言が材料にされ、ドルが主要通貨に対して買われた。'
     '日銀・英中銀・ECBも今週利上げする見通しだが、来年の追加利上げの織り込みは米国より小さく、その差がドル買いにつながった。'
     'ユーロドルは昨年3月以来、ポンドドルは昨年4月以来の安値まで下げた。'),
    ('【トピック2】NY：カナダCPIが予想以上に鈍化、カナダドル売り（ドルカナダ 高値1.4439）',
     'カナダの11月CPIは前年比+2.4%と予想の+2.6%を下回り、10月の+3.1%から大きく鈍って3月以来の低い伸びとなった。'
     'BOCは12/9に2.75%へ利上げし、利上げの区切りを示していた。物価の伸びが鈍ったことで追加利上げの必要が薄れ、カナダドルが売られた。'
     'ドルカナダは昨年3月以来の高値を付け、カナダ円は112円台前半へ下げた。'),
    ('【トピック3】NY：162円手前で介入警戒、米国株の失速でクロス円は下落（ポンド円 安値207.68円）',
     'ドル円が7月末の日米協調介入以来の高値まで上げたことで、介入への警戒が強まり円が買い戻された。'
     'ムサレム・セントルイス連銀総裁があと数回の利上げが必要と述べ、ドルの下値は堅かった。'
     '一方、上昇して始まった米国株が下げに転じると、ユーロ円は173.70円、ポンド円は11/25以来の安値207.68円まで売られた。'
     'ドルは買われても、円が売られ続ける形にはならなかった。'),
]

HANDOVER = ('本日（12/15火）への引継ぎ：昨日は、FRBの利上げが続くとの見方でドルが全面高となり、ドル円だけは162円手前の介入警戒で上げ幅を削った一日だった。'
            'ドル円は161.70円付近、ユーロドルは1.074ドル台、ポンドドルは1.285ドル付近で引けた。')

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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、24:00は12/16水00:00、24:50は00:50、27:15は03:15、28:20は04:20、29:00は05:00、翌06:00・翌06:45は12/16水）。冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
