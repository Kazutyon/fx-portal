# -*- coding: utf-8 -*-
"""FX日報 2026-12-11（金）生成スクリプト"""
import glob, os, datetime

TODAY = '2026-12-11'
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


HERO_SUB = ('12/10（木）22:30の米11月CPIは予想どおりでも、1月の追加利上げの見方は崩れず、ドル円は161.72円まで上げた。'
            'ユーロドルは2025年4月以来のユーロ安水準へ下げ、米株は大幅安。161円台後半は介入への警戒が強い水準で、週末前の持ち高調整に気をつける一日。')

SUMMARY_H3 = 'CPI通過でドル買いが続き、ドル円は161円台後半。介入への警戒とFRB高官の発言で週末を迎える'

SUMMARY_P = ('昨日は、米CPIが予想どおりで「タカ派のFOMCを覆す材料にならなかった」と受け止められ、全面的なドル高になった一日だった。'
             'ドル円は東京の160.74円から161.72円まで上げた一方、米株の急落で円も買われ、ユーロ円やポンド円は下げた。'
             '今日の分かれ道は介入への警戒で、ドル円は直近高値の161.72円と心理的な節目の162.00円の間で上値が重くなる。'
             '米国の大きな指標はなく、12/12（土）04:00のウォラーFRB理事の発言が1月利上げの見方を左右する。'
             '161.72円を上抜けても高値を追わず、上ヒゲや陰線が出たら売りの準備をする。'
             '米株安が続けば円買いが強まり、161.00円（12/10のNY前半の水準）まで押す。'
             '16:00の英月次GDPは、12/17の英中銀の利上げを9割近く織り込んだポンドの戻りを試す材料になる。')

TOP_PAIR_H3 = 'USD/JPY 🇺🇸🇯🇵'
TOP_PAIR_P = ('4時間足デイトレ適性は6位（12/10 17:27時点、スコア39・見送り、ADX20.6、方向は上昇）。5日ADRは70.5pipsで5年平均の63%と値幅は細い。'
              '昨日は160.74〜161.72円で動き、161円台後半で引けた。米金利の上昇によるドル買いと、米株安による円買いが同時に出たため、値幅はCPIの日としては約1円にとどまった。'
              '今日は161.72円が上値、161.00円が下値の目安。161円台後半は介入への警戒が強く、上値で15分・30分足の陰線を待つ戻り売りを優先する。'
              '下では161.00円で下げ止まりの陽線が出れば押し目買い。週末前で、28:00以降のFRB高官の発言を持ち越さない。')

RISK_P = ('ドル円は161円台後半の高値圏にあり、円買い介入への警戒が強い。オプション市場ではドル円の下落に備える円コール買いが続いている。'
          '米株は、AI関連企業の資金調達難やエヌビディアの輸出規制を巡る罰金への懸念でハイテク株を中心に大きく下げ、ダウは一時1,400ドルを超えて下げた。'
          '米国のつなぎ予算は米国時間12/11（金）いっぱい（日本時間12/12（土）14:00）で期限を迎える。トランプ大統領は政府機関の閉鎖は回避できると述べた。'
          '週末を前に持ち高を減らす動きが出やすく、値が飛びやすい。')

KEY_COUNT = '7件'
KEY_P = ('英 月次GDP(16:00)、英 鉱工業生産(16:00)、英 商品貿易収支(16:00)、加 住宅建設許可(22:30)、'
         '米 バーキン総裁・グールズビー総裁 発言(23:40)、米 ウォラーFRB理事 発言(28:00)、米 クックFRB理事 発言(28:15)。')

# 経済指標カレンダー（時刻, 国旗+国, 指標, 重要度, 予想, 前回）
CAL = [
    ('00:30', '🇺🇸 米', '週間天然ガス貯蔵量（発表済み・結果は要確認）', 'B', '-270億立方フィート（要確認）', '-240億立方フィート'),
    ('03:00', '🇺🇸 米', '30年債入札（220億ドル）（終了・最高落札利回り5.300%、応札倍率2.57倍）', 'S', '—', '応札倍率2.36倍'),
    ('04:00', '🇺🇸 米', '月次財政収支（11月）（発表済み・結果-1,830億ドル）', 'C', '-2,647億ドル', '-4,040億ドル'),
    ('06:30', '🇳🇿 NZ', '製造業PMI（11月）（発表済み・結果は要確認）', '△', '—', '54.9'),
    ('09:03', '🇦🇺 豪', '年央経済・財政見通し（MYEFO）（要確認）', '低', '—', '—'),
    ('16:00', '🇬🇧 英', '月次GDP（10月）前月比', '○', '+0.1%', '+0.2%'),
    ('16:00', '🇬🇧 英', '鉱工業生産（10月）前月比（要確認）', '○', '±0.0%（-0.1%の見方あり・要確認）', '+0.3%'),
    ('16:00', '🇬🇧 英', '鉱工業生産（10月）前年比（要確認）', '○', '+1.4%', '+3.1%'),
    ('16:00', '🇬🇧 英', '製造業生産高（10月）前月比（要確認）', '○', '-0.1%（±0.0%の見方あり・要確認）', '+0.7%'),
    ('16:00', '🇬🇧 英', '製造業生産高（10月）前年比（要確認）', '○', '+4.1%', '+4.4%'),
    ('16:00', '🇬🇧 英', '商品貿易収支（10月）', '△', '-209.00億ポンド', '-222.91億ポンド'),
    ('16:00', '🇬🇧 英', '貿易収支（10月）（要確認）', '△', '-34.65億ポンド', '-51.34億ポンド'),
    ('16:00', '🇬🇧 英', '建設支出（10月）前月比（要確認）', '低', '-0.3%', '+0.8%'),
    ('16:00', '🇬🇧 英', 'サービス業指数（3カ月/3カ月）（要確認）', '低', '+0.6%', '+0.9%'),
    ('16:45', '🇫🇷 仏', '消費者物価指数（11月・改定値）前月比', '×', '-0.7%', '-0.7%'),
    ('16:45', '🇫🇷 仏', '消費者物価指数（11月・改定値）前年比（要確認）', '×', '+2.9%', '+2.9%'),
    ('18:00', '🇮🇹 伊', '鉱工業生産（10月）前月比（要確認）', '低', '-0.2%', '+1.2%'),
    ('18:03', '🇨🇳 中', 'マネーサプライM2（11月）前年比（発表日時は未定・要確認）', '低', '+7.1%', '+7.1%'),
    ('18:03', '🇨🇳 中', '人民元建て新規融資（11月）（発表日時は未定・要確認）', '低', '2,200億元', '-1,000億元'),
    ('18:30', '🇬🇧 英', '消費者のインフレ期待（要確認）', '低', '—', '3.2%'),
    ('19:00', '🇮🇹 伊', '四半期失業率（第3四半期）（要確認）', '低', '5.6%', '5.6%'),
    ('19:15', '🇪🇺 欧', 'EU財務相理事会', '低', '—', '—'),
    ('20:30', '🇮🇳 印', '外貨準備高（先週）（要確認）', '低', '—', '—'),
    ('21:00', '🇧🇷 ブ', '拡大消費者物価指数（IPCA）（11月）（要確認）', '低', '4.79%', '4.63%'),
    ('22:30', '🇨🇦 加', '住宅建設許可（10月）前月比', '△', '+1.0%（+1.3%の見方あり・要確認）', '-4.1%'),
    ('23:40', '🇺🇸 米', 'バーキン・リッチモンド連銀総裁 発言（投票権なし）', 'BB', '要人発言', '—'),
    ('23:40', '🇺🇸 米', 'グールズビー・シカゴ連銀総裁 発言（投票権なし）', 'BB', '要人発言', '—'),
    ('25:00', '🇷🇺 露', 'GDP（第3四半期）（要確認）', '低', '—', '1.0%'),
    ('28:00', '🇺🇸 米', 'ウォラーFRB理事 発言（投票権あり）', 'AA', '要人発言', '—'),
    ('28:15', '🇺🇸 米', 'クックFRB理事 発言（投票権あり）', 'AA', '要人発言', '—'),
    ('—', '🇺🇸 米', 'つなぎ予算の期限（米国時間12/11いっぱい＝日本時間12/12（土）14:00）', '—', '—', '—'),
    ('—', '🇯🇵 日', '12月限 株価指数先物・オプションの特別清算値（SQ）算出日', '低', '—', '—'),
]

POINTS_LIST = '''              <li>16:00 🇬🇧 英 月次GDP（10月）前月比 予想+0.1%・前回+0.2%（○）</li>
              <li>16:00 🇬🇧 英 鉱工業生産（10月）前月比 予想±0.0%・前回+0.3%（○）（要確認）</li>
              <li>16:00 🇬🇧 英 商品貿易収支（10月） 予想-209.00億ポンド・前回-222.91億ポンド（△）</li>
              <li>22:30 🇨🇦 加 住宅建設許可（10月）前月比 予想+1.0%・前回-4.1%（△）</li>
              <li>23:40 🇺🇸 米 バーキン総裁・グールズビー総裁 発言（BB）</li>
              <li>28:00 🇺🇸 米 ウォラーFRB理事 発言（投票権あり）（AA）</li>
              <li>28:15 🇺🇸 米 クックFRB理事 発言（投票権あり）（AA）</li>'''

OTHER_POINTS = '''              <li><strong>米国：1月の追加利上げは7〜8割の織り込み</strong>：11月CPIは総合が前月比-0.1%・前年比+3.7%、コアが前月比+0.2%・前年比+2.9%と、すべて予想どおりだった。総合の前月比はガソリン価格の下落でマイナスになったが、コアの伸びは高いままで、FOMCが示した2027年の追加利上げの見通しを覆す内容ではなかった。短期金融市場は1月の追加利上げを7〜8割織り込んだ。一方、ハセット国家経済会議委員長は今回のようなCPIが続けばFRBが2回利上げするとは考えていないと述べ、トランプ大統領は前日の利上げに不満を示した。12/12（土）04:00のウォラーFRB理事の発言で、1月利上げへの姿勢を確かめる。</li>
              <li><strong>日本：介入への警戒と12/18の日銀会合</strong>：ドル円は161円台後半まで上げている。東京では、FOMC後の日米協調介入への警戒から160.74円まで下げる場面があった。12/17〜18の日銀会合では1.25%から1.50%への利上げが見込まれている（要確認）。ただ、米国の利上げのペースが日銀を上回るとの見方が強いうちは、日米の金利差が縮む期待は広がらず、円の買い戻しは続かない。</li>
              <li><strong>ユーロ：2025年4月以来の安値</strong>：ユーロドルは全面的なドル高と欧州株安で1.08ドルを割り込み、1.0757ドルまで下げた。オランダの半導体製造装置大手の対中輸出規制を巡る米欧の摩擦も重しになった。年末を前にユーロの売り持ちを買い戻す動きが下値を支えるとの見方もあるが、戻りは1.09ドルを下回る範囲にとどまるとの見方が多い。ECBは12/11から12/17の理事会まで金融政策の発言を控える期間に入った。</li>
              <li><strong>ポンド：16:00の英月次GDP</strong>：ポンドドルは1.30ドルを再び割り込み、1.2907ドルまで下げた。ポンド円は一本調子で下げ、208円台に入った。短期金融市場は12/17の英中銀の利上げを約9割織り込んでいる。今日の英月次GDPと、来週の英雇用統計・物価指標がポンドの方向を決める。</li>
              <li><strong>スイスフラン：SNBは0.00%で据え置き</strong>：SNBは政策金利を0.00%に据え置き、必要に応じて為替市場に積極的に介入する用意があると改めて示した。ECBの利上げ観測との差からユーロ買い・フラン売りが進み、ユーロスイスは0.9329フラン付近と10月14日以来のフラン安水準まで上げた。ドルスイスは0.8658フランまで上げた。</li>'''

MARKET_ENV = ('<strong>米国債利回り</strong>：NY午後2時台で10年債4.92%（-0.03）、2年債4.76%（-0.03）、30年債5.29%（-0.03）。'
              'CPI後に10年債は一時4.99%台まで上げたが、株安で米国債が買われて4.90%台まで下げた。30年債入札は需要が市場の期待を下回り、長期債の上げ幅を削った。'
              '<strong>ドル指数</strong>：NY午後2時台で105.52（+0.87）。'
              '<strong>金</strong>：NY金先物は3,741.30ドル（-60.50）。<strong>原油</strong>：WTI先物は82.02ドル（+0.01）で、一時83ドル台に上げた後に81ドル台に下げた。'
              '<strong>株式</strong>：NY午後2時台でダウ49,322.12ドル（-1,413.05）、ナスダック23,388.08（-675.30）、S&amp;P500 7,066.39（-2.64%）。半導体株指数は-4.00%。'
              '欧州株も米株安につれて反落し、DAXは25,605.05（-370.21）。日経平均は459.05円高の59,814.04円で引けたが、夜間取引の日経平均先物は58,300円まで下げて終えた。'
              '<br><br><strong>政策金利：</strong> FRB 4.00〜4.25％、日銀 1.25％、ECB 預金金利2.50％、BOE 4.00％、RBA 4.85％、RBNZ 3.00％、BOC 2.75％、SNB 0.00％（12/10据え置き）。'
              '次回会合はECB・BOE 12/17（木）、日銀 12/18（金）、FOMC・BOC 1月。'
              '<br><br><strong>来週の焦点：</strong> 12/17（木） ECB・英中銀の政策金利発表、12/18（金） 日銀の政策金利発表。英雇用統計と英物価指標も来週に控える。')

RANK_ROWS = '''            <tr>
              <td><span class="rank-badge rank-a">A</span></td>
              <td><strong>EUR/AUD</strong><br><span style="color:var(--muted);font-size:12px;">スコア71・適（1位）。ADX35.6と12ペアで最も強いトレンド、5日ADR 96.7pips（5年比89%）、4H方向は上昇。ECBは12/17の利上げが確実視されている。ただ昨日はドル高でユーロが全面安になり、上昇の勢いは鈍っている。15分・30分足で押し目をつけ、陽線が出てから買う。ユーロ安が続いて押し目が深くなる日は見送る。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/CAD</strong><br><span style="color:var(--muted);font-size:12px;">スコア53・候補（2位）。ADX13.6、5日ADR 68.3pips（5年比103%）、4H方向は上昇。BOCは12/9の利上げで打ち止めを示し、FRBは1月の追加利上げが7〜8割織り込まれている。金融政策の向きの差がドル買い・カナダドル売りを支える。22:30の住宅建設許可の後、15分・30分足の押し目で陽線を待って買う。ADXが低く、トレンドの強さは弱い。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>USD/JPY</strong><br><span style="color:var(--muted);font-size:12px;">スコア39・見送り（6位）。ADX20.6、5日ADR 70.5pips（5年比63%）、4H方向は上昇。昨日は160.74〜161.72円で動き、161円台後半で引けた。上は161.72円と162.00円、下は161.00円が目安。介入への警戒が強く、高値では15分・30分足の陰線を待つ戻り売り、161.00円では陽線を待つ押し目買いの両方を用意する。</span></td>
              <td><span class="trend-up">↑</span></td>
            </tr>
            <tr>
              <td><span class="rank-badge rank-b">B</span></td>
              <td><strong>AUD/USD</strong><br><span style="color:var(--muted);font-size:12px;">スコア49・見送り（3位）。ADX26.3、5日ADR 42.5pips（5年比72%）、4H方向は下降。FRBの追加利上げ観測と米株の急落が、リスクに敏感な豪ドルの重しになる。15分・30分足で21日移動平均線まで戻した所の陰線を待って売る。値幅が細いため、利益の目標は小さく置く。</span></td>
              <td><span class="trend-down">↓</span></td>
            </tr>'''

RANK_NOTE = ('※ 4時間足ランキングは本日分が未更新のため、2026/12/10 17:27 JST生成分のスコアを使用した。昨日の米CPI後のNYの値動きは反映されていない。'
             'GBP/JPY（4位）は昨日のNYで米株安による円買いを受けて一本調子に下げ、AUD/JPY（5位）は4H方向がレンジのため外した。スコア・ADX・ADRは候補選定の補助指標であり、売買推奨ではない。')

REVIEW_LEAD = ('ドル円は東京で、介入への警戒と日経平均の失速による円買いで160.74円まで下げた。ロンドンではCPIを前にドルの買い戻しが入り、'
               'NYではCPIが予想どおりでも追加利上げの見方が崩れずにドル買いが強まって、161.72円まで上げた。米株の急落で円も買われたが、ドル買いが勝ち、161円台後半で終えた。')

TOPICS = [
    ('【トピック1】東京：介入への警戒で円買い、ドル円は売られた後に持ち直す（ドル円 安値160.74円）',
     'FOMCの利上げを受けて、日米が協調して介入するとの警戒が広がり、日経平均の失速も重なって円が買われた。'
     'それでも米国の引き締めが続くとの見方からドル買いが入り、ドル円は161円台に戻した。'
     '介入への警戒は下げのきっかけになったが、実際の介入がない中では金利差のほうが強く効いた。'),
    ('【トピック2】欧州：SNBは据え置きでフラン安、CPIを前にドルの買い戻し（ユーロスイス 高値0.9329フラン付近）',
     'SNBは0.00%で据え置き、フラン高に対して介入する用意を改めて示した。ECBの利上げ観測との差が意識され、フランが売られた。'
     'ロンドンでは、FOMC後のドル売りに対してCPIを前に持ち高を整える買い戻しが入った。'
     '一方で世界的な株安が円買いを呼び、ドル円はドル高と円高が打ち消し合って161円付近から動かなかった。'),
    ('【トピック3】NY：CPIは予想どおりでも追加利上げの見方は崩れず、ドル全面高（ドル円 高値161.72円・ユーロドル 安値1.0757ドル）',
     'CPIは総合もコアも予想どおりだった。総合の前月比はガソリン安でマイナスになったが、コアの伸びは高いままで、FOMCのタカ派の見通しを覆す内容ではなかった。'
     '1月の追加利上げの織り込みが7〜8割に高まって米金利が上がり、ドルは主要通貨に対して買われた。'
     'AI関連企業の資金調達難への懸念でハイテク株が売られ、ダウは一時1,400ドルを超えて下げた。株安で円も買われたが、ドル買いの勢いが上回った。'
     '発表直後は上下に振れただけだったが、「予想どおり＝利上げの見方を変えない」と受け止められてから、ドル買いが続いた。'),
]

HANDOVER = ('本日（12/11金）への引継ぎ：昨日は、CPIが予想どおりで追加利上げの見方が崩れず、ドルが全面高になった一日だった。'
            'ドル円は161円台後半、ユーロドルは1.07ドル台半ば、ユーロ円は174円近辺、ポンドドルは1.29ドル台前半、ドルスイスは0.86フラン台後半で引けた。')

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
          <h3>📰 前日の相場振り返り（前営業日 2026-12-10 木）</h3>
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
        <p style="font-size:11px;color:var(--muted);margin-top:12px;">※ 時刻は日本時間（24時以降は翌日、25:00は12/12土01:00、28:00は12/12土04:00、28:15は12/12土04:15）。冬時間のため米東部時間+14時間で換算。00:30〜06:30の項目は本稿作成時点で発表済み・終了。複数の情報で一致した値を掲載し、一致を確認できない項目・数値には「（要確認）」を付記。重要度は米国 SS&gt;S&gt;AA&gt;A&gt;BB&gt;B&gt;C、その他 ◎&gt;○&gt;△&gt;×。「低」は低重要度の参考指標。</p>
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
