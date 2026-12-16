#!/usr/bin/env python3
"""2026-12-16 盘后速递 V3.0 生成脚本"""
import sys, os
sys.path.insert(0, 'v3')
os.chdir('/root/daily-news-insight')

from v3.generators.aftermarket import AftermarketGenerator
from components.layout import Section

DATE = "20261216"
gen = AftermarketGenerator(date_str=DATE, subtitle="2026.12.16 · 盘后速递")

# 1. 今日核心亮点
gen.add_today_highlight(
    "创业板指低开高走涨1.29%，人形机器人产业链全天爆发（空心杯电机+6.49%/机器人执行器+5.16%/华为机器人+5.06%），"
    "CPO/光芯片强势回流（通信设备净流入60.20亿居首），但全市场仅1512只上涨、3942只下跌，涨停35家/跌停36家，"
    "情绪温度偏低属于结构牛、指数牛、个股熊市。最高板二六三7天5板（数字经济大长腿），首开股份3板（地产），"
    "双环传动涨停获机构+北向合计净买入2.1亿，龙虎榜机构净买入2.28亿显示机构继续做多主线。"
)

# 2. 市场收盘总结
indices = [
    {'name': '上证指数', 'value': '3622.14', 'change': '-0.15%', 'up': False, 'icon': 'show_chart'},
    {'name': '深证成指', 'value': '10806.19', 'change': '+0.32%', 'up': True, 'icon': 'show_chart'},
    {'name': '创业板指', 'value': '2359.21', 'change': '+1.29%', 'up': True, 'icon': 'trending_up'},
    {'name': '科创50', 'value': '1343.79', 'change': '0.00%', 'up': True, 'icon': 'show_chart'},
]
gen.add_market_summary(indices=indices, volume="1.41万亿（+502亿）", northbound="参考近5日小幅净流入")

# 3. 情绪温度计
gen.add_sentiment_thermometer(temperature=38, volume="1.41万亿", up_count="1512", down_count="3942", limit_up_count="35")

# 4. 板块涨跌幅排行
up_sectors = [
    {'name': '通信设备', 'change': '+3.44%', 'up': True, 'leader': '兆龙互连+10.41%'},
    {'name': '电机（空心杯电机）', 'change': '+2.46%', 'up': True, 'leader': '鸣志电器+10.01%'},
    {'name': '自动化设备', 'change': '+2.18%', 'up': True, 'leader': '猎奇智能+11.42%'},
    {'name': '能源金属（锂矿）', 'change': '+1.72%', 'up': True, 'leader': '永杉锂业+10.04%'},
    {'name': '医疗服务CRO', 'change': '+1.60%', 'up': True, 'leader': '康龙化成+4.43%'},
    {'name': '元件/CPO/光芯片', 'change': '+1.35%', 'up': True, 'leader': '源杰科技+11.96%'},
    {'name': '煤炭', 'change': '+1.27%', 'up': True, 'leader': '板块轮动'},
]
down_sectors = [
    {'name': '美容护理', 'change': '-2.94%', 'up': False, 'leader': '医美化妆品全线回调'},
    {'name': '社会服务/旅游', 'change': '-2.19%', 'up': False, 'leader': '西安饮食/峨眉山A跌停'},
    {'name': '商贸零售', 'change': '-2.19%', 'up': False, 'leader': '中百/国芳/南宁百跌停'},
    {'name': '纺织服饰', 'change': '-1.71%', 'up': False, 'leader': '消费板块全面退潮'},
    {'name': '农林牧渔', 'change': '-1.55%', 'up': False, 'leader': '乳业/猪肉下跌'},
]
gen.add_sector_performance(up_sectors=up_sectors, down_sectors=down_sectors)

# 5. 盘面深度解读
strong_sectors = [
    {"name": "人形机器人/具身智能", "reason": "今日最强主线，空心杯电机+6.49%/机器人执行器+5.16%/华为机器人+5.06%，鸣志电器、兆威机电、双环传动、维宏股份20cm、雷赛智能、天奇股份、睿能科技批量涨停。催化：①赛力斯12.17将发布消费级四足机器人，AIROB已在龙兴工厂上岗；②OpenAI GPT-6.3 Astra原生音视频+24小时推理降低调试成本；③空心杯电机是灵巧手核心执行器，单机12-20个价值量千元级，国产替代率<10%弹性大。20日板块+19.9%属S级新主线启动段。"},
    {"name": "CPO/光通信/光芯片", "reason": "通信设备全天净流入60.20亿排名第一，光芯片+2.99%。催化：①源杰科技获A客户17.8亿大功率激光器芯片大单（涉密豁免披露，市场推测华为/英伟达链），涨11.96%；②中国移动266亿AI超节点集采公示；③中际旭创持续大额回购。源杰/航锦/青山纸业涨停，中际旭创+6%、天孚+6%、新易盛+5%。注意CPO吸金、算力芯片失血是主线内部分化。"},
    {"name": "能源金属/锂矿", "reason": "板块低开高走，永杉锂业涨停，盛新/融捷/赣锋/天齐涨幅居前。催化：Bernstein预测2027年锂价32500美元/吨（翻倍），碳酸锂涨4.6%至85060元/吨库存去化；固态电池国标启动（宁德/比亚迪参会）产业化加速。"},
    {"name": "半导体/元件/消费电子", "reason": "SEMI预计2026全球半导体设备销售1820亿美元+35.1%五年创纪录，电科芯片涨停、矽电+11%，元件净流入22.27亿，国产替代继续演绎。"},
]
weak_sectors = [
    {"name": "大消费全线退潮", "reason": "旅游/影视/零售/美容/纺织/乳业/白酒集体下跌，是资金切科技跷跷板。西安饮食、峨眉山A、桂林旅游、国芳、中百、南宁百货批量跌停。消费连续3日加速杀跌是机构年底调仓，短期不抄底。"},
    {"name": "算力芯片/先进封装", "reason": "上午TSMC涨价驱动高开，午盘科创50从+2.48%跳水至收平（-3.67%振幅），华海诚科-1.92%、长电科技-0.16%，板块高位分歧，持仓注意风险。"},
    {"name": "房地产/金融", "reason": "首开股份3板一字但板块未跟随，银行/IT服务资金净流出，权重搭台弱化，资金集中科技小票博弈。"},
]
core_view = ("今日定性'缩量修复+主线分化+个股退潮'：指数靠机器人+光模块权重撑住（创业板+1.29%），3942只下跌+36家跌停"
             "说明赚钱效应差，是机构抱团科技的结构行情，与9月底-10月初机器人第一波启动相似。关键信号：①CPO龙头源杰17.8亿大单"
             "+中际旭创连续回购，光模块业绩确定性再成共识；②双环传动机构买3.84亿/卖3.55亿/北向净买1.83亿，多空分歧但北向坚定做多；"
             "③华东重机一字跌停/利通电子跌停，高位题材补跌是退潮期特征；④1.41万亿放量未破1.5万亿非趋势拐点。"
             "策略：围绕人形机器人+光模块S级主线高抛低吸，铜冠铜箔/风华高科沾边新主线持有，雅克长上影放量警示短线风险，"
             "*ST建艺严格止损，英维克液冷龙头持有。")
gen.add_market_deep_analysis(strong_sectors=strong_sectors, weak_sectors=weak_sectors, core_view=core_view)

print("Sections 1-5 done")

# 6. 持仓股深度诊断
holdings_css = """
<style>
.holding-card{background:rgba(30,30,50,0.5);border:1px solid rgba(255,255,255,0.08);border-radius:16px;padding:20px 22px;margin-bottom:16px;box-shadow:0 2px 12px rgba(0,0,0,0.25);}
.holding-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,0.06);}
.holding-name{font-size:18px;font-weight:700;color:#f1f5f9;}
.holding-code{font-size:12px;color:#94a3b8;margin-left:8px;}
.holding-price{font-size:22px;font-weight:800;}
.holding-change{font-size:13px;font-weight:600;margin-left:8px;}
.up{color:#ef4444;}.down{color:#10b981;}.flat{color:#94a3b8;}
.holding-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:14px;}
.stat-box{background:rgba(255,255,255,0.04);border-radius:10px;padding:10px 12px;text-align:center;}
.stat-label{font-size:11px;color:#94a3b8;margin-bottom:4px;}
.stat-value{font-size:14px;font-weight:700;color:#e2e8f0;}
.holding-body{font-size:13px;color:#cbd5e1;line-height:1.8;}
.holding-body strong{color:#f1f5f9;}
.action-tag{display:inline-block;font-size:12px;font-weight:700;padding:3px 10px;border-radius:8px;margin-right:6px;}
.action-hold{background:rgba(59,130,246,0.2);color:#60a5fa;}
.action-buy{background:rgba(16,185,129,0.2);color:#34d399;}
.action-sell{background:rgba(239,68,68,0.2);color:#f87171;}
.action-stop{background:rgba(245,158,11,0.2);color:#fbbf24;}
.price-tag{display:inline-block;font-size:12px;padding:2px 8px;border-radius:6px;background:rgba(255,255,255,0.06);color:#cbd5e1;margin:2px 3px;}
</style>
"""

holdings_html = holdings_css

# 英维克 002837
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">英维克</span><span class="holding-code">002837 · 液冷散热</span></div><div><span class="holding-price up">34.94</span><span class="holding-change up">+0.75%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">7.76亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">1.96%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">35.55/33.87</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">4.84%</div></div>
</div>
<div class="holding-body">
<strong>当日表现：</strong>液冷龙头英维克今日小幅高开后震荡上行，收盘34.94元涨0.75%，成交7.76亿小幅缩量，换手1.96%健康，最高35.55元试盘前高，最低33.87元5日线支撑，全天带下影线小阳线强势整理。<br>
<strong>技术面：</strong>站上5日（34.30）/10日线，20日线33.20元中期支撑；上方压力36.50-37.20元密集成交区，MACD红柱放大KDJ金叉向上未超买，1.96%低换手显示浮筹少筹码锁定良好，主力控盘度高。<br>
<strong>资金/逻辑：</strong>今日算力硬件高开低走（科创50从+2.48%回落收平），英维克作为液冷龙头抗跌明显，资金对AI算力散热确定性高的环节仍有信仰；中国移动266亿AI超节点集采落地带动IDC/液冷需求预期。<br>
<strong>操作建议：</strong><span class="action-tag action-hold">持有</span>底仓不动，<span class="price-tag">34.00以下</span>小加5%，<span class="price-tag">36.50以上</span>第一次触减1/4，<span class="price-tag">37.20突破站稳</span>看40元，<span class="price-tag">跌破33.00（20日线）</span>止损减1/3。
</div></div>
"""

# 铜冠铜箔 301217
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">铜冠铜箔</span><span class="holding-code">301217 · PCB铜箔/锂电铜箔</span></div><div><span class="holding-price up">63.22</span><span class="holding-change up">+1.17%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">7.15亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">1.37%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">64.46/61.10</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">5.38%</div></div>
</div>
<div class="holding-body">
<strong>当日表现：</strong>低开61.52元（-1.55%）后快速拉升，最高冲64.46（+3.15%），收盘63.22涨1.17%，探底回升中阳线，成交7.15亿，换手1.37%低换手锁仓特征，PCB上游铜箔核心标的。<br>
<strong>技术面：</strong>最低61.10元精准回踩10日线反弹，强支撑60元整数关（前期平台+20日线）；压力65元（今日高点+前高连线）、68元（11月反弹高点）。当前站上5/10日线短期趋势转多。<br>
<strong>资金/逻辑：</strong>今日PCB板块走强（深圳瑞捷+11%、杰普特/劲拓/超声电子跟涨），催化是PCB设备厂反馈下半年订单好于上半年、部分排产至2027年底、50-70%扩产资金购置设备。铜冠铜箔是国内PCB高频铜箔龙头直接受益AI服务器PCB升级（800G/1.6T光模块配套高速铜箔），叠加锂电铜箔触底双轮驱动。<br>
<strong>操作建议：</strong><span class="action-tag action-buy">持有+低吸</span>PCB新催化继续持有，<span class="price-tag">61以下</span>加仓10%（10日线回踩），<span class="price-tag">65突破</span>加5%看68-70，<span class="price-tag">68-70</span>第一目标减1/3，<span class="price-tag">跌破59.50（20日线）</span>止损减1/2。
</div></div>
"""

# 雅克科技 002409
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">雅克科技</span><span class="holding-code">002409 · 电子化学品/HBM前驱体</span></div><div><span class="holding-price down">87.03</span><span class="holding-change down">-0.72%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">15.74亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">5.64%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">89.70/85.60</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">4.68%</div></div>
</div>
<div class="holding-body">
<strong>当日表现：</strong>平开85.60元后一度冲高89.70（+2.33%），受半导体午盘跳水拖累回落，收盘87.03跌0.72%，收长上影小阴线，成交15.74亿明显放量，换手5.64%短线分歧加大。<br>
<strong>技术面：</strong>最高89.70元正好触及90元整数关压力（11月30日向上缺口回补后第一压力位），长上影显示上方抛压重；下方支撑85元（今日低点+5日线）、83元（缺口下沿+20日线）；MACD红柱缩短KDJ高位死叉风险，trend=sideways震荡。<br>
<strong>资金/逻辑：</strong>HBM前驱体+电子特气核心标的，近期受SEMI报告+存储涨价反复催化，但今日科创50高开跳水3.67%振幅（华海/墨芯/佰维大跌）显示HBM/电子化学品短线获利盘丰厚分歧。15.74亿成交额持仓股最高，5.64%换手筹码松动。<br>
<strong>操作建议：</strong><span class="action-tag action-sell">逢高减仓</span>长上影+放量警示，<span class="price-tag">89以上</span>反弹减机动仓1/3，<span class="price-tag">85跌破</span>减至底仓30%，<span class="price-tag">82-83</span>（缺口+20日线）再评估，<span class="price-tag">90站稳</span>才重新看100，<span class="price-tag">跌破80</span>全止损。
</div></div>
"""

# *ST建艺 002789
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">*ST建艺</span><span class="holding-code">002789 · ST风险警示</span></div><div><span class="holding-price down">6.87</span><span class="holding-change down">-4.18%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">0.17亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">1.61%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">7.17/6.86</div></div>
<div class="stat-box"><div class="stat-label">状态</div><div class="stat-value" style="color:#f87171;">跌停封死</div></div>
</div>
<div class="holding-body">
<strong>当日表现：</strong>以跌停价7.17元开盘，盘中短暂撬开后快速封死跌停，收盘6.87跌4.18%（ST5%跌停），成交0.17亿极度缩量，换手1.61%，跌停封单沉重卖压未释放。<br>
<strong>技术面：</strong>连续跌停技术指标失效，0.17亿成交说明无买盘承接，明日大概率继续低开跌停。<br>
<strong>风险提示：</strong>*ST存在退市风险，单票仓位必须≤5%、跌停不补仓、开板即评估。年底ST退市预期+重组不明朗双重压制。<br>
<strong>操作建议：</strong><span class="action-tag action-stop">严格止损</span><span class="price-tag">明日若一字跌停挂跌停价排队出逃</span>，<span class="price-tag">打开跌停反弹至7元以上立即清仓</span>，<strong style="color:#f87171;">严禁补仓抄底ST股！</strong>ST纪律是生命线，宁可割肉不留退市风险。
</div></div>
"""

# 风华高科 000636
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">风华高科</span><span class="holding-code">000636 · MLCC国产龙头/Q3净利+470%</span></div><div><span class="holding-price up">30.18</span><span class="holding-change up">+0.87%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">14.59亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">4.23%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">30.82/29.25</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">5.25%</div></div>
</div>
<div class="holding-body">
<strong>当日表现：</strong>低开29.48元后震荡走高，最高冲30.82（+3.01%），收盘30.18涨0.87%，探底回升小阳线，成交14.59亿持平，换手4.23%健康活跃，从11月初建仓价33.12元调整至30.18回调-8.9%属良性调整。<br>
<strong>技术面：</strong>signal=hold（偏向买入），RSI6超卖，4个未回补向下缺口显示上方套牢但反弹动能积累；最低29.25逼近30日线29元关键支撑后拉回，支撑29/28元（前期平台），压力31.50（20日线）、33.12（建仓成本/前高）。<br>
<strong>资金/逻辑：</strong>元件板块+1.35%/净流入22.27亿，风华作为MLCC国产替代龙头受益AI服务器/机器人/汽车电子MLCC用量激增（单机价值量翻倍），Q3单季净利+470%业绩拐点已现，持仓中基本面向好+调整充分+信号偏买入的优质标的。<br>
<strong>操作建议：</strong><span class="action-tag action-buy">持有+加仓</span>元件资金流入+技术超卖是加仓良机，<span class="price-tag">29.0-29.5</span>加10%（30日线支撑），<span class="price-tag">跌破28</span>再加10%（黄金坑），<span class="price-tag">31.50突破</span>看33-35，<span class="price-tag">35以上</span>减1/3，<span class="price-tag">跌破27.50</span>止损。
</div></div>
"""

# 华海诚科 + 长电科技 简要诊断
holdings_html += """
<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">华海诚科</span><span class="holding-code">688535 · 环氧塑封料/HBM材料</span></div><div><span class="holding-price down">94.16</span><span class="holding-change down">-1.92%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">8.83亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">6.54%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">97.80/93.10</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">4.90%</div></div>
</div>
<div class="holding-body">
<strong>操作建议：</strong><span class="action-tag action-sell">反弹减仓</span>冲高回落+6.54%高换手是短线分歧信号，<span class="price-tag">96-97</span>反弹减1/3，<span class="price-tag">90跌破</span>减至底仓，<span class="price-tag">80-85</span>三档击球区按深度报告执行。
</div></div>

<div class="holding-card">
<div class="holding-header"><div><span class="holding-name">长电科技</span><span class="holding-code">600584 · 先进封装龙头</span></div><div><span class="holding-price flat">55.69</span><span class="holding-change flat">-0.16%</span></div></div>
<div class="holding-grid">
<div class="stat-box"><div class="stat-label">成交额</div><div class="stat-value">26.88亿</div></div>
<div class="stat-box"><div class="stat-label">换手率</div><div class="stat-value">2.69%</div></div>
<div class="stat-box"><div class="stat-label">最高/最低</div><div class="stat-value">56.78/54.88</div></div>
<div class="stat-box"><div class="stat-label">振幅</div><div class="stat-value">3.41%</div></div>
</div>
<div class="holding-body">
<strong>操作建议：</strong><span class="action-tag action-hold">持有</span>高位震荡十字星，先进封装长逻辑不变，<span class="price-tag">54.50（20日线）</span>支撑不破持有，<span class="price-tag">58突破</span>加仓，<span class="price-tag">52跌破</span>减仓。
</div></div>
"""

gen._components.append(Section(title="💼 持仓股深度诊断（7只全覆盖）", content=holdings_html, icon="briefcase"))
print("Section 6 (holdings) done")

# 7. 龙虎榜深度解读
lhb_css = """
<style>
.lhb-card{background:rgba(30,30,50,0.5);border:1px solid rgba(255,255,255,0.08);border-radius:16px;padding:18px 22px;margin-bottom:14px;}
.lhb-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;}
.lhb-name{font-size:16px;font-weight:700;color:#f1f5f9;}
.lhb-seat{font-size:12px;color:#fbbf24;margin-left:8px;}
.lhb-price{font-size:18px;font-weight:800;color:#ef4444;}
.lhb-body{font-size:13px;color:#cbd5e1;line-height:1.75;}
.lhb-tag{display:inline-block;padding:2px 8px;border-radius:6px;font-size:11px;font-weight:600;margin-right:6px;}
.tag-inst{background:rgba(245,158,11,0.2);color:#fbbf24;}
.tag-north{background:rgba(59,130,246,0.2);color:#60a5fa;}
.tag-youzi{background:rgba(168,85,247,0.2);color:#c084fc;}
.tag-retail{background:rgba(107,114,128,0.2);color:#9ca3af;}
</style>
"""
lhb_html = lhb_css + """
<p style="font-size:13px;color:#94a3b8;margin-bottom:14px;">
📊 机构合计买入25.83亿、卖出23.55亿，<strong style="color:#10b981;">净买入2.28亿</strong>（连续3日净流入，机构继续做多主线）；
北向资金集中买入机器人/CPO龙头（双环传动1.83亿、青山纸业0.68亿）；游资席位集中在二六三（华鑫系上海三家做T出货）。
</p>

<div class="lhb-card">
<div class="lhb-head"><div><span class="lhb-name">双环传动(002472) · 机器人执行器/RV减速器</span><span class="lhb-seat">🏛️机构博弈 · 🌊北向加仓</span></div><span class="lhb-price">+10.01% 涨停</span></div>
<div class="lhb-body">
<span class="lhb-tag tag-inst">机构买3.84亿</span><span class="lhb-tag tag-inst">机构卖3.55亿</span><span class="lhb-tag tag-north">北向净买1.83亿</span><span class="lhb-tag tag-inst">机构净买2825万</span><br>
<strong>数据：</strong>收49.78元涨停，成交40.46亿巨量，换手10.87%。<br>
<strong>席位：</strong>机构双向3.84/3.55亿是老机构兑现+新机构高位接盘的大分歧，北向净买1.83亿态度坚决，总净买2.11亿承接强。<br>
<strong>持续性：⭐⭐⭐⭐ 4星。</strong>机器人执行器龙头+机构+北向共振，巨量换手说明筹码充分交换，明日高开缩量封板看3板；低开高走不破46元是换手牛股。<br>
<strong>关注价：</strong>46元支撑/52元压力，回踩47-48可小仓位关注。
</div></div>

<div class="lhb-card">
<div class="lhb-head"><div><span class="lhb-name">二六三(002467) · 数字经济/AI应用</span><span class="lhb-seat">🔥7天5板 · 游资主战场</span></div><span class="lhb-price">+10.15% 大长腿涨停</span></div>
<div class="lhb-body">
<span class="lhb-tag tag-youzi">游资主导</span><span class="lhb-tag tag-north">北向净卖657万</span><span class="lhb-tag tag-retail">营业部净卖2883万</span><br>
<strong>数据：</strong>收涨停，成交30.34亿，换手36.12%极高，振幅21.33%（深水拉涨停大长腿）。<br>
<strong>席位：</strong>买一国新北京（8115万）+买二国泰海通上海（6388万）一线游资接力；卖一华鑫上海瑞平（8662万）+华鑫金山（6037万）+华鑫深圳（5718万）华鑫系三家合计出货超2亿，典型"华鑫做T出货+新游资接力"。龙虎榜净卖3540万。<br>
<strong>持续性：⭐⭐ 2星（风险高）。</strong>7天5板+36%极高换手+老游资出货，进入情绪博弈后期不追高。明日不能快速封板则见顶。<br>
<strong>关注：</strong>不追高观望，持有者跌破开盘价（约7.2）离场。
</div></div>

<div class="lhb-card">
<div class="lhb-head"><div><span class="lhb-name">青山纸业(600103) · CPO/光通信低价股</span><span class="lhb-seat">🌊北向独买</span></div><span class="lhb-price">+10.06% 涨停</span></div>
<div class="lhb-body">
<span class="lhb-tag tag-north">北向净买6844万</span><span class="lhb-tag tag-youzi">游资跟风</span><br>
<strong>数据：</strong>收3.50元涨停，成交12.33亿，换手16.39%。<br>
<strong>席位：</strong>沪股通净买6844万绝对主力，青山因持股光芯片标的+低价股属性被选为CPO跟风。<br>
<strong>持续性：⭐⭐⭐ 3星。</strong>低价股+北向独买+CPO主线，明日有连板预期但纯题材炒作，需CPO板块配合。<br>
<strong>关注：</strong>不追高，回调3.2附近小仓关注，破3.10止损。
</div></div>

<div class="lhb-card">
<div class="lhb-head"><div><span class="lhb-name">铁流股份(603926) · 机器人传动部件</span><span class="lhb-seat">🏛️机构独买</span></div><span class="lhb-price">涨停 机构净买8252万</span></div>
<div class="lhb-body">
<span class="lhb-tag tag-inst">机构净买8252万</span><br>
<strong>解读：</strong>机器人离合器/传动部件标的，机构专用席位净买8252万，是龙虎榜机构净买最大的非龙头标的，说明机构在机器人主线扩散至二线零部件。<br>
<strong>持续性：⭐⭐⭐⭐ 4星。</strong>机构独买+机器人扩散，明日溢价高，列入重点观察。
</div></div>

<div class="lhb-card">
<div class="lhb-head"><div><span class="lhb-name">猎奇智能(301661) · 自动化设备/机器人</span><span class="lhb-seat">🏛️机构出货</span></div><span class="lhb-price">+11.42% 20cm涨停</span></div>
<div class="lhb-body">
<span class="lhb-tag tag-inst">机构净卖4756万</span><br>
<strong>解读：</strong>自动化设备龙头20cm涨停但机构净卖4756万获利兑现。<strong>持续性：⭐⭐⭐ 3星。</strong>板块强但机构出货，明日冲高回落概率大不追高。
</div></div>
"""
gen._components.append(Section(title="🐉 龙虎榜深度解读（5只重点）", content=lhb_html, icon="award"))
print("Section 7 (longhubang) done")

# 8. 重点关注标的
watch_css = """
<style>
.watch-card{background:rgba(30,30,50,0.5);border:1px solid rgba(255,255,255,0.08);border-radius:16px;padding:18px 22px;margin-bottom:14px;border-left:4px solid #60a5fa;}
.watch-head{display:flex;justify-content:space-between;margin-bottom:10px;}
.watch-name{font-size:16px;font-weight:700;color:#f1f5f9;}
.watch-tag{display:inline-block;padding:3px 10px;border-radius:8px;font-size:11px;font-weight:700;margin-left:6px;}
.tag-buy{background:rgba(16,185,129,0.2);color:#34d399;}
.tag-watch{background:rgba(59,130,246,0.2);color:#60a5fa;}
.tag-risk{background:rgba(239,68,68,0.2);color:#f87171;}
.watch-body{font-size:13px;color:#cbd5e1;line-height:1.75;}
.price-line{margin-top:8px;font-size:12px;}
.price-line span{display:inline-block;padding:2px 8px;margin:2px;border-radius:4px;background:rgba(255,255,255,0.05);}
</style>
"""
watch_html = watch_css + """
<div class="watch-card">
<div class="watch-head"><div><span class="watch-name">鸣志电器(603728)</span><span class="watch-tag tag-buy">⭐重点关注</span></div><span style="color:#ef4444;font-weight:700;">+10.01% 空心杯电机龙头</span></div>
<div class="watch-body">
<strong>买入逻辑：</strong>①空心杯电机是人形机器人灵巧手核心，单机12-20个价值量1500-2000元/台，鸣志是国内稀缺量产龙头（份额第一）；②空心杯电机板块+6.49%鸣志T字涨停换手充分是龙一；③赛力斯四足机器人12.17发布+GPT-6.3催化，宇树/智元/傅利叶均为客户；④量能显示机构进场。<br>
<div class="price-line"><span>🎯目标58-62元（+20%）</span><span>📍买入45-47（回踩5日线）</span><span>🛑止损42元</span><span>💰仓位≤10%</span></div>
</div></div>

<div class="watch-card">
<div class="watch-head"><div><span class="watch-name">源杰科技(688498)</span><span class="watch-tag tag-buy">⭐光芯片核心</span></div><span style="color:#ef4444;font-weight:700;">+11.96% 17.8亿大单催化</span></div>
<div class="watch-body">
<strong>买入逻辑：</strong>①获A客户17.8亿大功率激光器芯片订单（占2025营收约70%）业绩确定性极高；②光芯片是CPO最核心国产替代环节，源杰是国内25G/50G/100G激光器芯片稀缺龙头；③涨11.96%未涨停（科创板20cm）分歧但承接强，中际旭创+6%/天孚+6%跟涨；④12.21小非解禁17.94万股压力不大。<br>
<div class="price-line"><span>🎯目标200-220元</span><span>📍买入160-165（回踩5日线）</span><span>🛑止损150元</span><span>💰仓位≤8%</span></div>
</div></div>

<div class="watch-card">
<div class="watch-head"><div><span class="watch-name">兆威机电(003021)</span><span class="watch-tag tag-watch">机器人执行器2连板</span></div><span style="color:#ef4444;font-weight:700;">+10.00% 2连板</span></div>
<div class="watch-body">
<strong>关注逻辑：</strong>①华为机器人+5.06%，兆威是华为机器人核心供应商（微型传动/精密齿轮箱），2连板龙二；②成交8.77亿换手4.37%封单1.32亿封板质量高；③268亿市值连板后追高风险大。<strong>等待回调，不追高。</strong><br>
<div class="price-line"><span>🎯目标115-120元</span><span>📍关注88-90元（5日线回调）</span><span>🛑不追高</span></div>
</div></div>

<div class="watch-card">
<div class="watch-head"><div><span class="watch-name">利通电子(603629)</span><span class="watch-tag tag-risk">⚠️风险警示</span></div><span style="color:#10b981;font-weight:700;">跌停-10% 美指控黑天鹅</span></div>
<div class="watch-body">
<strong>风险：</strong>①12.15晚董事长邵树伟辞职，12.8美国司法部追加起诉书指控其向中国转运英伟达先进芯片服务器违反出口管制；②今日跌停报53.92元；③美指控若坐实面临严重处罚是黑天鹅。<br>
<div class="price-line"><span>⚠️回避，持有者任何反弹立即止损离场</span></div>
</div></div>
"""
gen._components.append(Section(title="🔭 重点关注标的（4只）", content=watch_html, icon="star"))
print("Section 8 (watchlist) done")

# 9. 明日关键预判
predictions = [
    {"name": "人形机器人主线", "direction": "看涨", "confidence": 75,
     "reason": "催化密集：赛力斯12.17四足机器人发布+GPT-6.3降低训练成本+鸣志/兆威/双环/维宏批量涨停+机构北向共振进场，是当前最强S级主线，明日大概率继续发酵但会分化，重点关注空心杯电机/执行器/减速器龙头。"},
    {"name": "CPO/光模块", "direction": "看涨", "confidence": 70,
     "reason": "源杰17.8亿大单+中国移动266亿集采+中际旭创持续回购，光模块业绩确定性再成共识，通信设备单日净流入60亿强信号。注意今日CPO与算力芯片分化，资金选了光模块而非算力芯片。"},
    {"name": "大消费(旅游/零售/医美)", "direction": "看跌", "confidence": 80,
     "reason": "连续3日加速杀跌+机构年底调仓+无催化，西安饮食/峨眉山A/中百/国芳批量跌停是资金离场信号，短期不抄底。"},
    {"name": "上证指数", "direction": "震荡", "confidence": 65,
     "reason": "1.41万亿放量未破1.5万亿非趋势拐点，3942只下跌赚钱效应差，但机构抱团科技支撑指数，预计3600-3660区间震荡。"},
    {"name": "锂矿/能源金属", "direction": "震荡", "confidence": 60,
     "reason": "Bernstein锂价预测+碳酸锂涨价催化，但属反弹而非反转（供需基本面未根本改善），永杉锂业等以题材炒作为主，持续性需观察。"},
]
gen.add_tomorrow_prediction(predictions)
print("Section 9 (predictions) done")

# 10. 明日操作策略
plan = """
<div style="background:rgba(30,30,50,0.5);border-radius:16px;padding:22px;border:1px solid rgba(255,255,255,0.08);">
<h3 style="color:#f1f5f9;margin:0 0 14px 0;font-size:15px;">🎯 大盘判断：结构行情，轻指数重个股</h3>
<p style="margin:0 0 12px 0;">
今日典型"指数红盘、个股惨跌"机构抱团行情，创业板+1.29%全靠机器人+光模块权重撑住，3942只下跌+36家跌停说明大部分股票亏钱。
定性：退潮中段+新主线启动（机器人空心杯电机/执行器），明日继续分化，主线强者恒强、非主线继续阴跌。
</p>

<h3 style="color:#f1f5f9;margin:14px 0 10px 0;font-size:15px;">📊 仓位建议：总仓位6-7成（不满仓不空仓）</h3>
<ul style="margin:0;padding-left:20px;font-size:13px;line-height:2;">
<li><strong style="color:#60a5fa;">科技主线（机器人+CPO）</strong>：4-5成（核心仓位）</li>
<li><strong style="color:#94a3b8;">半导体/先进封装</strong>：1成（观察减仓）</li>
<li><strong style="color:#94a3b8;">MLCC/被动元件</strong>：1成（风华高科持有加仓）</li>
<li><strong style="color:#f87171;">现金</strong>：2-3成（留子弹等机会）</li>
<li><strong style="color:#f87171;">ST股</strong>：<strong style="color:#ef4444;">明日全部清仓*ST建艺</strong>，不抱幻想</li>
</ul>

<h3 style="color:#f1f5f9;margin:14px 0 10px 0;font-size:15px;">📋 具体买卖计划（严格执行）</h3>
<table style="width:100%;border-collapse:collapse;font-size:13px;">
<thead><tr style="background:rgba(255,255,255,0.05);">
<th style="padding:8px;text-align:left;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,0.08);">标的</th>
<th style="padding:8px;text-align:left;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,0.08);">操作</th>
<th style="padding:8px;text-align:left;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,0.08);">价位</th>
</tr></thead>
<tbody>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">*ST建艺</td><td style="padding:8px;color:#ef4444;font-weight:600;">清仓</td><td style="padding:8px;">明日开盘跌停价挂单出逃</td></tr>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">雅克科技</td><td style="padding:8px;color:#fbbf24;">减仓1/3</td><td style="padding:8px;">89元以上反弹卖出，85跌破减至底仓</td></tr>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">风华高科</td><td style="padding:8px;color:#10b981;">加仓10%</td><td style="padding:8px;">29-29.5元区间加仓</td></tr>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">铜冠铜箔</td><td style="padding:8px;color:#10b981;">持有+加仓</td><td style="padding:8px;">61元以下加10%，65突破看68元</td></tr>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">英维克</td><td style="padding:8px;color:#60a5fa;">持有</td><td style="padding:8px;">34以下小加，37突破看40元</td></tr>
<tr><td style="padding:8px;border-bottom:1px solid rgba(255,255,255,0.04);">鸣志电器</td><td style="padding:8px;color:#10b981;">新建仓</td><td style="padding:8px;">回踩45-47分批建仓≤10%</td></tr>
<tr><td style="padding:8px;">华海诚科/长电科技</td><td style="padding:8px;color:#fbbf24;">持有观望</td><td style="padding:8px;">跌破支撑减仓，不加仓</td></tr>
</tbody>
</table>

<h3 style="color:#f1f5f9;margin:14px 0 10px 0;font-size:15px;">⚠️ 明日重点关注事件</h3>
<ul style="margin:0;padding-left:20px;font-size:13px;line-height:1.9;">
<li>赛力斯四足机器人发布会（12月17日）— 机器人催化落地，注意"买预期卖事实"风险</li>
<li>双环传动/鸣志电器龙虎榜数据 — 验证机构是否持续加仓机器人</li>
<li>源杰科技17.8亿大单持续性 — 光模块能否接力成为第二主线</li>
<li>成交额能否突破1.5万亿 — 决定是否趋势性行情</li>
<li>大消费是否止跌 — 判断资金跷跷板效应是否结束</li>
</ul>
</div>
"""
gen.add_trading_plan(plan)
print("Section 10 (plan) done")

# 11. 晚间重要新闻
news_list = [
    {"title": "源杰科技获A客户17.8亿大功率激光器芯片采购订单",
     "content": "12月15日晚公告收到A客户约17.8亿元（不含税）大功率激光器芯片采购订单，已履行涉密豁免程序，将积极影响业绩。15.96万股股权激励12.21解除限售。",
     "time": "12-15 20:30", "source": "公司公告", "tag": "S级催化", "tag_variant": "danger"},
    {"title": "中国移动266亿AI超节点集采公示7位中标候选人",
     "content": "中国移动2026-2027年AI超节点设备第二批集采公示，静态测算总规模约266.56亿元，河南昆仑技术21.05%份额居首，华鲲振龙等7家入围。",
     "time": "12-15 22:29", "source": "中国移动", "tag": "算力", "tag_variant": "primary"},
    {"title": "赛力斯12.17将发布消费级四足机器人",
     "content": "赛力斯物理AI品牌AIROB，人形机器人已进重庆龙兴工厂上岗，12.17发布首款消费级四足机器人，国内十余家车企进入机器人赛道。",
     "time": "12-14", "source": "赛力斯", "tag": "机器人", "tag_variant": "danger"},
    {"title": "OpenAI发布GPT-6.3 Astra原生音视频理解",
     "content": "实现原生音视频+最长24小时持续自主推理，真机测评零样本操作与灵巧手表现大幅提升，压低机器人数据采集与调试成本。",
     "time": "12-16", "source": "OpenAI", "tag": "AI", "tag_variant": "primary"},
    {"title": "SEMI：2026全球半导体设备销售1820亿美元+35.1%",
     "content": "国际半导体产业协会年终预测，2026年全球半导体设备销售额1820亿美元同比+35.1%连续五年创纪录。广发认为海外限制升级将推动算力采购向国产倾斜。",
     "time": "12-16", "source": "SEMI", "tag": "半导体", "tag_variant": "primary"},
    {"title": "中际旭创12月15日回购11.98万股耗资近5000万",
     "content": "回购价408-418.98元耗资4996万，截至9月已完成近50亿回购，11月董事长再提20-40亿新回购计划。",
     "time": "12-16 12:57", "source": "公司公告", "tag": "回购", "tag_variant": "success"},
    {"title": "利通电子董事长辞职，美指控风险发酵跌停",
     "content": "12.15晚公告邵树伟辞职。12.8美国司法部追加起诉书指控其向中国转运英伟达先进芯片服务器涉嫌违反出口管制。今日跌停报53.92元。",
     "time": "12-16", "source": "公司公告", "tag": "风险", "tag_variant": "warning"},
    {"title": "固态锂电池国标启动 宁德比亚迪参会",
     "content": "固态锂电池和电池组安全技术规范国标启动，宁德/比亚迪参会，行业由技术攻关进入标准制定与产业化准备。11月新能源汽车销量205万辆同比+12.5%。",
     "time": "12-16", "source": "行业新闻", "tag": "新能源", "tag_variant": "primary"},
]
gen.add_evening_news(news_list)
print("Section 11 (news) done")

# 12. 风险提示
risks = [
    "机器人主线短期涨幅大（空心杯电机20日+19.9%），赛力斯12.17发布会可能'买预期卖事实'见光死，追高仓位严格止损",
    "科创50今日高开低走振幅3.67%，半导体/先进封装/HBM板块高位分歧，华海/雅克等持仓股短线波动加大",
    "*ST建艺跌停流动性枯竭退市风险持续，必须严格执行ST股止损纪律明日清仓",
    "利通电子美指控事件可能蔓延至其他涉美出口管制企业，算力硬件出口风险持续关注",
    "大消费连续杀跌可能引发机构赎回负反馈，若基金重仓股补跌则科技主线也会受拖累",
    "1.41万亿未破1.5万亿关键阈值，若缩量至1.3万亿以下则反弹结束重回调整",
    "年底机构排名战+结账压力，高位股获利兑现意愿强，控制仓位不宜满仓",
]
gen.add_risk_warning(risks)
print("Section 12 (risks) done")

# 发布
result = gen.publish()
print("=" * 60)
print("PUBLISH RESULT:", result)
print("=" * 60)
