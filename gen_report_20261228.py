# -*- coding: utf-8 -*-
"""FX日報 2026-12-28（月）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-28'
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

# 12/25の終値（NY時間の引け）
UJ = '161.93'

HERO_SUB = (f'先週末12/25（金）のドル円は162.07円まで上げたが、介入への警戒で押し戻され、{UJ}円で引けた。'
            '今日の材料は08:50の日銀「主な意見」。英国・カナダ・オーストラリア・ニュージーランドが休場で、参加者は少ないままになる。')

SUMMARY_H3 = '08:50の日銀「主な意見」が円の向きを決める。利上げを急ぐ声が多ければ円買い'

SUMMARY_P = ('「主な意見」は、12/18に利上げを決めた会合で委員が何を話したかをまとめた文書である。'
             '市場が知りたいのは、次の利上げを急いでいる委員がどれだけいるかだ。3月の利上げの見方は約7割で、まだ固まっていない。'
             '早い利上げを求める意見が並べば円が買われ、これまでの利上げの影響を見極めたいという意見が目立てば円が売られる。'
             'ただ円が売られても、ドル円は162円台で介入が警戒されるので上げは続きにくい。'
             '週末には、トランプ大統領が対中半導体の規制法案を止めないと表明した。中国の対抗措置が出れば株安になり、これも円買いに働く。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('日銀の材料に最も素直に動き、日本と米国の両方が開いているので、休場の多い今日でも取引が残る。'
              '4時間足デイトレ適性は12ペア中5位（12/25 08:39時点、スコア41・見送り）で、5日ADRは68.1pipsと5年平均の61%。値幅は小さい。'
              '利上げを急ぐ意見が多いときは、15分足が先週末の安値161.86円を下回って確定し、戻りが止まってから売る。目安は12/24の安値161.72円。'
              '円が売られて162円台に乗せても買わない。162.07円と12/17の高値162.26円が近く、介入への警戒で買いが細るためである。'
              '発表から1時間たっても161.86〜162.07円を抜けなければ、取引しない。')

RISK_H3 = 'MEDIUM'
RISK_COLOR = 'var(--orange,#e67e22)'
RISK_P = ('VIXは12/24の時点で14.82と低く、株式市場は落ち着いている。危ないのは参加者の少なさで、少ない注文でも値が飛び、スプレッドが広がる。'
          'ドル円は162円に近く、この薄さで円買い介入が入れば下げは速い。'
          '対中半導体の規制法案は、成立が確実になった。中国がレアアースの輸出を絞れば、株安と円買い、豪ドル売りになる。'
          'ホルムズ海峡では、イランがタンカー4隻の触雷と炎上を発表した（要確認）。被害が裏付けられれば、原油が急に上がる。')

KEY_COUNT = '3件'
KEY_P = ('日銀 金融政策決定会合の主な意見（08:50）、米 2年債入札（25:30）、米 5年債入札（27:00）。'
         '08:50には鉱工業生産と小売業販売額も出るが、為替への影響は小さい。'
         '米国に注目度の高い経済指標はなく、FRB高官の講演の予定もない。')

CAL = [
    ('08:50', '🇯🇵 日', '日銀 金融政策決定会合における主な意見（12/17・18会合分）', '◎', '—', '—'),
    ('08:50', '🇯🇵 日', '鉱工業生産・速報値（11月）前月比', '×', '+1.4%（要確認）', '-1.4%（要確認）'),
    ('08:50', '🇯🇵 日', '鉱工業生産・速報値（11月）前年比', '×', '+5.2%', '-0.9%'),
    ('08:50', '🇯🇵 日', '小売業販売額（11月）前年比', '×', '+2.5%', '+3.6%'),
    ('08:50', '🇯🇵 日', '百貨店・スーパー販売額（11月）前年比', '×', '—', '+2.4%'),
    ('19:30', '🇮🇳 印', '鉱工業生産（11月）前年比（要確認）', '低', '+5.1%', '+13.2%'),
    ('20:25', '🇧🇷 ブ', '週次景気動向調査（要確認）', '低', '—', '—'),
    ('20:30', '🇧🇷 ブ', 'ローン残高（11月）前月比（要確認）', '低', '—', '+0.4%'),
    ('20:30', '🇧🇷 ブ', '融資残高（11月）（要確認）', '低', '—', '7兆4660億レアル'),
    ('20:30', '🇧🇷 ブ', '個人ローン・デフォルト率（11月）（要確認）', '低', '—', '8.2%'),
    ('22:30', '🇺🇸 米', '財貿易収支・速報値（11月）（要確認）', '低', '-1457億ドル', '-1495億ドル'),
    ('22:30', '🇺🇸 米', '卸売在庫・速報値（11月）前月比', 'C', '+0.7%', '+0.9%'),
    ('24:30', '🇺🇸 米', 'ダラス連銀製造業活動指数（12月）', 'C', '+5.3', '+6.8'),
    ('25:30', '🇺🇸 米', '2年債入札（690億ドル）', 'A', '—', '—'),
    ('27:00', '🇺🇸 米', '5年債入札（700億ドル）', 'A', '—', '—'),
    ('終日', '🌍', '英国・カナダ・オーストラリア・ニュージーランド 休場（クリスマス・ボクシングデーの振替休日）', '—', '—', '—'),
]

CAL_NOTE = ('※ 時刻は日本時間（24:30は12/29火00:30、25:30は12/29火01:30、27:00は12/29火03:00）。'
            '複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。'
            '重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。'
            'FRBの公式予定表では、12/28（月）に講演・証言の予定はない。')

HOLIDAY_LIST = '''              <li>休場：英国・カナダ・オーストラリア・ニュージーランド（クリスマス・ボクシングデーの振替休日）。</li>
              <li>日本と米国は通常どおり。ロンドンが休みなので、16:00〜22:00は特に値動きが乏しくなる。</li>
              <li>東京株式市場の年内の取引は12/30（水）まで。12/31（木）は日本が休場、1/1（金）は世界の主要市場が休場。</li>'''

POINTS_LIST = '''              <li>08:50 🇯🇵 日銀 金融政策決定会合における主な意見（12/17・18会合分）（◎）</li>
              <li>08:50 🇯🇵 鉱工業生産・速報値（11月）前年比 予想+5.2%・前回-0.9%、小売業販売額（11月）前年比 予想+2.5%・前回+3.6%（×）</li>
              <li>22:30 🇺🇸 卸売在庫・速報値（11月）前月比 予想+0.7%・前回+0.9%（C）</li>
              <li>24:30 🇺🇸 ダラス連銀製造業活動指数（12月）予想+5.3・前回+6.8（C）</li>
              <li>25:30 🇺🇸 2年債入札 690億ドル（A）、27:00 🇺🇸 5年債入札 700億ドル（A）</li>'''

OTHER_POINTS = f'''              <li><strong>日銀「主な意見」（08:50）の読みどころ</strong>：見るのは利上げの速さに触れた意見である。12/18の利上げは7対2で決まり、浅田・佐藤両審議委員は据え置きを主張した。前回利上げした9月の会合の「主な意見」には、続けて利上げすることや0.5%の幅を求める声はなかった。今回それが出ていれば、市場の見方より強い内容になり円が買われる。反応は数分で終わりやすいので、15分足が確定してから入る。</li>
              <li><strong>ドル円：162.07円と161.86円</strong>：先週末の高値と安値で、{UJ}円で引けた。今朝07時ごろは161.85円付近で、週末のニュースへの反応は小さい。上は162.07円、その上が12/17の高値162.26円。下は161.86円のすぐ下に12/24の安値161.72円、その下が先週の安値161.36円。</li>
              <li><strong>対中半導体の規制法案</strong>：トランプ大統領は12/28（月）早朝、法案に署名はしないが拒否権も使わないと表明した。12/24に署名すると述べたばかりで、発言は変わったが、期限の米国時間1/1を過ぎれば法案は成立する。大統領は、中国が準備していた米農産物の大量購入が消えたとも述べた（中国側の発表はなく、要確認）。中国は対抗措置を取ると警告しており、レアアースの輸出禁止も検討していると報じられている。実際に出れば株安・円買いになり、中国との貿易が多いオーストラリアの豪ドルが売られる。</li>
              <li><strong>中東</strong>：イランは12/27（日）、ホルムズ海峡でタンカー4隻が機雷に触れて炎上したと発表した（要確認）。米軍は12/13に、同じような発表を虚偽だと否定している。週明けの原油が大きく上がれば、市場がこの発表を重くみたことになり、輸入に頼る円には売り材料になる。</li>
              <li><strong>米国債の入札</strong>：25:30に2年債、27:00に5年債の入札がある。10年債利回りは5%台で、買い手が集まらなければ利回りがさらに上がり、ドルが買われる。日本時間の深夜で参加者も少ないため、入札をまたいで持ち高を残さない。</li>
              <li><strong>今週の予定</strong>：12/30（水）23:45に米シカゴ購買部協会景気指数。12/31（木）04:00に米FOMC議事要旨（12/8・9会合分）、10:30に中国の製造業PMI、22:30に米新規失業保険申請件数。今週いちばん重いのは議事要旨で、1月も続けて利上げする声が多ければドルが買われる。12月の米雇用統計は1/8（金）。</li>'''

MARKET_ENV = ('<strong>米国市場の数値は12/24（木）の終値</strong>（12/25は休場）。'
              '<strong>VIX</strong>：14.82（-0.86）。1週間前の17.39からさらに下がった。'
              '<strong>米国債利回り</strong>：10年債5.04%、2年債4.85%。1週間前の4.98%、4.81%から上がり、1月の利上げの見方を映している。'
              '<strong>ドルインデックス（DXY）</strong>：106.1前後。休暇前にドルの買い持ちが減らされ、前日より下げた。'
              '<strong>金</strong>：NY金先物2月限は3,646.70ドル（+28.10）。'
              '<strong>原油</strong>：WTI 2月限は80.93ドル（-0.36）。トランプ大統領がイラン攻撃を当面しないと述べ、供給への不安が和らいだ。週末のイランの発表はまだ織り込んでいない。'
              '<strong>株式</strong>：ダウ50,539.15ドル（週間+1.9%）、S&amp;P500 7,430.93（同+1.8%）、ナスダック25,187.15（同+1.2%）。半導体株指数のSOXだけは同-4.4%と、規制法案で下げた。'
              '日経平均は12/25に60,245.04円（-370.35）、同日の夜間の日経平均先物は60,240円。'
              '<br><br><strong>政策金利（12/28確認）：</strong> FRB 4.00〜4.25％、日銀 1.50％、ECB 預金金利2.75％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '今週は主要中銀の会合がない。次は日銀が1/22（金）、FRBとBOCが米国時間1/27（水）。'
              '<br><br><strong>地合い：</strong> 日米の金利差でドル円は下がりにくく、介入への警戒で162円より上にも進みにくい。この幅を動かすのは、今日は日銀の「主な意見」と、中国の対抗措置の二つである。')

RANK_ROWS = f'''            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り（5位）。ADX23.1、5日ADR 68.1pips（5年比61%）、4H方向は上昇。08:50の「主な意見」に直接反応する。利上げを急ぐ意見が多いときに、161.86円割れからの戻りを売る。4時間足は上向きなので、利益は161.72円付近で早めに確定する。162円台では買わない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>GBP/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア53・候補（2位）。ADX30.7、5日ADR 113.7pips（5年比79%）、4H方向はレンジ。値幅は12ペアで最も大きいが、英国が休場でスプレッドが広がりやすい。円が全面的に買われたときだけ、先週末の安値206.73円を割れてからの戻りを売る。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア55・候補（1位）。ADX53.7、5日ADR 71.2pips（5年比65%）、4H方向は下降。下げの流れは最もはっきりしている。ただし中国が対抗措置を出せば豪ドルが売られ、この流れと逆に跳ねる。オーストラリアも休場なので、今日は売らない。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">C</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア41・見送り（4位）。ADX27.6、5日ADR 35.0pips（5年比59%）、4H方向は上昇。値幅が小さく、米中の対立が深まると真っ先に売られる。今朝は0.6517ドル付近。上昇の流れを追って買わない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/25 08:39 JST生成分のスコアを使用した。12/25の日中以降の値動きと週末のニュースは反映されていない。'
             'スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_DATE = '2026-12-25 金'

REVIEW_LEAD = ('ドル円は東京の朝に162.07円を付け、12/17以来の高値になった。'
               'ただ買いは続かず、日経平均の下げもあって午後に161.86円まで押し戻された。'
               f'ロンドンとNYはクリスマスで休場となり、161.89円前後からほとんど動かないまま{UJ}円で引けた。')

TOPICS = [
    ('【トピック1】東京の物価が3%台に乗ったのに、円はなぜ買われなかったのか',
     '12月の東京都区部CPIは、生鮮食品を除く前年比が+3.1%だった。3%台は1年半ぶりだが、市場は+3.2%を見込んでいたので、円を買う理由にはならなかった。'
     '伸びが速まった主な原因は、電気・ガス代とガソリンである。エネルギーも除いた前年比は+2.6%で、前回の+2.5%からわずかに上がっただけだった。'
     '物価が幅広く上がっている形ではないため、3月の利上げの見方を変えるほどの力はなかった。'),
    ('【トピック2】162円台は、なぜ二日続けて保てなかったのか（ドル円 高値162.07円・安値161.86円）',
     '前の日の夜にも162.04円まで上げて押し戻されている。政府・日銀の円買い介入が警戒される水準で、上に乗せても買い手が続かないからである。'
     '日経平均が370円下げ、株安を嫌った円買いも重なった。'
     '一方で下げも20銭ほどで止まった。米国は1月も利上げするとの見方が約85%あり、金利の高いドルを売り込む人がいなかった。'),
    ('【トピック3】先週のまとめ：ドル円は5週続けて上昇、それでも値幅は71銭（高値162.07円・安値161.36円）',
     '上昇を支えたのは、12/23（水）に出た米国のコアPCEである。前年比+3.4%と予想の+3.3%を上回り、1月の利上げの見方を保った。'
     '値幅が小さかったのは、クリスマスで参加者が減ったうえ、上は介入、下は日米の金利差に挟まれたためである。'
     'ユーロドルは12/24（木）の早朝に1.0665ドル付近まで下げ、2025年3月以来の安値圏に入った。フランス大統領選が4月に前倒しされ、政治の先行きが読みにくくなったことが重しになった。'),
]

HANDOVER = (f'本日（12/28月）への引継ぎ：ドル円は{UJ}円と、162円のすぐ下で週を終えた。'
            '08:50の日銀「主な意見」で利上げを急ぐ声が多ければ下に動きやすく、上は介入への警戒で重い。'
            '海外の多くが休場なので、発表後の動きが止まれば取引を終える。')

FUND = [
    ('FRB', '🇺🇸 USD', '4.00–4.25%', 'var(--red)', 'タカ派（12/9に利上げ・1月の連続利上げの見方が約85%・次回は米国時間1/27）',
     '12/9のFOMCで、全会一致で0.25%利上げした。先週出た11月のコアPCEは前年比+3.4%と予想の+3.3%を上回り、物価の下がりにくさが確かめられた。'
     '一方で12月の消費者信頼感指数は92.2（予想101.8）、11月の新築住宅販売は年率56.2万件（予想65.0万件）と弱い。'
     '物価は高く、景気には陰りがある。12/31（木）04:00のFOMC議事要旨で、どちらを重くみているかが分かる。'),
    ('日銀', '🇯🇵 JPY', '1.50%', 'var(--blue)', 'タカ派寄り（12/18に1.50%へ利上げ・7対2・3月の利上げの見方が約7割・次回1/22）',
     '6月、9月に続く今年3回目の利上げで、浅田・佐藤両審議委員は据え置きを主張した。日銀が推計する中立金利は約1.1〜2.5%で、いまの金利はすでにその幅の中にある。'
     '植田総裁は利上げを続ける姿勢だが、12/18の会見でも12/24の講演でも時期は示さなかった。'
     '12月の東京都区部CPI（生鮮食品を除く）は前年比+3.1%。12/28（月）08:50の「主な意見」が、次の時期を探る材料になる。'),
    ('ECB', '🇪🇺 EUR', '2.75%', 'var(--muted)', '打ち止め観測（預金金利・12/17に利上げ・次回2/4）',
     '12/17に預金金利を2.50%から2.75%へ上げた。ストゥルナラス・ギリシャ中銀総裁は、次回は利上げを見送る公算が大きいと述べた。'
     'カザークス・ラトビア中銀総裁は追加利上げに触れており、理事会の中で意見は割れている。'
     'フランス大統領選の4月への前倒しも、ユーロの買いにくさにつながっている。'),
    ('BOE', '🇬🇧 GBP', '4.00%', 'var(--red)', 'タカ派寄り（12/17は予想外の据え置き・5対4・2月の利上げを示唆・次回2/4）',
     '11月に4.00%へ上げた後、12/17は1票差で据え置いた。2月の利上げを示唆しているが、景気がそれを難しくしている。'
     '第3四半期GDPは確報値で下方修正され、家計の貯蓄率も下がった。利上げを見送ればポンドは売られ、利上げしても景気への不安で買いは続きにくい。'),
    ('RBA', '🇦🇺 AUD', '4.85%', 'var(--red)', 'タカ派（12/8は据え置き・次回2/9）',
     '主要中銀で金利が最も高い。12/22に出た議事要旨では、当面は引き締めを保つ必要があるとした。'
     '金利の高さは豪ドルの支えだが、中国が米国への対抗措置を出せば、景気への不安から豪ドルが売られる。1/6（水）に11月のCPIが出る。'),
    ('RBNZ', '🇳🇿 NZD', '3.00%', 'var(--red)', 'タカ派（12/9に3.00%へ利上げ・次回2/10）',
     '12/9に0.25%利上げし、2027年の初めにもう一度上げることを示唆した。ただFRBも利上げを続ける見方が強く、金利の差が縮まらないため、NZドルは対ドルで買われにくい。'),
    ('BOC', '🇨🇦 CAD', '2.75%', 'var(--muted)', '中立（12/9に2.75%へ利上げ・次回は米国時間1/27）',
     '12/9の利上げで、景気を熱しも冷やしもしない中立金利の中央に達したとした。10月のGDPは前月比+0.2%と予想どおり持ち直したが、11月は速報の推計で-0.1%と再び減る見込み。'
     '急いで追加利上げをする理由がなく、利上げを続けるFRBとの差がカナダドルの重しになる。'),
    ('SNB', '🇨🇭 CHF', '0.00%', 'var(--muted)', '中立（12/10に据え置き・必要に応じて為替介入・次回3/18）',
     '2025年6月から0.00%を続けている。フランが買われすぎれば介入で抑える姿勢である。'
     '金利の差ではフランは売られやすいが、中東や米中の対立で株が下がる日には、安全な通貨として買われる。'),
]

fund_rows = '\n'.join(f"""            <tr>
              <td>{b}</td><td>{c}</td><td><strong>{r}</strong></td>
              <td style="color:{col};">{s}</td>
              <td style="font-size:12px;">{bg}</td>
            </tr>""" for b, c, r, col, s, bg in FUND)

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
{HOLIDAY_LIST}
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
