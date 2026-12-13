# -*- coding: utf-8 -*-
"""FX日報 2026-12-14（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-14'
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

HERO_SUB = ('先週末12/11（金）のドル円は、FOMCと米CPIを終えた持ち高調整で160.96円まで下げたが、FRB高官のタカ派発言で買い戻され161.38円で週を終えた。'
            '今週は12/17（木）の英中銀・ECB、12/18（金）の日銀と利上げが続き、今日は08:50の日銀短観と22:30のカナダCPIが材料。')

SUMMARY_H3 = '原油安で米長期金利は下がったが、FRB高官は利上げに前向き。ドル円は161円台前半で、日欧英の利上げが続く週に入る'

SUMMARY_P = ('先週末は、原油の急落でインフレへの警戒が和らぎ米長期金利が下がった一方、FRB高官が相次いで追加利上げに前向きな発言をし、ドルの売りが続かなかった一日だった。'
             '今週の材料はこの綱引きに集まる。原油安が物価の見通しを押し下げれば米長期金利の低下でドルの上値は重くなり、12/15（火）22:30の米PPIや12/16（水）22:30の米小売売上高が強ければ1月の利上げの見方が固まってドルが買われる。'
             'ドル円は先週末の安値160.96円と高値161.71円の間にあり、今日は米国の主要指標がない。'
             '161.71円を超えても162.00円の手前では介入への警戒で上値が重く、15分・30分足で上ヒゲや陰線が出れば戻り売りを考える。'
             '160.96円を割れれば、12/10の東京の安値160.74円が次の目安になる。')

TOP_PAIR_H3 = 'USD/CAD 🇺🇸🇨🇦'
TOP_PAIR_P = ('4時間足デイトレ適性は1位（12/11 18:48時点、スコア79・適、ADX24.8、方向は上昇）。5日ADRは80.8pipsで5年平均の121%と、12ペアで最も値幅が広がっている。'
              '今日は22:30にカナダの11月CPIが出る。前月比の予想は-0.4%（前回+0.2%）。BOCは12/9に2.75%へ利上げし、利上げの区切りを示した。物価の伸びが予想より鈍ればカナダドル売り、強ければカナダドル買いで、4H上昇の流れに沿うのは前者になる。'
              '発表前は15分・30分足の押し目で陽線を待って買い、発表後は最初の30分足の向きを確かめてから入る。原油安はカナダドルの重しで、原油が戻す日は上昇の流れが鈍る。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('VIXは23.32（-2.67）と下がったが、警戒の目安の20を上回ったまま。先週はAI関連企業の資金調達難への懸念で世界的に株が売られ、12/11（金）の日経平均は2,000円を超えて下げた。'
          '原油はイスラエルの政権交代で中東の緊張が和らぐとの期待から急落し、WTIは一時75ドル台と8月以来の安値を付けた。'
          '米国のつなぎ予算は週末に成立し、政府機関の閉鎖は避けられた。'
          'ドル円は160円を超えた高値圏にあり、財務相・財務官の円安けん制が続く。今週は日欧英の中銀会合と米PPI・小売売上高が重なり、週後半ほど値が飛びやすい。')

KEY_COUNT = '5件'
KEY_P = ('日 日銀短観(08:50)、加 消費者物価指数(22:30)、加 製造業出荷(22:30)、米 ムサレム・セントルイス連銀総裁 発言(22:30)、豪 ケントRBA総裁補佐 発言(翌07:30)。'
         '米国の注目度の高い経済指標の発表はない。')

KEY_EVENTS_ITEMS = [
    '08:50 🇯🇵 日銀短観（第4四半期）',
    '22:30 🇨🇦 カナダ消費者物価指数（11月）',
    '22:30 🇨🇦 カナダ製造業出荷（10月）',
    '22:30 🇺🇸 ムサレム・セントルイス連銀総裁 発言',
    '翌07:30 🇦🇺 ケントRBA総裁補佐 発言',
]

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('06:30', '🇳🇿 NZ', 'BusinessNZサービス業PMI（11月）（発表済み・結果は要確認）', '低', '—', '51.7'),
    ('08:50', '🇯🇵 日', '日銀短観（第4四半期）大企業製造業業況判断', '◎', '+26', '+24'),
    ('08:50', '🇯🇵 日', '日銀短観（第4四半期）大企業製造業先行き（要確認）', '◎', '+23', '+21'),
    ('08:50', '🇯🇵 日', '日銀短観（第4四半期）大企業非製造業業況判断', '◎', '+35', '+35'),
    ('08:50', '🇯🇵 日', '日銀短観（第4四半期）大企業非製造業先行き（要確認）', '◎', '+29', '+30'),
    ('08:50', '🇯🇵 日', '日銀短観（第4四半期）大企業全産業設備投資計画（要確認）', '◎', '+11.5%', '+11.3%'),
    ('09:01', '🇬🇧 英', 'ライトムーブ住宅価格（12月）前月比', '×', '—', '-1.8%'),
    ('09:01', '🇬🇧 英', 'ライトムーブ住宅価格（12月）前年比（要確認）', '×', '—', '-0.2%'),
    ('13:30', '🇯🇵 日', '鉱工業生産（10月・確報値）前月比', '×', '—', '-1.6%（速報値）'),
    ('13:30', '🇯🇵 日', '鉱工業生産（10月・確報値）前年比', '×', '—', '-1.1%（速報値）'),
    ('13:30', '🇯🇵 日', '設備稼働率（10月）（要確認）', '低', '—', '+1.6%'),
    ('15:30', '🇮🇳 印', '卸売物価指数（11月）（要確認）', '低', '—', '12.07%（要確認）'),
    ('17:00', '🇨🇭 ス', 'SECO消費者信頼感指数（要確認）', '低', '-40', '-45'),
    ('18:03', '🇨🇳 中', 'マネーサプライM2（11月）前年比（発表日時は未定・要確認）', '低', '+7.1%', '+7.1%'),
    ('18:03', '🇨🇳 中', '人民元建て新規融資（11月）（発表日時は未定・要確認）', '低', '2,200億元', '-1,000億元'),
    ('19:30', '🇮🇳 印', '消費者物価指数（11月）前年比（要確認）', '低', '6.28%', '6.09%'),
    ('20:25', '🇧🇷 ブ', '週次景気動向調査（要確認）', '低', '—', '—'),
    ('22:30', '🇨🇦 加', '消費者物価指数（11月）前月比', '◎', '-0.4%', '+0.2%'),
    ('22:30', '🇨🇦 加', '消費者物価指数（11月）前年比（要確認）', '◎', '+2.6%', '+3.1%'),
    ('22:30', '🇨🇦 加', 'CPI中央値（11月）前年比（要確認）', '低', '2.1%', '2.0%'),
    ('22:30', '🇨🇦 加', 'CPIトリム平均値（11月）前年比（要確認）', '低', '1.9%', '1.8%'),
    ('22:30', '🇨🇦 加', 'CPI共通成分（11月）前年比（要確認）', '低', '2.6%', '2.5%'),
    ('22:30', '🇨🇦 加', '製造業出荷（10月）前月比', '△', '+2.2%（+2.0%の見方あり・要確認）', '±0.0%'),
    ('22:30', '🇺🇸 米', 'ムサレム・セントルイス連銀総裁 発言（投票権なし）', 'BB', '要人発言', '—'),
    ('23:30', '🇬🇧 英', 'CB景気先行指数（11月）前月比（要確認）', '低', '—', '-0.1%'),
    ('25:15', '🌐 G20', '20カ国・地域首脳会議（G20サミット、12/15まで）（時刻は要確認）', '低', '—', '—'),
    ('27:00', '🇧🇷 ブ', '貿易収支（週次）（要確認）', '低', '—', '+12.57億ドル'),
    ('翌07:30', '🇦🇺 豪', 'ケントRBA総裁補佐 発言', '△', '要人発言', '—'),
    ('未定', '🇪🇺 欧', 'EU外相理事会（要確認）', '低', '—', '—'),
    ('未定', '🌐 —', 'OPEC月報（要確認）', '低', '—', '—'),
]

POINTS_LIST = '''              <li>08:50 🇯🇵 日 日銀短観 大企業製造業業況判断 予想+26・前回+24（◎）</li>
              <li>08:50 🇯🇵 日 日銀短観 大企業非製造業業況判断 予想+35・前回+35（◎）</li>
              <li>22:30 🇨🇦 加 消費者物価指数（11月）前月比 予想-0.4%・前回+0.2%（◎）</li>
              <li>22:30 🇨🇦 加 製造業出荷（10月）前月比 予想+2.2%・前回±0.0%（△）</li>
              <li>22:30 🇺🇸 米 ムサレム・セントルイス連銀総裁 発言（投票権なし）（BB）</li>
              <li>翌07:30 🇦🇺 豪 ケントRBA総裁補佐 発言（△）</li>'''

OTHER_POINTS = '''              <li><strong>ドル円：160.96円と161.71円</strong>：先週末の安値は欧州序盤の160.96円、高値は東京の161.71円で、161.38円で週を終えた。今朝は161.30円台で小動き。上は12/10の高値161.72円と節目の162.00円、下は160.96円、その下は12/10の東京の安値160.74円が目安。今日は米国の主要指標がなく、15分・30分足でどちらかを抜けた方向についていく。ただ161円台後半では、財務相が「必要があればいつでも躊躇なく果断な措置を取る」、財務官が「行き過ぎた動きは当然是正される」と述べており、上値を追いかけない。</li>
              <li><strong>日銀短観：12/18の利上げの裏付け</strong>：08:50の短観は、大企業製造業の業況判断が+24から+26への改善が予想されている。日銀は12/18（金）の会合で1.25%から1.50%への利上げがほぼ確実視されている。市場の関心は来年の利上げのペースで、短観で企業の景況感や設備投資の強さが確かめられれば、来年の追加利上げの見方を通じて円買いが入る。今月利上げしても金融環境は緩和的だと示し、追加の余地を残すとの報道も先週末に出たが、ドル円の反応は小さかった。</li>
              <li><strong>原油急落とインフレの見通し</strong>：先週末のWTIは77.20ドル（-4.71ドル）と大きく下げた。イスラエルで12/10にアイゼンコット氏が新首相に就き、イランへの攻撃再開に慎重な姿勢を示すとみられているほか、米下院がイランとの戦争の終結を求める決議を可決した。米10年債の期待インフレ率は2.10%へ下がった。原油安が続けば米長期金利の低下を通じてドルの上値を抑え、カナダドルなど資源国通貨の重しにもなる。</li>
              <li><strong>今週の米指標：PPIと小売売上高</strong>：12/15（火）22:30の米PPIは前月比の予想が-0.2%（コア+0.2%）、12/16（水）22:30の小売売上高は前月比の予想が0.0%。FOMCは12/9に全会一致で4.00〜4.25%へ利上げし、来年も2回の追加利上げを示した。PPIや小売売上高が強ければ、1月の連続利上げの見方が固まりドル買いが進む。</li>
              <li><strong>12/17（木）の英中銀とECB</strong>：21:00の英中銀は4.00%から4.25%への利上げが見込まれるが、織り込みは7割台から9割弱と見方が分かれる。12/15（火）16:00の英雇用統計、12/16（水）16:00の英CPI（予想 前年比3.7%）で織り込みが動く。22:15のECBは預金金利を2.50%から2.75%へ上げる見通しで、ほぼ織り込み済み。原油やガスの値下がりで来年の利上げの見方は後退しており、ラガルド総裁の会見（22:45）で打ち止めの色が出ればユーロ売りになる。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：23.32（-2.67）。前日の急上昇から下げたが、20を上回ったまま。'
              '<strong>米国債利回り</strong>：10年債4.893%（-0.018）、2年債4.759%（+0.007）、30年債5.279%（-0.005）。原油安で長期債が買われ、10年債は一時4.85%台まで下げた。2年債は追加利上げの見方で底堅く、2-10年差は約+13bpへ縮んだ。'
              '<strong>ドルインデックス（DXY）</strong>：12/10（木）に104.44から105.76まで上げた後、12/11（金）のロンドンで105.08（-0.59）へ下げた（NYの終値は要確認）。世界的な株安で、ドル買いの持ち高を減らす動きが出た。'
              '<strong>金</strong>：NY金先物2月限は3,743.70ドル（-2.10）と小幅に続落。アジア株安で一時3,660ドル台まで売られた後、米長期金利の低下で買い戻された。'
              '<strong>原油</strong>：WTI 1月限は77.20ドル（-4.71、-5.75%）と3日続落。中東の緊張が和らぐとの期待と供給過剰への懸念で、一時75.60ドル台と8月以来の安値を付けた。'
              '<strong>株式</strong>：ダウ48,993.88ドル（-154.71）と3日続落、ナスダック23,587.96（+253.62）は前日の急落から反発。CME日経平均先物は58,680円（大証の通常取引の終値比+920円）。'
              '<br><br><strong>政策金利（12/14確認）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％（主要リファイナンス金利2.65％）、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '次回会合はBOE・ECB 12/17（木）、日銀 12/18（金）、FRB・BOC 2027年1月。'
              '<br><br><strong>今週の焦点：</strong> 14日 日銀短観（08:50）・加CPI（22:30）、15日 中国の主要経済指標（11:00）・英雇用統計（16:00）・米PPI（22:30）、'
              '16日 ユーロ圏・英・米のPMI速報値・英CPI（16:00）・米小売売上高（22:30）、17日 NZ第3四半期GDP（06:45）・豪雇用統計（09:30）・英中銀（21:00）・ECB（22:15、ラガルド総裁会見22:45）、'
              '18日 日本全国CPI（08:30）・日銀（昼ごろ）・植田総裁会見（15:30）。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア79・適（1位）。ADX24.8、5日ADR 80.8pips（5年比121%）、4H方向は上昇。22:30のカナダCPIが今日の山場。発表前は15分・30分足の押し目で陽線を待って買い、発表後は最初の30分足の向きを確かめる。CPIが予想を上回ってカナダドルが買われ、4Hの上昇の流れが崩れる日は見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア71・適（2位）。ADX35.2と12ペアで2番目に強いトレンド、5日ADR 96.8pips（5年比89%）、4H方向は上昇。12/17のECBは利上げがほぼ織り込み済みで、原油・ガス安で来年の利上げの見方は後退している。押し目で陽線が出てから買うが、ECBの打ち止め観測が強まりユーロが売られる日は押し目が深くなる。翌07:30のケントRBA総裁補佐の発言も豪ドルを動かす。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア70・適（3位）。ADX35.3と12ペアで最も強いトレンド、5日ADR 51.6pips（5年比87%）、4H方向は下降。12/11の東京では0.6484ドルまで下げて前日安値を割った。FRBの追加利上げの見方と株安が豪ドルの重し。15分・30分足で戻りの陰線を待って売る。値幅は細めで、利益の目標は小さく置く。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア47・見送り（8位）。ADX26.3、5日ADR 72.7pips（5年比65%）、4H方向は上昇。先週末は160.96〜161.71円で動き、161.38円で引けた。上は161.71円と162.00円、下は160.96円と160.74円が目安。介入への警戒と12/18の日銀を控え、範囲を抜けるまでは手を出さない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/11 18:48 JST生成分のスコアを使用した。12/11のNYの値動きは反映されていない。'
             'USD/CHF（4位）とEUR/USD（5位）はドルの方向が同じでUSD/CAD・AUD/USDと値動きが重なるため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-11 金'

REVIEW_LEAD = ('ドル円は161.62円で始まり、東京では株の全面安による円買いを、追加利上げの見方によるドル買いが上回って161.71円まで上げた。'
               'ロンドンではFOMCとCPIを終えたドル買いの持ち高が減らされ、160.96円まで下げた。NYではFRB高官のタカ派発言で買い戻され、161.38円で週を終えた。')

TOPICS = [
    ('【トピック1】東京：株は全面安でも、ドル買いが円買いを上回る（ドル円 高値161.71円）',
     '日経平均が2,000円を超えて下げ、アジア株もハイテク株を中心に全面安になった。過剰なAI投資への警戒と、米国の利上げによる景気の悪化への懸念が重なった。'
     '株安で円も買われたが、米国の利上げが続くとの見方から、ドルは逃げ先としても買われた。'
     '財務相と財務官が円安をけん制したものの、動きの中心はドルで、円だけが売られているわけではないため、発言への反応は小さかった。'),
    ('【トピック2】ロンドン：週末前の持ち高調整でドル売り、英GDPは横ばい（ドル円 安値160.96円）',
     'FOMCとCPIを終え、週末を前にドル買いの持ち高を減らす動きが広がり、ドル指数は105.08へ下げた。ドル円は欧州序盤に一時161円を割り込んだ。'
     'ユーロドルは1.0850ドル、ポンドドルは1.2970ドル付近まで買い戻された。'
     '英国の10月の月次GDPは前月比0.0%と予想の+0.1%を下回り、ポンドの戻りを抑えた。'),
    ('【トピック3】NY：原油急落で長期金利は低下、それでもFRB高官の発言でドル買い戻し（ユーロドル 安値1.0771ドル）',
     'イスラエルの政権交代で中東の緊張が和らぐとの期待が広がり、WTIは一時75.60ドル台まで下げた。インフレへの警戒が和らいで米10年債利回りは一時4.85%台へ下がった。'
     'ところが、ウォラーFRB理事は今回の金利見通しがタカ派のシグナルを送っていると述べ、グールズビー・シカゴ連銀総裁もインフレがいくつか好ましくない方向に進んでいると指摘した。'
     'クックFRB理事は少なくともあと2〜3回の利上げが必要と述べた（要確認）。'
     '利上げが続くとの見方が残ったことで、ドル円は161.43円付近まで戻し、ユーロドルは1.0771ドル付近まで下げた。'
     '原油安は長期金利を下げたが、政策金利の見通しを動かすほどではなかった。'),
]

HANDOVER = ('本日（12/14月）への引継ぎ：先週末は、持ち高調整のドル売りが出ても、FRB高官のタカ派発言でドルの下げが160.96円で止まった一日だった。'
            'ドル円は161.38円、ユーロドルは1.0785ドル、ユーロ円は174.03円、ポンドドルは1.2916ドル、ポンド円は208.53円、豪ドル円は105.27円、ドルスイスは0.8626フランで週を終えた。'
            '週明けの早朝はドル円が161.30円台、ユーロドルが1.0790ドル付近で小動き。')

# 中銀ファンダメンタルズ（週次更新）
FUND = [
    ('FRB', '🇺🇸 USD', '4.00–4.25%', 'var(--red)', 'タカ派（1月の連続利上げを7〜8割織り込み）',
     '12/9のFOMCで全会一致で0.25%利上げし、4.00〜4.25%とした。2027年末の金利見通しの中央値は4.625%で、来年も2回の追加利上げを示した。11月CPIは総合が前年比+3.7%、コアが+2.9%と高い伸びが続き、1月の連続利上げは7〜8割織り込まれている。'
     '12/11にはウォラー理事が金利見通しはタカ派のシグナルを送っていると述べ、グールズビー・シカゴ連銀総裁はインフレがいくつか好ましくない方向に進んでいると指摘した。一方で原油の急落で期待インフレ率は下がっている。'
     'FRBは準備預金の管理を目的とした短期国債の購入を再開した。今週は12/15のPPI、12/16の小売売上高が1月の利上げの見方を左右する。'),
    ('日銀', '🇯🇵 JPY', '1.25%', 'var(--blue)', 'タカ派（12/18に1.50%への利上げがほぼ確実視）',
     '無担保コール翌日物の誘導目標は1.25%、次回会合は12/17〜18で、結果は12/18（金）昼ごろ、植田総裁の会見は15:30。1.50%への利上げはほぼ完全に織り込まれ、焦点は来年の利上げのペースと最終到達点に移っている。'
     '総裁会見で来年中の2.0%への到達を意識させれば、日米の金利差が縮むとの見方で円買いになる。今日は日銀短観、12/18には全国CPIが出る。ドル円が161円台にあり、財務相・財務官は円安へのけん制を続けている。'),
    ('ECB', '🇪🇺 EUR', '2.50%', 'var(--red)', 'タカ派だが打ち止め観測も（12/17に2.75%への利上げを織り込み）',
     '預金ファシリティ金利は2.50%（主要リファイナンス金利2.65%）、次回理事会は12/17（声明22:15、ラガルド総裁の会見22:45）。2.75%への利上げはほぼ織り込み済み。'
     'ただ原油や天然ガスの値下がりで来年の利上げの見方は後退し、来年末までの利上げの織り込みは42bpにとどまる。今回で利上げを打ち止めにするとの予想も一部にある。同時に出るスタッフ経済見通しと会見が、来年の利上げに含みを残すかどうかでユーロの方向が決まる。'),
    ('BOE', '🇬🇧 GBP', '4.00%', 'var(--red)', 'タカ派（12/17の利上げ観測、ただし織り込みは7〜9割と割れる）',
     '11/5に4.00%へ利上げし、次回は12/17（21:00）。4.25%への利上げが見込まれるが、織り込みは7割台から9割弱と見方が分かれ、据え置きの余地が残る。'
     '10月の月次GDPは前月比0.0%と予想を下回り、エネルギー価格の下落で英2年債利回りは一時4.73%まで下げた。一方で来年は3中銀の中で最もタカ派の政策が意識されている。12/15の雇用統計と12/16のCPI（予想 前年比3.7%）が利上げの見方を左右する。'),
    ('RBA', '🇦🇺 AUD', '4.85%', 'var(--red)', 'タカ派寄り（12/8は据え置き）',
     '11/3に4.85%へ利上げした後、12/8の会合では据え置き、声明で一定期間の引き締めが適切だと示した。次回は2027年2月（日程は要確認）。今日は翌07:30にケントRBA総裁補佐が話し、12/17（木）09:30には豪11月雇用統計（予想 +2.05万人、失業率4.9%）が出る。'
     '投機筋の豪ドルの売り越しは減ったが、FRBの追加利上げの見方と株安が豪ドルの重しになっている。'),
    ('RBNZ', '🇳🇿 NZD', '3.00%', 'var(--red)', 'タカ派（12/9に3.00%へ利上げ）',
     '9月に2.75%へ利上げした後、12/9の会合でさらに0.25%上げて3.00%とし、2027年初めの追加利上げを示唆した。次回は2027年2月（日程は要確認）。12/17（木）06:45には第3四半期GDP（予想 前期比+0.5%、前回+0.2%）が出る。'
     'NZドルドルは4H方向が下降で、FRBの利上げ観測によるドル高が続いている。'),
    ('BOC', '🇨🇦 CAD', '2.75%', 'var(--muted)', '中立へ（12/9に2.75%へ利上げ、総裁は中立金利の推計レンジの中央に達したと発言）',
     '10/28に2.50%へ利上げした後、12/9にさらに0.25%上げて2.75%とした。マックレム総裁は中立金利の推計レンジの中央に達したと述べ、利上げの区切りを示した。次回は2027年1月。今日22:30の11月CPIは前月比-0.4%（前回+0.2%）と下落が予想されている。'
     '物価の伸びが鈍れば据え置きが続くとの見方でカナダドル売り、強ければ追加利上げの見方が戻りカナダドル買い。原油の急落はカナダドルの重しになる。投機筋のカナダドルの売り越しは増えた。'),
    ('SNB', '🇨🇭 CHF', '0.00%', 'var(--muted)', '中立（12/10据え置き、フラン高には介入で対応）',
     '2025年6月に0.00%へ下げて以降据え置き、12/10の会合でも0.00%を維持した。必要に応じて為替市場に積極的に介入する用意があると改めて示した。'
     'ECBの利上げとの差でフランは売られやすく、ドルスイスは12/11に0.8630フランまで上げ、0.8626フランで引けた。'),
]

fund_rows = '\n'.join(f'''            <tr>
              <td>{b}</td><td>{c}</td><td><strong>{r}</strong></td>
              <td style="color:{col};">{s}</td>
              <td style="font-size:12px;">{bg}</td>
            </tr>''' for b, c, r, col, s, bg in FUND)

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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、25:15は12/15火01:15、27:00は12/15火03:00、翌07:30は12/15火07:30）。冬時間のため米東部時間+14時間で換算。06:30の項目は本稿作成時点で発表済み。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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

# 6-3b 用に前日振り返り・一言まとめの本文を書き出す
import re
mine = '\n'.join([SUMMARY_H3, SUMMARY_P, REVIEW_LEAD] + [t + '\n' + b for t, b in TOPICS] + [HANDOVER])
with open('/tmp/mine.txt', 'w', encoding='utf-8') as f:
    f.write(mine)
print(f'reports/{TODAY}.html written ({len(html)} chars)')
