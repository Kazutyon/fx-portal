# -*- coding: utf-8 -*-
"""FX日報 2026-12-17（木）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-17'
WEEKDAY = '木'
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

HERO_SUB = ('12/16（水）は英CPIと英欧のPMIがそろって予想を下回り、欧州通貨が売られてドル指数は昨年3月以来の高値を付けた。'
            'ドル円は米長期金利の上昇で162.26円と7/30以来の高値を更新。今日は21:00の英中銀と22:15のECBが材料。')

SUMMARY_H3 = '英欧の物価と景気の弱さでドル独歩高。今日の英中銀・ECBが来年の利上げに慎重なら欧州通貨売りが続く'

SUMMARY_P = ('昨日は英国のCPIが予想を下回り、英独ユーロ圏のPMI速報値もそろって予想を下回った。'
             '英中銀とECBは今日12/17（木）に利上げする見込みだが、物価と景気が鈍っているため来年も利上げを続ける理由は弱まり、利上げを続けるFRBとの方針の差からドルが買われた。'
             'NYでは米国のPMIが予想を大きく下回ってドルが一時売られたが、原油高と株の反発で米国債が売られ、長期金利が上がるとドル買いが戻った。'
             '今日21:00の英中銀は利上げの票が割れるとの見方が多く、据え置き票が多ければポンド売りが強まる。'
             '22:15のECBと22:45のラガルド総裁会見で来年の利上げに慎重な言葉が出れば、ユーロ売り・ドル買いが続く。反対に両中銀が追加利上げに前向きなら、積み上がった欧州通貨の売り持ちが買い戻される。')

TOP_PAIR_H3 = 'GBP/USD 🇬🇧🇺🇸'
TOP_PAIR_P = ('4時間足デイトレ適性は7位（12/16 17:57時点、スコア68・適、ADX41.1、方向は下降）。5日ADRは71.6pipsで5年平均の84%。'
              '11月の英CPIが予想を下回り、短期金融市場が織り込む今日の利上げの確率は75%程度にとどまる。前回11月は8人が0.25ポイントの利上げ（4.00%）を支持し、1人は0.50ポイントの利上げ（4.25%）を主張した。今回は賛否が拮抗するとの見方が出ている。'
              '12/16（水）は1.2728ドルと昨年4月以来の安値まで下げた。'
              '今日21:00に4.00%から4.25%への利上げが決まっても、据え置き票が多い、または声明が追加利上げに慎重ならポンド売りが続く。'
              '発表前は持ち高を取らず、21:00以降の最初の30分足の向きを確かめる。下げなら15分足の戻りで陰線を待って売る。22:15のECBでドル全体が動くため、21:00〜22:45は値幅が広がる前提で損切りを置く。')

RISK_H3 = 'HIGH'
RISK_COLOR = 'var(--yellow,#f1c40f)'
RISK_P = ('12/17（木）は英中銀（21:00）とECB（22:15、会見22:45）が続き、12/18（金）には日銀の結果が出る。中銀会合が3日連続で重なり、値が飛びやすい。'
          'ドル指数は106.65まで上がって昨年3月以来の高値となり、ドル買いの偏りは大きい。'
          'ドル円は7月末の協調介入以来の高値圏にあり、オプション市場ではレンジを抜ける動きに備えた買いが入って変動率が上がっている。'
          '原油はホルムズ海峡付近でタンカーへの攻撃が続いて反発し、中東からの供給不安が残る。米国株は6日ぶりに反発したが、AI関連投資への不安は消えていない。')

KEY_COUNT = '8件'
KEY_P = ('豪 雇用統計(09:30)、独 IFO企業景況感指数(18:00)、ユーロ圏 CPI改定値(19:00)、英中銀 政策金利・議事要旨(21:00)、ECB 政策金利(22:15)、米 新規失業保険申請件数・フィラデルフィア連銀景況指数・住宅着工件数(22:30)、ラガルドECB総裁 会見(22:45)、米 中古住宅販売保留(24:00)。'
         '山場は21:00の英中銀と22:15のECB。06:45のNZ第3四半期GDPは前期比+0.3%と予想の+0.5%を下回った。')

KEY_EVENTS_ITEMS = [
    '09:30 🇦🇺 豪 雇用統計（11月）',
    '18:00 🇩🇪 独 IFO企業景況感指数（12月）',
    '19:00 🇪🇺 ユーロ圏 CPI改定値（11月）',
    '21:00 🇬🇧 英中銀 政策金利発表・議事要旨',
    '22:15 🇪🇺 ECB 政策金利発表',
    '22:30 🇺🇸 米新規失業保険申請件数・フィラデルフィア連銀景況指数・住宅着工件数',
    '22:45 🇪🇺 ラガルドECB総裁 記者会見',
    '24:00 🇺🇸 米中古住宅販売保留（11月）',
]

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('06:45', '🇳🇿 NZ', '第3四半期GDP 前期比', '◎', '結果 +0.3%（予想+0.5%）', '+0.2%'),
    ('06:45', '🇳🇿 NZ', '第3四半期GDP 前年比', '◎', '結果 +1.7%（予想+2.1%）', '+2.6%'),
    ('08:50', '🇯🇵 日', '対外・対内証券投資（先週）（要確認）', '低', '—', '—'),
    ('08:50', '🇯🇵 日', '資金循環統計 速報（7-9月）（要確認）', '低', '—', '—'),
    ('09:00', '🇦🇺 豪', 'メルボルン研究所 期待インフレ率（12月）（要確認）', '低', '—', '5.3%'),
    ('09:30', '🇦🇺 豪', '新規雇用者数（11月）', '◎', '+2.00万人（+2.15万人、0.0万人の見方あり・要確認）', '-4.35万人'),
    ('09:30', '🇦🇺 豪', '失業率（11月）', '◎', '4.9%', '4.9%'),
    ('12:35', '🇯🇵 日', '20年利付国債入札（時刻要確認）', '○', '—', '—'),
    ('14:00', '🇯🇵 日', '首都圏新築分譲マンション発売戸数（11月）（要確認）', '低', '—', '-24.2%'),
    ('16:00', '🇨🇭 ス', '貿易収支（11月）（要確認）', '×', '—', '+31.8億スイスフラン'),
    ('17:00', '🇨🇭 ス', 'SECO 経済見通し（要確認）', '低', '—', '—'),
    ('17:00', '🇧🇷 ブ', 'FIPE消費者物価指数（先週）（要確認）', '低', '—', '0.48%'),
    ('18:00', '🇩🇪 独', 'IFO企業景況感指数（12月）', '○', '90.8（90.9の見方あり）', '90.6'),
    ('18:00', '🇩🇪 独', 'IFO現況指数（12月）（要確認）', '○', '89.4', '89.4'),
    ('18:00', '🇩🇪 独', 'IFO期待指数（12月）（要確認）', '○', '92.0', '91.9'),
    ('19:00', '🇪🇺 欧', '消費者物価指数・改定値（11月）前年比', '△', '+3.7%', '+3.7%'),
    ('19:00', '🇪🇺 欧', '消費者物価指数・改定値（11月）前月比（要確認）', '△', '-0.6%', '-0.6%'),
    ('19:00', '🇪🇺 欧', '消費者物価指数コア・改定値（11月）前年比', '△', '+2.4%', '+2.4%'),
    ('20:00', '🇧🇷 ブ', 'ブラジル中銀 月次金融政策報告（要確認）', '低', '—', '—'),
    ('20:15', '🇪🇺 欧', 'EU首脳会議（12/18まで）', '低', '—', '—'),
    ('21:00', '🇬🇧 英', '英中銀 政策金利発表・声明', '◎', '4.25%（25bp利上げ）', '4.00%'),
    ('21:00', '🇬🇧 英', '英中銀 金融政策委員の投票配分（要確認）', '◎', '利上げ5・据え置き4', '0.25%利上げ8・0.50%利上げ1'),
    ('21:00', '🇬🇧 英', '英中銀 議事要旨公表', '◎', '—', '—'),
    ('21:00', '🇬🇧 英', '英中銀 インフレ書簡（要確認）', '低', '—', '—'),
    ('22:15', '🇪🇺 欧', 'ECB 政策金利発表（主要リファイナンス金利）', '◎', '2.90%（25bp利上げ）', '2.65%'),
    ('22:15', '🇪🇺 欧', 'ECB 預金ファシリティ金利', '◎', '2.75%（25bp利上げ）', '2.50%'),
    ('22:30', '🇨🇦 加', '鉱工業製品価格（11月）前月比', '△', '-0.1%', '+0.3%'),
    ('22:30', '🇨🇦 加', '原料価格指数（11月）前月比', '△', '-2.3%', '-1.0%'),
    ('22:30', '🇨🇦 加', '新築住宅価格指数（11月）前月比（要確認）', '低', '-0.1%', '-0.2%'),
    ('22:30', '🇨🇦 加', '対カナダ証券投資（10月）', '×', '154.8億カナダドル（要確認）', '194.6億カナダドル'),
    ('22:30', '🇺🇸 米', '新規失業保険申請件数（先週）', 'AA', '19.5万件', '19.3万件'),
    ('22:30', '🇺🇸 米', '住宅着工件数（11月）', 'A', '125.0万件（126万件の見方あり）', '130.9万件'),
    ('22:30', '🇺🇸 米', '建設許可件数（11月）', 'A', '131.0万件', '129.5万件（130万件の見方あり）'),
    ('22:30', '🇺🇸 米', 'フィラデルフィア連銀製造業景況指数（12月）', 'A', '+12.0（+12.3の見方あり）', '+6.3'),
    ('22:30', '🇺🇸 米', '輸入物価指数（11月）前月比', 'BB', '-0.4%', '+1.1%'),
    ('22:30', '🇺🇸 米', '輸入物価指数（11月）前年比（要確認）', 'BB', '—', '+8.6%'),
    ('22:45', '🇪🇺 欧', 'ラガルドECB総裁 記者会見', '◎', '要人発言', '—'),
    ('24:00', '🇺🇸 米', '中古住宅販売保留（11月）前月比', 'A', '-0.1%（+0.2%の見方あり・要確認）', '-4.7%'),
    ('24:00', '🇺🇸 米', '中古住宅販売保留（11月）前年比（要確認）', 'A', '-16.3%', '-17.1%'),
    ('24:30', '🇺🇸 米', '週間天然ガス貯蔵量', 'B', '-430億立方フィート（要確認）', '-230億立方フィート'),
    ('25:00', '🇺🇸 米', 'カンザスシティ連銀製造業活動指数（12月）（要確認）', 'C', '+14', '+18'),
    ('28:00', '🇬🇧 英', 'マン英中銀金融政策委員 発言', '△', '要人発言', '—'),
    ('28:00', '🇲🇽 メ', 'メキシコ中銀 政策金利発表（要確認）', '低', '6.25%', '6.25%'),
    ('翌06:00', '🇳🇿 NZ', 'ANZ消費者信頼感指数（12月）（要確認）', '×', '—', '100.2'),
    ('翌06:45', '🇳🇿 NZ', '貿易収支（11月）', '○', '-16.3億NZドル（要確認）', '-27.72億NZドル'),
    ('翌06:45', '🇳🇿 NZ', '食品価格指数（11月）前月比（要確認）', '低', '—', '-0.4%'),
    ('終日', '🇯🇵 日', '日銀 金融政策決定会合（1日目・結果は12/18）', '◎', '—', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（24時以降は翌日、24:00は12/18金00:00、24:30は00:30、25:00は01:00、28:00は04:00、翌06:45は12/18金06:45）。'
            '冬時間のため米東部時間+14時間で換算。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。')

POINTS_LIST = '''              <li>09:30 🇦🇺 豪 雇用統計（11月）新規雇用者数 予想+2.00万人前後・前回-4.35万人、失業率 予想4.9%・前回4.9%（◎）</li>
              <li>18:00 🇩🇪 独 IFO企業景況感指数（12月）予想90.8・前回90.6（○）</li>
              <li>19:00 🇪🇺 欧 消費者物価指数・改定値（11月）前年比 予想+3.7%、コア 予想+2.4%（△）</li>
              <li>21:00 🇬🇧 英中銀 政策金利発表・議事要旨 予想4.25%（25bp利上げ）・現行4.00%（◎）</li>
              <li>22:15 🇪🇺 ECB 政策金利発表 預金金利 予想2.75%（25bp利上げ）・現行2.50%（◎）</li>
              <li>22:30 🇺🇸 米 新規失業保険申請件数 予想19.5万件（AA）、フィラデルフィア連銀景況指数 予想+12.0前後（A）、住宅着工件数 予想125万件前後（A）</li>
              <li>22:45 🇪🇺 ラガルドECB総裁 記者会見（◎）</li>
              <li>24:00 🇺🇸 米 中古住宅販売保留（11月）前月比 前回-4.7%（A）</li>'''

OTHER_POINTS = '''              <li><strong>英中銀：利上げでも票が割れればポンド売り</strong>：12/16（水）の11月CPIは前年比+3.6%と予想の+3.7%を下回り、コアも+2.8%と予想に届かなかった。直近2回の物価指標はいずれも英中銀の見通しを下回っている。短期金融市場は今日の4.25%への利上げを75%程度織り込むが、全員が利上げに票を入れた前回11月会合（0.25ポイント8人、0.50ポイント1人）と比べて、今回は賛否が拮抗するとの見方が出ている。利上げが決まっても据え置き票が多い、または声明が来年の追加利上げに慎重ならポンドは売られ、全会一致に近ければ買い戻される。ポンド円は206.40円近辺と昨年12月以来の安値まで下げている。</li>
              <li><strong>ECB：利上げは織り込み済み、焦点は来年</strong>：預金金利を2.50%から2.75%へ引き上げることはほぼ確実視され、市場は2027年半ばまでに計0.50%程度の利上げを見込んでいる。一方で、12/16（水）のユーロ圏PMI速報値は製造業・サービス業とも予想を下回り、コアインフレや賃金の伸びの鈍化と合わせて、利上げを一時止める根拠が強まっているとの指摘がある。22:45のラガルド総裁会見と新しいスタッフ見通しで追加利上げに慎重な姿勢が見えればユーロ売りが続く。ユーロドルは1.0663ドルと昨年3月以来、ユーロ円は173.00円と昨年10月以来の安値を付けた。</li>
              <li><strong>ドル円：162円台でも介入の理由付けは弱い</strong>：12/16（水）は161.69円から162.26円まで上げ、7/30以来の高値を更新した。ただユーロ円やポンド円は下げており、円だけが売られているわけではない。ドル高が押し上げている形のため、円買い介入の理由付けは弱いとの指摘があり、前回7月の介入水準である164円までは当局は動かないとの声も出ている。12/18（金）の日銀は1.50%への利上げが見込まれているが、市場の予想を超えるタカ派の内容は出にくいとされる。上は162.26円、下は161.69円が目安。</li>
              <li><strong>豪ドル・NZドル：NZのGDPは予想を下回り、豪は雇用統計</strong>：06:45のNZ第3四半期GDPは前期比+0.3%、前年比+1.7%と、いずれも予想を下回った。主要中銀が利上げ姿勢を続ける中で、RBAは当面の据え置きが見込まれ、豪ドルは12/16（水）に0.6402ドルと2025年8月以来の安値、豪ドル円は103.84円と年初来安値を付けた。09:30の豪雇用統計は新規雇用者数の予想が割れており（要確認）、前回の大幅減から戻らなければ豪ドル売りが進む。</li>
              <li><strong>米国：消費は底堅く、FRB高官は利上げ継続の姿勢</strong>：11月の小売売上高は前月比横ばいだったが、ガソリン価格の下落でガソリンスタンドの売上が減った影響が大きく、コントロールグループは+0.7%と予想を上回った。一方、12月のPMI速報値は製造業52.2、サービス業51.7と予想を大きく下回った。ボウマンFRB副議長は12/16（水）の講演で、インフレは想定より長引いており引き下げが最優先と述べた。ベッセント財務長官はFRBが過去のデータを重視し過ぎていると批判した。今日の米指標は小粒で、FRB理事の講演予定はない。</li>'''

MARKET_ENV = ('<strong>ドル指数</strong>：106.60（+0.88）と続伸し、一時106.65まで上げて昨年3月以来の高値を付けた。英欧の指標の弱さで欧州通貨が売られた。'
              '<strong>米国債利回り</strong>：2年債4.71%（+0.03）、10年債4.89%（+0.06）、30年債5.30%（+0.07）。10年債は一時4.911%と10日ぶりの高さ。原油高と株の反発で、安全資産としての米国債買いが引いた。'
              '<strong>欧州債</strong>：英10年債4.978%（+0.009）、独10年債3.108%（+0.001）とほぼ横ばい。'
              '<strong>原油</strong>：WTIは78.34ドル（+2.26ドル）と反発。ホルムズ海峡付近でタンカーへの攻撃が続き、イラク付近でもタンカー2隻が無人機の標的になった。戦略石油備蓄を含む米国の原油在庫は1983年以来の低水準まで減った。'
              '<strong>株式</strong>：ダウ47,916.42（+202.91）と6日ぶりに反発、S&amp;P500 6,974.08（+80.62）、ナスダック23,448.50（+342.07）。半導体株に買い戻しが入った。トランプ米大統領が中国への半導体輸出を増やす用意があると述べたことも支えになった。欧州株はそろって1%前後下げた。金は3,653.50ドル（-84.50ドル）とドル高で反落。'
              '<br><br><strong>政策金利（12/14確認・本日は前日値を引き継ぎ）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '12/16（水）にスウェーデン中銀は2.00%で据え置いた。次回会合はBOE・ECB 12/17（木）、日銀 12/18（金）、FRB・BOC 2027年1月。'
              '<br><br><strong>今週の残り：</strong> 18日 日本全国CPI（08:30）・日銀 金融政策決定会合の結果（昼ごろ）・植田総裁会見（15:30）。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア68・適（7位）。ADX41.1、5日ADR 71.6pips（5年比84%）、4H方向は下降。弱い英CPIで今日の英中銀の利上げの織り込みは75%程度。12/16（水）は1.2728ドルと昨年4月以来の安値。21:00の結果後、最初の30分足の向きを確かめ、下げなら15分足の戻りで陰線を待って売る。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア85・最適（1位）。ADX29.5、5日ADR 81.5pips（5年比122%）、4H方向は上昇。FRBの利上げ継続観測でドルが支えられる一方、原油の反発はカナダドルの支え。英中銀・ECBでドル全体が動く時間帯は、15分・30分足の押し目で陽線を確かめてから買う。原油が急伸する場面では買いを控える。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>EUR/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア68・適（6位）。ADX27.4、5日ADR 65.7pips（5年比96%）、4H方向は下降。12/16（水）は弱いPMIで1.0663ドルと昨年3月以来の安値。22:15のECBは利上げを織り込み済みで、22:45の会見で来年の利上げに慎重なら売り、前向きなら買い戻し。会見中は入らず、終了後の30分足で向きを確かめる。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア75・適（3位）。ADX48.8、5日ADR 56.1pips（5年比95%）、4H方向は下降。12/16（水）に0.6402ドルと2025年8月以来の安値。09:30の雇用統計後の最初の30分足を確かめ、15分・30分足の戻りで陰線を待って売る。安値圏での売りは追わない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/16 17:57 JST生成分のスコアを使用した。12/16のNY時間の値動きは反映されていない。'
             'USD/JPY（9位・見送り）は5日ADRが5年平均の58%と値幅が小さく、162円台の介入警戒と12/18の日銀を控えて外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-16 水'

REVIEW_LEAD = ('ドル円は東京朝に日経平均の大幅安を受けて161.69円まで下げたが、米長期金利の上昇と株価の下げ渋りで午後に162円台を回復した。'
               'ロンドンでは英CPIと英欧のPMIが軒並み予想を下回り、欧州通貨が売られてドル全面高となった。'
               'NYでは米PMIの悪化で一時161.83円まで下げたものの、米長期金利が上がるとドル買いが再開し、162.26円と7/30以来の高値を更新して162.18円で引けた。')

TOPICS = [
    ('【トピック1】ロンドン：英CPIと英欧PMIが予想を下回り、欧州通貨売り・ドル全面高（ユーロドル 安値1.0663ドル）',
     '11月の英CPIは前年比+3.6%と予想を下回り、前月比はマイナスに落ち込んだ。続く12月のPMI速報値は、ドイツ・ユーロ圏・英国のいずれも製造業とサービス業がそろって予想を下回った。'
     '英中銀とECBは12/17（木）に利上げするとみられているが、物価と景気が鈍れば来年も利上げを続けるのは難しい。'
     'FRBは利上げを続けるとの見方が強く、この方針の差からドルが買われた。ポンドドルは昨年4月以来、ユーロドルは昨年3月以来の安値まで下げ、ユーロ円やポンド円も売られた。'),
    ('【トピック2】NY：米PMIは急低下も、米長期金利の上昇でドル買い再開（ドル円 高値162.26円）',
     '11月の米小売売上高は前月比横ばいと予想どおりだった。ガソリン価格の下落でガソリンスタンドの売上が減った一方、それを除いた消費は伸びており、底堅さを示した。'
     'ただ12月のPMI速報値は製造業・サービス業とも予想を大きく下回り、ドルは一時売られた。'
     'その後、ホルムズ海峡付近でのタンカー攻撃で原油が反発し、米国株も下げ止まると、安全資産として買われていた米国債が売られて長期金利が上がり、ドルが買い戻された。'
     'ボウマンFRB副議長がインフレは想定より長引いているとの認識を示したことも、利上げ継続の見方を支えた。'),
    ('【トピック3】ドル円：7/30以来の高値でも介入への警戒は高まらず（ドル円 安値161.69円）',
     'ドル円は7月末の協調介入以来の高値圏にあるが、ユーロ円やポンド円は下げており、円だけが売られているわけではない。'
     'ドル高が押し上げている形のため、円買い介入の理由付けは弱いとの指摘が出た。投機筋の円の売り持ちが少なく介入の効果が出にくいとの見方や、前回7月の介入水準である164円までは当局は動かないとの声もある。'
     '12/18（金）の日銀も、市場の予想を超えるタカ派の内容は出にくいとされ、円の買い材料になっていない。'),
]

HANDOVER = ('本日（12/17木）への引継ぎ：昨日は、英欧の物価と景気の弱さで欧州通貨が売られ、ドルだけが買われた一日だった。ドル円は162.18円で引けた。'
            '今日の英中銀とECBの結果が、この欧州通貨売りを続けるか、巻き戻すかを決める。')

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
