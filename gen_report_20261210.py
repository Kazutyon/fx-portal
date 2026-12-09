# -*- coding: utf-8 -*-
"""FX日報 2026-12-10（木）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-10'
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


HERO_SUB = ('12/10（木）04:00のFOMCは0.25%の利上げで4.00〜4.25%とし、2027年末の金利見通しを4.625%へ引き上げた。'
            'ドル円は161.68円まで上げた後、ウォーシュ議長の会見で押し戻されて161.19円で終えた。次の分かれ道は12/10（木）22:30の米11月CPI。')

SUMMARY_H3 = 'タカ派のFOMCでもドル買いは続かず、ドル円は161円台前半。12/10（木）22:30の米CPIで1月利上げの見方が動く'

SUMMARY_P = ('昨日は、FOMCを前に円売りで161円台に乗せ、タカ派の金利見通しで161.68円まで上げたが、議長会見で上げ幅を削った一日だった。'
             '今日の分かれ道は22:30の米11月CPIで、予想は総合が前月比-0.1%・前年比+3.7%、コアが前月比+0.2%・前年比+2.9%。'
             'コアの前月比が+0.3%以上なら、1月の連続利上げの見方が強まり、ドル円は161.68円（FOMC後の高値）を試す。'
             'ただし161円台後半は介入への警戒が強く、高値を追う買いは続かない。'
             'コアが+0.1%以下なら、タカ派の金利見通しが疑われてドル売りに傾き、160.69円（12/9の東京の安値）を試す。'
             'CPIまでのドル円は160.95〜161.68円の間にとどまりやすい。17:30のSNBは0.00%での据え置きが見込まれ、ドルスイスはCPIの前に持ち高を軽くしておく。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('4時間足デイトレ適性は6位（12/9 13:12時点、スコア35・見送り、ADX13.7、方向は上昇）。5日ADRは78.0pipsで5年平均の70%と値幅は細い。'
              '昨日は東京の160.69円から161.68円まで上げ、161.19円で引けた。FOMCは2027年末の金利見通しを引き上げたが、短期金融市場の「2027年6月までに2回の利上げ」の織り込みは変わらず、上げは続かなかった。'
              '22:30のCPIまでは160.95〜161.68円の中で動きやすく、15分・30分足でこの幅の上下端に陰線・陽線が出るのを待つ。'
              'CPIで161.68円を上抜けても、12/2の高値161.48円より上は介入への警戒が強く、上げを追わない。160.69円を割れば160円台半ばまでの調整を見込む。')

RISK_P = ('22:30の米11月CPIは、FOMCが示したタカ派の金利見通しを裏づけるかどうかを決める材料で、発表直後の値幅が大きくなる。'
          'ドル円は介入への警戒が強い161円台にあり、木原官房長官は為替動向に高い警戒感を持って日米当局が連携していくと述べた。'
          '一方で、前回の介入水準の164円付近までは当局は動かないとの見方もある。'
          '米国のつなぎ予算は米国時間12/11（金）いっぱいで期限を迎え、下院はつなぎ予算案を可決した。'
          '12/11（金）04:00にはエヌビディアのフアンCEOが下院情報特別委員会で非公開の証言に臨む（要確認）。')

KEY_COUNT = '7件'
KEY_P = ('日 国内企業物価指数(08:50)、ス SNB政策金利(17:30)、ス シュレーゲル総裁 会見(18:00)、ト TCMB政策金利(20:00)、'
         '米 CPI(22:30)、米 新規失業保険申請件数(22:30)、米 30年債入札(27:00)。')

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('00:00', '🇺🇸 米', '中古住宅販売件数（11月）（発表済み・結果349万件）', 'A', '365万件', '372万件（375万件から修正）'),
    ('00:00', '🇺🇸 米', '卸売在庫（10月・確報値）前月比（発表済み・結果+1.0%）', 'C', '+0.9%（+0.8%の見方あり・要確認）', '+0.9%'),
    ('00:30', '🇺🇸 米', 'EIA週間原油在庫（発表済み・結果+236.1万バレル）', 'BB', '+150万バレル（要確認）', '+328.8万バレル'),
    ('00:30', '🇨🇦 加', 'マックレムBOC総裁 記者会見（終了）', '◎', '要人発言', '—'),
    ('03:00', '🇩🇪 独', 'ナーゲル独連銀総裁 発言（終了）', '△', '要人発言', '—'),
    ('04:00', '🇺🇸 米', 'FOMC政策金利発表・声明（誘導目標の上限）（発表済み・結果4.25%、全会一致）', 'SS', '4.25%', '4.00%'),
    ('04:00', '🇺🇸 米', 'FOMC経済・金利見通し（SEP）（発表済み・2027年末の中央値4.625%）', 'SS', '—', '—'),
    ('04:30', '🇺🇸 米', 'ウォーシュFRB議長 記者会見（終了）', 'SS', '要人発言', '—'),
    ('06:45', '🇳🇿 NZ', '訪問者数（11月）前月比（発表済み）（要確認）', '低', '—', '+2.6%'),
    ('08:50', '🇯🇵 日', '国内企業物価指数（11月）前年比', '×', '+7.2%（+7.1%の見方あり・要確認）', '+7.1%'),
    ('08:50', '🇯🇵 日', '国内企業物価指数（11月）前月比（要確認）', '×', '+0.4%', '+0.7%'),
    ('08:50', '🇯🇵 日', '法人企業景気予測調査 景況判断BSI（第4四半期・大企業製造業）', '△', '+8.2（要確認）', '+7.6'),
    ('08:50', '🇯🇵 日', '法人企業景気予測調査 景況判断BSI（第4四半期・大企業全産業）（要確認）', '△', '—', '+5.3'),
    ('08:50', '🇯🇵 日', '対外・対内証券投資（先週）（要確認）', '低', '—', '—'),
    ('09:01', '🇬🇧 英', 'RICS住宅価格指数（11月）', '×', '-38%（-37%の見方あり・要確認）', '-36%'),
    ('16:00', '🇩🇪 独', '消費者物価指数（11月・改定値）前月比', '△', '-0.5%', '-0.5%'),
    ('16:00', '🇩🇪 独', '消費者物価指数（11月・改定値）前年比（要確認）', '△', '+2.6%', '+2.6%'),
    ('17:30', '🇨🇭 スイス', 'SNB政策金利発表・声明', '◎', '0.00%（据え置き）', '0.00%'),
    ('18:00', '🇨🇭 スイス', 'シュレーゲルSNB総裁 記者会見', '◎', '要人発言', '—'),
    ('18:03', '🇨🇳 中', 'マネーサプライM2（11月）前年比（発表日時は未定・要確認）', '低', '+7.1%', '+7.1%'),
    ('18:03', '🇨🇳 中', '人民元建て新規融資（11月）（発表日時は未定・要確認）', '低', '2,200億元', '-1,000億元'),
    ('19:15', '🇪🇺 欧', 'ユーロ圏財務相会合（要確認）', '低', '—', '—'),
    ('20:00', '🇹🇷 トルコ', 'TCMB政策金利発表・声明（要確認）', '◎', '36.00%（据え置き）', '36.00%（100bp利下げ）'),
    ('22:30', '🇺🇸 米', '消費者物価指数（11月）前月比', 'SS', '-0.1%', '+0.4%'),
    ('22:30', '🇺🇸 米', '消費者物価指数（11月）前年比', 'SS', '+3.7%', '+3.7%（要確認）'),
    ('22:30', '🇺🇸 米', '消費者物価指数コア（11月）前月比', 'SS', '+0.2%', '+0.3%'),
    ('22:30', '🇺🇸 米', '消費者物価指数コア（11月）前年比', 'SS', '+2.9%', '+2.6%（要確認）'),
    ('22:30', '🇺🇸 米', '新規失業保険申請件数', 'AA', '19.1万件（19.2万件の見方あり・要確認）', '18.1万件'),
    ('24:30', '🇺🇸 米', '週間天然ガス貯蔵量（要確認）', 'B', '—', '-240億立方フィート'),
    ('27:00', '🇺🇸 米', '30年債入札（220億ドル）（要確認）', 'S', '—', '—'),
    ('28:00', '🇺🇸 米', '月次財政収支（11月）（要確認）', 'C', '-2,500億ドル', '-4,041億ドル'),
    ('28:00', '🇺🇸 米', 'フアン・エヌビディアCEO 下院情報特別委員会で証言（非公開）（要確認）', '—', '—', '—'),
    ('30:30', '🇳🇿 NZ', '製造業PMI（11月）（要確認）', '△', '—', '54.9'),
]

POINTS_LIST = '''              <li>08:50 🇯🇵 日 国内企業物価指数（11月）前年比 予想+7.2%・前回+7.1%（×）</li>
              <li>17:30 🇨🇭 スイス SNB政策金利発表・声明 予想0.00%（据え置き）・前回0.00%（◎）</li>
              <li>18:00 🇨🇭 スイス シュレーゲルSNB総裁 記者会見（◎）</li>
              <li>20:00 🇹🇷 トルコ TCMB政策金利発表 予想36.00%（据え置き）（◎）（要確認）</li>
              <li>22:30 🇺🇸 米 消費者物価指数（11月）前月比 予想-0.1%・前回+0.4%／前年比 予想+3.7%（SS）</li>
              <li>22:30 🇺🇸 米 消費者物価指数コア（11月）前月比 予想+0.2%・前回+0.3%／前年比 予想+2.9%（SS）</li>
              <li>22:30 🇺🇸 米 新規失業保険申請件数 予想19.1万件・前回18.1万件（AA）</li>
              <li>27:00 🇺🇸 米 30年債入札（220億ドル）（S）</li>'''

OTHER_POINTS = '''              <li><strong>米国：FOMC後の焦点は1月の連続利上げ</strong>：FOMCは全会一致で0.25%の利上げを決め、誘導目標を4.00〜4.25%とした。2027年末の金利見通しの中央値は4.625%と、事前の予想4.375%を上回り、18人中8人が4.875%を見込んだ。2027年のコアPCEの見通しも2.5%から2.7%へ上げた。それでも短期金融市場の「2027年6月までに2回の利上げ」という織り込みは変わらず、ウォーシュ議長も労働市場は完全雇用に近く、インフレの情勢は悪化していないと述べた。22:30のCPIで物価の強さが確かめられれば、1月の利上げの織り込みが進む。12/11（金）03:00の30年債入札の結果は米長期金利を通じてドル円に効く。議長はトランプ大統領からメールは1通も受け取っていないと述べた。</li>
              <li><strong>スイスフラン：SNBは0.00%で据え置きの見込み</strong>：17:30に政策金利を発表し、18:00からシュレーゲル総裁が会見する。据え置きは織り込み済みで、値動きを決めるのはフラン高への対応と為替介入についての言及。昨日のドルスイスは0.8592フランまで上げた後、0.8528フランまで下げ、0.8547フランで引けた。</li>
              <li><strong>ユーロ：12/17の利上げで打ち止めとの見方</strong>：ナーゲル独連銀総裁は12月の追加の引き締めに言及し、ユーロ圏のインフレ率は2027年1〜3月期に頭打ちになるとの見方を示した。ラガルドECB総裁は、これまでの利上げでインフレを2%に戻すうえで良い位置にあるとしつつ、11月のインフレ率3.7%は目標にはまだ遠いと述べた。一方で、ドイツの鉱工業生産と製造業受注は予想を下回り、ドイツ経済研究所は2027年の成長率見通しを0.9%、2028年を0.4%へ引き下げた。12/17の利上げは確実視されるが、その後の追加利上げを支える材料は乏しい。</li>
              <li><strong>ポンド：12/17の英中銀の利上げの織り込みは88%</strong>：先週の80%から上がり、エネルギー価格によるインフレへの懸念から2027年にも2回の利上げが織り込まれている。ポンド円は昨日のNYで210円台半ばまで上げ、21日移動平均線を上回った。次の材料は12/11（金）の英月次GDP。</li>
              <li><strong>カナダドル・NZドル：利上げでも反応は分かれた</strong>：BOCは2.50%から2.75%へ利上げしたが、マックレム総裁が「今回の措置で中立金利の推計レンジの中央値に到達した」と述べ、打ち止めと受け止められてカナダドルは売られた。RBNZは2.75%から3.00%へ利上げし、2027年初めの追加利上げを示唆して、NZドルは発表直後の下げから買い戻された。</li>'''

MARKET_ENV = ('<strong>米国債利回り</strong>：NY午後2時台で10年債4.94%（-0.08）、2年債4.79%（-0.04）、30年債5.31%（-0.08）。'
              'FOMC後に2年債は上昇に転じたが、議長会見で10年債は4.92%台まで下げた。<strong>ドル指数</strong>：NY午後2時台で105.08（+0.33）。'
              '<strong>金</strong>：NY金先物は3,769.00ドル（-28.10）。<strong>原油</strong>：WTI先物は82.16ドル（-0.13）。'
              '米原油在庫は236.1万バレル増と5週連続で増え、ガソリンと留出油の在庫も予想を大きく上回って増えた。'
              '<strong>株式</strong>：NY午後2時台でダウ50,438.39ドル（-300.41）、ナスダック23,885.95（-140.16）、S&P500 7,186.21（-0.98%）。半導体株指数は+1.13%。'
              '欧州株は銀行株と資本財株が買われて反発し、DAXは+0.84%。日経平均は657.34円安の59,354.99円で引けたが、夜間取引の日経平均先物は通常取引の終値より1,090円高い60,340円で終えた。'
              '<br><br><strong>政策金利（12/9のRBNZ・BOC、12/10のFOMCの利上げを反映）：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％。'
              '次回会合はSNB 12/10（木）17:30、ECB・BOE 12/17（木）、日銀 12/18（金）、FOMC・BOC 1月。'
              '<br><br><strong>今週の焦点：</strong> 12/10（木） 17:30 SNB・22:30 米CPI、12/11（金） 03:00 米30年債入札・英月次GDP、米国のつなぎ予算の期限（米国時間12/11いっぱい）。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア77・適（1位）。ADX37.8と12ペアで最も強いトレンド、5日ADR 107.2pips（5年比98%）、4H方向は上昇。ECBは12/17の利上げが確実視され、RBAは12/8に据え置いた。金融政策の向きの差がユーロ買い・豪ドル売りを支える。15分・30分足の押し目で陽線が出たら買う。ECBの利上げが打ち止めとの見方が広がる場面ではユーロの上値が重くなるため、押し目を待ってから入る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア51・候補（2位）。ADX28.0、5日ADR 81.3pips（5年比91%）、4H方向はレンジ。下げの流れが一服し、方向が定まっていない。昨日の円売りで買い戻されたが、RBAの据え置き後の豪ドル安の流れは続いている。15分・30分足で21日移動平均線に戻した所の陰線を待って売る。22:30の米CPIの前後は手を出さない。</span></td>
              <td><span class="trend-range">→</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア35・見送り（6位）。ADX13.7、5日ADR 78.0pips（5年比70%）、4H方向は上昇。昨日は160.69〜161.68円で動き、161.19円で引けた。FOMC後の高値161.68円が上値、NYの安値160.95円が下値。CPIまではこの幅の中で15分・30分足の反転足を待つ。CPI後に161.68円を超えても、介入への警戒から高値は追わない。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/CHF</strong><br><span style="color:var(--muted);font-size:12px;">スコア44・見送り（5位）。ADX16.8、5日ADR 49.5pips（5年比83%）、4H方向は上昇。昨日は0.8528〜0.8592フランで動き、0.8547フランで引けた。17:30のSNBが据え置きでフラン高への警戒を示せば、0.8528フランを保った所で15分・30分足の陽線を待って買う。0.8528フランを割れば見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/09 13:12 JST生成分のスコアを使用した。昨日の欧米時間とFOMC後の値動きは反映されていない。'
             'AUD/USD（3位）・USD/CAD（4位）は判定が見送りで、4H方向もレンジまたはBOC後に向きが変わったため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_LEAD = ('ドル円は東京朝の160.69円から円売りが続き、FOMCを前にロンドンで161.33円まで上げた。NYの前半は米長期金利の低下でいったん押されたが、'
               '04:00のFOMCがタカ派の金利見通しを示すと161.68円まで上げた。ウォーシュ議長の会見でドル買いは後退し、161.19円で終えた。')

TOPICS = [
    ('【トピック1】東京〜ロンドン：RBNZの利上げと金利差を意識した円売り（ドル円 高値161.33円）',
     'RBNZは政策金利を2.75%から3.00%へ引き上げ、2027年初めの追加利上げを示唆した。NZドルは発表直後に0.5396ドルまで下げた後、0.5440ドル台まで買い戻された。'
     'FOMCの利上げの見方に、RBNZの利上げとラガルドECB総裁のタカ派の発言が重なり、世界的に金利が上がるとの見方が広がった。'
     '日銀の利上げの姿勢がはっきりしない中で金利差を意識した円売りが続き、ユーロ円は175.3円台、ポンド円は210.12円まで上げた。'
     '日経平均は657.34円安と崩れたが、円売りは止まらなかった。株安より金利差のほうが強く効いた。'),
    ('【トピック2】NY前半：米長期金利の低下でドル売り、BOCは利上げでもカナダドル安（ドル円 安値161.09円）',
     '11月の米中古住宅販売件数は349万件と予想の365万件を下回った。ハイテク株安で米国債が買われ、長期金利は低下した。'
     'トランプ大統領の側近がFRB理事に利下げを求めるメールを送っていたことも明らかになり、ドル円は161.09円まで押した。'
     'BOCは政策金利を2.50%から2.75%へ引き上げたが、マックレム総裁が中立金利の推計レンジの中央値に到達したと述べ、カナダ円は113円台半ばから112円台へ下げた。'
     '利上げそのものより、打ち止めを示した文言が売りを呼んだ。'),
    ('【トピック3】NY後半：FOMCはタカ派の見通しでドル急伸、議長会見で巻き戻し（ドル円 高値161.68円）',
     'FOMCは全会一致で0.25%の利上げを決め、誘導目標を4.00〜4.25%とした。2027年末の金利見通しの中央値は4.625%と、事前の予想4.375%を上回った。'
     'ドル円は161.68円まで上げ、ユーロドルは1.0814ドルまで下げた。'
     'その後の会見でウォーシュ議長は、労働市場は完全雇用に近く、インフレは高すぎるが情勢が悪化しているとは考えていないと述べた。'
     'ドル買いは後退し、ドル円は161.04円まで下げ、ユーロドルは1.0888ドルまで戻した。米10年債利回りは4.92%台まで下げた。'
     '短期金融市場の織り込みは変わらず、タカ派の見通しは大半が事前に織り込まれていたため、上げは続かなかった。'),
]

HANDOVER = ('本日（12/10木）への引継ぎ：昨日は、東京から円売りが続き、FOMCで高値をつけた後に議長会見で押し戻された一日だった。'
            'ドル円の値幅は160.69〜161.68円の約1円。ドル円は161.19円、ユーロドルは1.0871ドル、ユーロ円は175.23円、ポンドドルは1.3033ドル、ドルスイスは0.8547フランで引けた。')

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
        <h3 style="color:var(--yellow,#f1c40f)">HIGH</h3>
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
          <h3>📰 前日の相場振り返り（前営業日 2026-12-09 水）</h3>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、27:00は12/11金03:00、28:00は12/11金04:00、30:30は12/11金06:30）。冬時間のため米東部時間+14時間で換算。00:00〜06:45の項目は本稿作成時点で発表済み・終了。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
