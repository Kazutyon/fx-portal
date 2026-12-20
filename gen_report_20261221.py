# -*- coding: utf-8 -*-
"""FX日報 2026-12-21（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-21'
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

HERO_SUB = ('先週末12/18（金）は日銀が1.50%へ利上げしたが、植田総裁が次の利上げの時期に踏み込まず、ドル円は160.78円から161.78円へ戻して週を終えた。'
            '今週はクリスマス週で取引が薄く、山場は12/23（水）22:30の米PCE価格指数。今日は米国の主要指標がない。')

SUMMARY_H3 = '日銀は利上げしても円は買われず、FRBとの温度差でドル高が続いたまま、薄商いのクリスマス週に入る'

SUMMARY_P = ('先週末は、日銀が予想どおり利上げしたのに、円がほとんど買われなかった一日だった。'
             '植田総裁は利上げを続ける方向は示したが、時期やペースは「予断を持っていない」と述べ、市場が期待したほど次の利上げを急ぐ姿勢は見えなかった。'
             '一方で米国ではNY連銀総裁がさらなる引き締めが必要と述べ、利上げを急ぐFRBと慎重な日銀の差が、円売りとドル買いを支えている。'
             '今週の材料はこの差が縮むか広がるかに集まる。12/23（水）22:30の米コアPCEが予想の前月比+0.2%を上回れば1月の連続利上げの見方が固まってドル買い、下回ればクリスマス前の持ち高整理でドル売りが出る。'
             '12/24（木）の植田総裁の講演で次の利上げの時期に触れれば円買いになる。'
             '今日は米国の主要指標がなく、市場参加者も少ないため、値が薄いところで急に振れる動きに気をつける。')

TOP_PAIR_H3 = 'GBP/USD 🇬🇧🇺🇸'
TOP_PAIR_P = ('4時間足デイトレ適性は3位（12/18 07:56時点、スコア76・適）。ADX45.3は12ペアで最も強いトレンドで、方向は下降。5日ADRは82.3pipsで5年平均の96%。'
              'ポンドは年間で最も成績の悪い通貨になる見通しで、英中銀が12/17に予想外の据え置きを決め、英国の物価と賃金の伸びが鈍っていることが重しになっている。'
              'FRBは利上げを続ける見方が強く、金利の差でドル買い・ポンド売りが進みやすい。'
              '12/22（火）16:00には英第3四半期GDP確報値が出る（時刻は要確認）。15分・30分足で戻りの陰線を待って売る。'
              'ただ英中銀の2月の利上げ観測でポンドはユーロに対しては買われており、ドルが売られる日は戻りが大きくなる。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('VIXは17.39（-2.99）と2日続けて下がり、警戒の目安の20を下回った。米国株は12/17・12/18と大きく上げ、ダウは49,574.63ドル（+600.84）。'
          '一方でクリスマス週は参加者が少なく、12/24（木）は米国の株・債券市場が短縮取引、12/25（金）は日本以外のほとんどの市場が休場になる。'
          'ドル円は160円を超えた高値圏にあり、取引が薄いなかで介入への警戒が続く。'
          'トランプ大統領はイランへの対応をイスラエルの新首相との会談の後で判断すると述べており、会談の結果で原油が動く（会談の日程は要確認）。')

KEY_COUNT = '5件'
KEY_P = ('豪 民間部門信用(09:30)、中 ローンプライムレート(10:00)、英 CBI流通取引調査(20:00)、米 シカゴ連銀全米活動指数(22:30)、ユーロ圏 消費者信頼感指数(24:00)。'
         '米国の注目度の高い経済指標の発表はない。FRB高官の講演の予定もない。')

KEY_EVENTS_ITEMS = [
    '09:30 🇦🇺 豪 民間部門信用（11月）',
    '10:00 🇨🇳 中 ローンプライムレート（1年・5年）',
    '20:00 🇬🇧 英 CBI流通取引調査（12月）',
    '22:30 🇺🇸 米 シカゴ連銀全米活動指数（11月）',
    '24:00 🇪🇺 ユーロ圏 消費者信頼感指数・速報値（12月）',
]

CAL = [
    ('未定', '🇯🇵 日', '月例経済報告（12月）（時刻は要確認）', '低', '—', '—'),
    ('09:30', '🇦🇺 豪', '民間部門信用（11月）前月比', '△', '+0.4%', '+0.4%'),
    ('09:30', '🇦🇺 豪', '民間部門信用（11月）前年比（要確認）', '△', '—', '+8.1%'),
    ('10:00', '🇨🇳 中', '1年物ローンプライムレート', '低', '3.00%', '3.00%'),
    ('10:00', '🇨🇳 中', '5年物ローンプライムレート', '低', '3.50%', '3.50%'),
    ('11:00', '🇳🇿 NZ', 'クレジットカード支出（11月）前年比（要確認）', '低', '—', '5.0%'),
    ('16:02', '🇨🇳 中', '対内直接投資（11月）年初来前年比（時刻は要確認）', '低', '—', '-2.4%'),
    ('20:00', '🇩🇪 独', '独連銀月報（要確認）', '低', '—', '—'),
    ('20:00', '🇬🇧 英', 'CBI流通取引調査（12月）', '×', '+8（要確認）', '+9'),
    ('20:25', '🇧🇷 ブ', '週次景気動向調査（要確認）', '低', '—', '—'),
    ('20:30', '🇮🇳 印', 'インフラ産業8業種生産高（11月）（要確認）', '低', '—', '10.9%'),
    ('22:30', '🇺🇸 米', 'シカゴ連銀全米活動指数（11月）', 'C', '±0.00', '-0.06'),
    ('24:00', '🇪🇺 欧', 'ユーロ圏 消費者信頼感指数・速報値（12月）', '低', '-17（要確認）', '-16.9'),
    ('27:00', '🇧🇷 ブ', '貿易収支（週次）（要確認）', '低', '—', '+14.59億ドル'),
    ('未定', '🇪🇺 欧', 'レーンECB専務理事 講義（時刻・内容は要確認）', '低', '要人発言', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:00は12/22火00:00、27:00は12/22火03:00）。冬時間のため米東部時間+14時間で換算。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、今週（12/21〜12/25）のFRB高官の講演・証言の予定はない。')

POINTS_LIST = '''              <li>09:30 🇦🇺 豪 民間部門信用（11月）前月比 予想+0.4%・前回+0.4%（△）</li>
              <li>10:00 🇨🇳 中 1年物・5年物ローンプライムレート 予想3.00%・3.50%（据え置き予想）</li>
              <li>20:00 🇬🇧 英 CBI流通取引調査（12月）前回+9（×）</li>
              <li>22:30 🇺🇸 米 シカゴ連銀全米活動指数（11月）予想±0.00・前回-0.06（C）</li>
              <li>24:00 🇪🇺 ユーロ圏 消費者信頼感指数・速報値（12月）前回-16.9</li>'''

OTHER_POINTS = '''              <li><strong>ドル円：160.78円と161.88円</strong>：先週末は日銀の利上げで160.78円まで下げた後、植田総裁の会見を境に買い戻され、NYで161.88円まで上げて161.78円で引けた。今朝は161.69円付近と小安い。上は先週末の高値161.88円と節目の162.00円、その上は12/17の高値162.26円、下は12/18の安値160.78円が目安。年内の主要中銀の会合を終え、日米の金利差を意識した押し目買いが入りやすいが、162円台では介入への警戒で上値が重い。取引が薄い週なので、15分・30分足で162.00円の手前の上ヒゲや陰線を確かめずに上を追わない。</li>
              <li><strong>日銀は利上げしても円は買われず</strong>：日銀は12/18に1.25%から1.50%へ利上げした。投票は7対2で、浅田・佐藤両審議委員が据え置きを主張した。植田総裁は「方向感としては引き続き金利を引き上げていくのが適切」と述べた一方、「利上げのタイミングやペースは予断を持っていない」とした。短期金融市場の4月までの追加利上げの織り込みは90%と、会合前より下がった。日本の実質金利は他の先進国より大きく低く、利上げしても円が買われにくい。12/23（水）08:50に10月会合の議事要旨、12/24（木）に植田総裁の講演（時刻は要確認）、12/25（金）08:30に12月の東京都区部CPIが出る。東京のコアCPIは前年比+3.2%（前回+2.9%）と3%台への加速が予想され、強ければ追加利上げの見方で円買いになる。</li>
              <li><strong>12/23（水）22:30の米PCE価格指数が今週の山場</strong>：11月のコアPCEは前月比+0.2%（前回+0.3%）の予想。11月の米CPIは予想どおりだったが、PPIのコアは前月比+0.4%と予想の+0.2%を上回っており、PCEへの波及が焦点。コアが+0.3%前後に高止まりすれば1月の連続利上げの見方が固まってドル買い、予想を下回ればクリスマス前の持ち高整理でドル売りになる。同時刻に米第3四半期GDP確報値（予想 前期比年率+4.3%）と耐久財受注、12/23（水）00:00に12月の消費者信頼感指数（予想101.6、前回103.3）が出る。</li>
              <li><strong>ユーロとポンドの重し</strong>：ユーロドルは12/18に1.0664ドルまで下げ、12/16に付けた1年9か月ぶりの安値1.0663ドルに迫った。ECBは12/17に預金金利を2.75%へ上げたが、ラガルド総裁にとって最後の利上げで、後任のデコス氏はハト派寄りとみられ、これ以上の利上げは難しいとの見方が出ている。ポンドは英中銀の据え置きで年間で最も成績の悪い通貨になる見通し。FRBとの政策の差で、ユーロドルとポンドドルは戻り売りが続きやすい。</li>
              <li><strong>今週の休場と短縮取引</strong>：今日は主要市場の休場はない。12/24（木）は米国の株式市場が日本時間27:00までの短縮取引、ドイツは休場。12/25（金）は日本以外のほとんどの市場がクリスマスで休場。12/28（月）は日本と米国以外の複数の市場が振替休場。週の後半ほど取引が薄くなり、指標の結果で値が飛びやすい。</li>'''

MARKET_ENV = ('<strong>VIX</strong>：17.39（-2.99）。米国株の続伸で2日続けて下げ、20を下回った。'
              '<strong>米国債利回り</strong>：10年債4.98%（+0.01）、2年債4.82%（前日比は要確認）、30年債5.37%（+0.01）。ミシガン大学消費者信頼感指数の上振れとNY連銀総裁の引き締め発言で、2年債は高い水準を保った。'
              '<strong>ドルインデックス（DXY）</strong>：106.29（+0.25）。NYで一時106.47まで上げた。日銀の利上げで東京では下げたが、FRBの利上げが当面続くとの見方で買い戻された。'
              '<strong>金</strong>：NY金先物2月限は3,675.10ドル（-59.50）と反落。消費者信頼感指数の上振れでドルが買われ、一時3,645ドル台まで売られた。'
              '<strong>原油</strong>：WTI 2月限は81.05ドル（+0.14）と小幅に3日続伸。中東情勢への警戒で一時82ドル台に上げたが、米国の掘削リグ数の増加で上値は抑えられた。'
              '<strong>株式</strong>：ダウ49,574.63ドル（+600.84）、ナスダック24,888.17（+468.00）、S&amp;P500 7,301.33（+104.73）。日経平均は60,482.35円（+716.39）、CME日経平均先物は61,410円。'
              '<br><br><strong>政策金利（12/21確認）：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％（主要リファイナンス金利2.90％）、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '今週は主要中銀の会合はない。次回は日銀 1/22（木）、FRB・BOC 1月下旬、ECB・BOE 2/4（水）。'
              '<br><br><strong>今週の焦点：</strong> 22日 豪RBA議事要旨・英第3四半期GDP確報値（16:00、時刻は要確認）、23日 米消費者信頼感指数（00:00）・日銀議事要旨（08:50、10月分）・米PCE価格指数・米GDP確報値・加GDP（22:30）、'
              '24日 植田総裁講演（時刻は要確認）・米新規失業保険申請件数（22:30）・米株は短縮取引、25日 東京都区部CPI（08:30）・日本以外のほとんどの市場が休場。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>GBP/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア76・適（3位）。ADX45.3と12ペアで最も強いトレンド、5日ADR 82.3pips（5年比96%）、4H方向は下降。英中銀の据え置きと英国の物価・賃金の伸びの鈍化でポンドは売られやすく、FRBとの政策の差がドル買いを支える。15分・30分足で戻りの陰線を待って売る。12/22（火）の英GDP確報値の前後は値が飛ぶ。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア78・適（1位）。ADX27.8、5日ADR 75.9pips（5年比114%）、4H方向は上昇。BOCは12/9の利上げで区切りを示し、FRBとの差でドル買い・カナダドル売りが続いている。12/18はカナダの小売売上高が予想ほど悪くなくカナダドルが買われた。押し目で陽線が出てから買う。12/23（水）22:30のカナダGDPと米PCEが重なる時間は値が荒れる。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア70・適（5位）。ADX43.4と強いトレンド、5日ADR 78.6pips（5年比88%）、4H方向は下降。ただ12/18は日銀後の円売りで104.02円から104.70円まで戻し、104.49円で引けた。104.80円付近の売りが上値を抑えており、戻りが止まった所で陰線を待って売る。12/22（火）の豪RBA議事要旨で豪ドルが動く。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア40・見送り（11位）。ADX30.1、5日ADR 63.5pips（5年比57%）、4H方向はレンジ。先週末は160.78〜161.88円で動き、161.78円で引けた。上は161.88円と162.00円、下は160.78円が目安。介入への警戒と薄商いで、範囲を抜けるまでは手を出さない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/18 07:56 JST生成分のスコアを使用した。12/18の日銀会合以降の値動きは反映されていない。'
             'USD/CHF（2位）とEUR/USD（4位）は4H方向がレンジのため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-18 金'

REVIEW_LEAD = ('ドル円は161.52円で始まり、東京では日銀の会合を前に円が買われ、利上げの発表と植田総裁の会見を待つ午後に160.78円まで下げた。'
               '会見で次の利上げの時期が示されないと買い戻しが入り、ロンドンで161円半ばに戻した。NYでは米国の消費者の景況感の改善とNY連銀総裁の発言でドル買いが続き、161.88円まで上げて161.78円で週を終えた。')

TOPICS = [
    ('【トピック1】日銀は1.50%へ利上げ、それでも円が買われなかった理由（ドル円 安値160.78円）',
     '日銀は政策金利を1.25%から1.50%へ上げた。利上げはほぼ織り込まれており、市場が見ていたのは来年の利上げのペースだった。'
     '投票は7対2で、ハト派の浅田・佐藤両審議委員が据え置きを主張した。両委員も賛成すればさらに円が買われるとの見方もあったが、そうはならなかった。'
     '植田総裁は利上げを続ける方向は示したものの、時期やペースは「予断を持っていない」と述べ、市場の期待ほどタカ派ではなかった。'
     '4月までの追加利上げの織り込みは90%と会合前より下がり、円買いは続かなかった。日本の実質金利が他の先進国より大きく低いことも、利上げで円が買われにくい理由として意識されている。'),
    ('【トピック2】NY：米国の景況感の改善とFRB高官の発言でドル買い（ユーロドル 安値1.0664ドル）',
     '12月のミシガン大学消費者信頼感指数の確報値は56.4と、速報値55.7と予想55.8を上回り、2月以来の高さになった。'
     '1年先の期待インフレ率は3.5%と2月以来の低さで、原油安が物価の見通しを押し下げている。'
     'ウィリアムズNY連銀総裁は、AI関連の投資の急増が需要を押し上げて物価の上昇圧力を生んでいるとして、金融政策をさらに引き締める必要があるとの考えを示した。'
     'FRBの利上げが当面続くとの見方が強まり、ドル指数は106.47まで上げ、ユーロドルは12/16の1年9か月ぶりの安値1.0663ドルに迫った。'
     'ECBは12/17の利上げがラガルド総裁にとって最後で、後任のデコス氏のもとではこれ以上の利上げは難しいとの見方もユーロの重しになった。'),
]

HANDOVER = ('本日（12/21月）への引継ぎ：先週末は、日銀が利上げしても円買いが続かず、FRBとの政策の差でドル高に戻った一日だった。'
            'ドル円は161.78円で週を終え、週明けの早朝は161.69円付近と小安い。')

FUND = [
    ('FRB', '🇺🇸 USD', '4.00–4.25%', 'var(--red)', 'タカ派（12/9に利上げ・1月の連続利上げの見方が強い・次回1月下旬）',
     '12/9のFOMCで全会一致で0.25%利上げし、4.00〜4.25%とした。2027年末の金利見通しの中央値は4.625%で、来年も追加利上げを示した。'
     '12/18にはウィリアムズNY連銀総裁が、AI関連投資の急増が物価の上昇圧力を生んでいるとして、さらなる引き締めが必要との考えを示した。'
     '11月CPIは予想どおりだったが、PPIのコアは前月比+0.4%と予想を上回った。12/23（水）22:30の11月のコアPCE（予想 前月比+0.2%）が1月の利上げの見方を左右する。FOMC議事要旨（12/8〜9分）は12/31（木）04:00。'),
    ('日銀', '🇯🇵 JPY', '1.50%', 'var(--blue)', 'タカ派寄り（12/18に1.50%へ利上げ・7対2・次回1/22）',
     '12/18の会合で1.25%から1.50%へ利上げした。投票は7対2で、浅田・佐藤両審議委員が据え置きを主張した。声明は緩和的な金融環境が続くとし、追加利上げの方針を維持した。'
     '植田総裁は「方向感としては引き続き金利を引き上げていくのが適切」とした一方、時期やペースは「予断を持っていない」と述べた。短期金融市場の4月までの追加利上げの織り込みは90%と会合前より下がった。'
     '11月の全国コアCPIは前年比+2.6%と予想どおりで、10月の+2.2%から伸びが加速した。今週は12/23（水）08:50の議事要旨（10月分）、12/24（木）の総裁講演、12/25（金）08:30の東京都区部CPIが材料。'),
    ('ECB', '🇪🇺 EUR', '2.75%', 'var(--muted)', 'タカ派から打ち止めへ（12/17に預金金利2.75%へ利上げ・次回2/4）',
     '12/17に預金ファシリティ金利を2.50%から2.75%へ上げた（主要リファイナンス金利2.90%）。2027年のインフレ見通しは引き上げた。'
     '声明にはタカ派・ハト派の両方の文言が入り、全体では中立的だった。ラガルド総裁にとって最後の利上げで、後任のデコス氏はハト派寄りとみられている。'
     '預金金利はすでに中立金利を上回るとの指摘があり、労働市場の軟化や物価の広がりが見られないことから、追加利上げは難しいとの見方が出ている。ユーロドルは1年9か月ぶりの安値圏にある。'),
    ('BOE', '🇬🇧 GBP', '4.00%', 'var(--red)', 'タカ派寄り（12/17は予想外の据え置き・2月の利上げを示唆・次回2/4）',
     '11/5に4.00%へ利上げした後、12/17は利上げ予想に反して据え置いた。投票は据え置き5対利上げ4で、2月の利上げを示唆した。'
     '2月の利上げ観測でユーロに対してはポンドが買われているが、英国の物価と賃金の伸びが鈍り、短期金融市場は追加利上げの見方を弱めている。ポンドは年間で最も成績の悪い通貨になる見通し。12/22（火）に第3四半期GDP確報値が出る。'),
    ('RBA', '🇦🇺 AUD', '4.85%', 'var(--red)', 'タカ派（12/8は据え置き・次回2/9）',
     '11/3に4.85%へ利上げした後、12/8は据え置き、声明で一定期間の引き締めが適切だと示した。12/22（火）に12月会合の議事要旨が出る（時刻は要確認）。'
     '投機筋（レバレッジド・ファンズ）の豪ドルの持ち高は売り越しから買い越しに転じた。FRBの追加利上げの見方によるドル高が豪ドルドルの重しになっている。'),
    ('RBNZ', '🇳🇿 NZD', '3.00%', 'var(--red)', 'タカ派（12/9に3.00%へ利上げ・次回2/10）',
     '12/9に0.25%利上げして3.00%とし、2027年初めの追加利上げを示唆した。NZドルドルは0.53ドル台と下降の流れが続き、FRBとの政策の差によるドル高が重しになっている。'),
    ('BOC', '🇨🇦 CAD', '2.75%', 'var(--muted)', '中立（12/9に2.75%へ利上げ・利上げの区切りを示唆・次回1月下旬）',
     '12/9に0.25%上げて2.75%とし、マックレム総裁は中立金利の推計レンジの中央に達したと述べた。10月の小売売上高は前月比-1.0%と3か月ぶりに減ったが、予想ほど悪くなかった。'
     '12/23（水）22:30の10月GDP（予想 前月比+0.2%、前回-0.3%）と、同日公表予定の12月会合の議事要旨が材料。投機筋のカナダドルの売り越しは増えている。'),
    ('SNB', '🇨🇭 CHF', '0.00%', 'var(--muted)', '中立（12/10据え置き・フラン高には介入で対応・次回3/18）',
     '2025年6月に0.00%へ下げて以降据え置き、12/10の会合でも0.00%を維持し、必要に応じて為替市場に介入する用意を示した。'
     'ドルスイスは12/18に0.87フラン付近まで上げた。FRBとの金利の差でフランは対ドルで売られやすい。'),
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">{CAL_NOTE}</p>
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
