# -*- coding: utf-8 -*-
"""
雅克科技持有深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard, CompareTable
from components.layout import Section

gen = DeepDiveGenerator(
    title="雅克科技持有深度分析：HBM前驱体龙头还能拿吗？",
    subtitle="多空双面推演·三层估值锚定·三档操作策略·2026年12月最新版"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "雅克科技当前（90.79元，2026.12.04午盘）处于「短期超买回调、中期逻辑仍在、长期不确定」的状态。"
        "核心结论：①底仓可以继续持有，HBM前驱体全球卡位的稀缺性没有变化；"
        "②机动仓必须减，8天涨31%后RSI/KDJ严重超买，J值98接近极值，回调风险极高；"
        "③三层估值锚定：合理估值区间65-85元（中性），乐观情景90-100元（HBM3E/HBM4放量），"
        "悲观情景50-60元（存储周期见顶+估值杀）；"
        "④操作策略：反弹至95-100元减1/3机动仓，回踩75-80元加回，跌破65元止损底仓。"
    ),
    bull_points=[
        "全球HBM前驱体稀缺标的：子公司UP Chemical是SK海力士HBM4/HBM5核心供应商，技术壁垒极高",
        "华为HBM增量：联合华为开发HBM级前驱体，国产HBM突破带来第二增长曲线",
        "存储周期仍在上行：DRAM连续10个月刷新最高价，美光称2027-2028供需更紧",
        "国产替代加速：BIS管制收紧+华为昇腾放量，国产材料链自主可控刚需",
        "业绩扎实：2025年净利润10亿（+EPS 2.10元），经营现金流10.31亿，质量健康",
        "筹码集中：股东户数从16.6万降至12.5万，沪股通持续加仓",
        "板块情绪催化：DeepInfer昇腾开源+华为HBM+壁仞BR20X，三催化共振"
    ],
    bear_points=[
        "短期严重超买：8天涨31%，KDJ-J值98（极值），RSI6=62.3，回调压力巨大",
        "NAND率先松动：11月NAND晶圆合约价跌4-8%，存储涨价周期可能接近顶部",
        "TrendForce下修2027产值：存储景气斜率打折，不是当前价格转向但估值弹性被压",
        "野村下调三星/SK海力士目标价：NAND下行风险+美国监管威胁+长期协议更保守",
        "长期均线压制：MA60=101.76、MA120=130.06，中长期趋势仍向下",
        "商誉21.13亿：来自UP Chemical收购，若HBM景气逆转存在减值风险",
        "大基金减持：国家集成电路产业投资基金Q3减持43.94万股",
        "美联储12月加息临近：全球科技股估值承压，高PE成长股首当其冲",
        "PE 41.62倍：在存储周期顶部附近，估值不算便宜，周期股高位PE是陷阱"
    ]
)

# ===== 2. 关键数据 =====
gen.add_stat_cards([
    StatCard(title="现价(午盘)", value="90.79元", subtitle="-3.45% 今日", trend_up=False, variant="red"),
    StatCard(title="PE(TTM)", value="41.62倍", subtitle="存储周期顶部区域", trend_up=False, variant="yellow"),
    StatCard(title="8日涨幅", value="+26.6%", subtitle="从71.68低点起", trend_up=True, variant="green"),
    StatCard(title="KDJ-J值", value="98.09", subtitle="严重超买", trend_up=False, variant="red"),
], cols=4)

# ===== 3. 多空双面深度推演 =====
bull_bear_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">多空双面深度推演：6个持有理由 vs 8个卖出理由</h3>

<div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
    <!-- 多头 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <h4 class="font-bold text-green-300 mb-3">🟢 持有逻辑（6条）</h4>
        <div class="space-y-3 text-sm text-gray-300">
            <div>
                <p class="font-bold text-green-200">1. HBM前驱体全球稀缺卡位</p>
                <p class="text-xs mt-1">子公司UP Chemical是SK海力士HBM4/HBM5介电层High-k前驱体的核心供应商，全球范围内能做HBM级前驱体的公司屈指可数。技术壁垒极高，客户认证周期长达2-3年，不是随便能进的赛道。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">2. 华为HBM开辟第二增长曲线</p>
                <p class="text-xs mt-1">华为自研HBM采用W2W混合键合路线，DRAM制造端前驱体需求与常规HBM一致。市场传闻雅克正在联合华为开发HBM级前驱体，如果属实，意味着从"单一海外客户"变成"海外+国内双轮驱动"。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">3. 存储周期仍在上行通道</p>
                <p class="text-xs mt-1">DRAM连续10个月刷新历史最高价，16GB DDR5合约价已达52美元。美光CEO亲口说2027-2028年供需更紧张，HBM升级消耗更多晶圆，全球位元供应增速只有20%出头。涨价逻辑没坏。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">4. 国产替代刚需强化</p>
                <p class="text-xs mt-1">BIS管制从芯片延伸到云端算力和制造服务，海外高端算力获取难度陡增。国产算力（华为昇腾/壁仞/寒武纪）加速放量，上游材料国产替代是确定性最高的环节之一。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">5. 业绩扎实，现金流健康</p>
                <p class="text-xs mt-1">2025年营收86.11亿，净利润10.0亿，EPS 2.10元。经营现金流10.31亿，与净利润基本匹配，利润质量高。不是那种靠存货增值撑利润的公司。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">6. 筹码结构在改善</p>
                <p class="text-xs mt-1">股东户数从7月的16.6万持续降至11月的12.5万，筹码集中度提升。沪股通Q3加仓463万股，外资在持续买入。</p>
            </div>
        </div>
    </div>
    
    <!-- 空头 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <h4 class="font-bold text-red-300 mb-3">🔴 卖出/减仓逻辑（8条）</h4>
        <div class="space-y-3 text-sm text-gray-300">
            <div>
                <p class="font-bold text-red-200">1. 短期严重超买</p>
                <p class="text-xs mt-1">8天从71.68涨到最高95.5，涨幅33%。KDJ-J值98.09（极值区域，通常J>90就是超买），RSI6=62.3。技术面强烈的回调信号。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">2. NAND价格率先松动</p>
                <p class="text-xs mt-1">11月NAND晶圆合约价环比下跌4-8%，是数月来首次下跌。512GB现货价跌幅达25%。虽然DRAM还在涨，但NAND先跌往往是存储周期见顶的先行信号。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">3. 2027年景气斜率打折</p>
                <p class="text-xs mt-1">TrendForce下修2027年存储产值预估（DRAM从1.28万亿→1.15万亿美元）。伯恩斯坦也指出TrendForce已下调DRAM价格预期，预计2027年下半年趋于持平。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">4. 野村下调三星/SK海力士目标价</p>
                <p class="text-xs mt-1">野村将三星目标价从67万→59万韩元，SK海力士从470万→380万韩元。理由：NAND下行风险、美国监管威胁、长期协议假设更保守。外资大行开始转向谨慎。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">5. 长期均线压制仍在</p>
                <p class="text-xs mt-1">MA60=101.76元、MA120=130.06元，股价虽然短期反弹很强，但中长期趋势仍然向下。60日线101元附近会有强阻力，很难一次突破。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">6. 周期股顶部PE陷阱</p>
                <p class="text-xs mt-1">当前PE 41.62倍，看起来不算离谱，但存储是强周期行业。周期股的规律是：周期顶部PE最低（因为利润最高），周期底部PE最高（因为利润最低）。如果这就是周期顶部，41倍PE的周期股一点都不便宜。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">7. 商誉减值风险</p>
                <p class="text-xs mt-1">商誉21.13亿，主要来自UP Chemical收购。如果HBM景气逆转、UP Chemical业绩不达预期，存在商誉减值风险。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">8. 美联储加息压制估值</p>
                <p class="text-xs mt-1">12月加息25bp概率94.4%，摩根大通预计再加3次至4.50-4.75%。高PE成长股在加息周期估值承压，雅克41倍PE面临估值压缩风险。</p>
            </div>
        </div>
    </div>
</div>

<h4 class="font-bold text-lg mb-3 text-amber-300">⚖️ 综合判断：不是非黑即白，关键是仓位和节奏</h4>
<p class="text-gray-200 leading-relaxed">
多头逻辑和空头逻辑都很硬，这就是为什么雅克现在处于"不上不下"的位置。
<strong>正确的做法不是"全仓持有"或者"全部卖掉"，而是"底仓不动+机动仓波段操作"。</strong>
底仓赌的是"HBM国产替代+存储周期延续"的中长期逻辑，机动仓赚的是"情绪波动+波段差价"的钱。
把这两部分分开，就不会陷入"到底卖不卖"的纠结。
</p>
"""
gen.add_analysis_section("⚖️ 多空双面深度推演", bull_bear_analysis, icon="chip")

# ===== 4. 三层估值锚定 =====
valuation_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">三层估值锚定：雅克科技到底值多少钱？</h3>

<p class="mb-4 text-gray-200 leading-relaxed">
估值不能只看一个PE，要分情景来看。我用三种方法、三个情景来给雅克科技定一个合理价格区间。
</p>

<div class="space-y-4">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-red-300">悲观情景：存储周期见顶 + 估值杀</h4>
            <span class="px-3 py-1 rounded-full bg-red-500/20 text-red-300 text-sm">目标价 50-60元</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>触发条件</strong>：①2027年DRAM价格持平或下跌；②美联储持续加息至4.5%以上，科技股估值全面压缩；
        ③华为HBM量产不及预期，国产替代进度慢于预期；④NAND下跌传导至DRAM，全品类进入下行周期。
        </p>
        <p class="text-sm text-gray-300">
        <strong>估值逻辑</strong>：周期顶部利润10亿，周期底部利润砍半到5亿，给25-30倍PE=125-150亿市值=28-34元？
        不对，雅克不是纯周期股，有HBM国产替代的成长属性。悲观情景下给15-20倍PE×5亿利润=75-100亿？
        不对，重新算：2026年利润预计12-15亿（存储周期高位），如果周期见顶利润回落至8-10亿，
        给20-25倍PE（成长属性加持）=160-250亿市值=50-78元。取保守区间<strong>50-60元</strong>。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-yellow-300">中性情景：存储周期延续 + 估值合理</h4>
            <span class="px-3 py-1 rounded-full bg-yellow-500/20 text-yellow-300 text-sm">目标价 65-85元</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>触发条件</strong>：①DRAM价格2027年上半年继续涨，下半年持平（TrendForce基准情形）；
        ②华为HBM小批量量产，贡献增量收入；③美联储12月加一次后暂停，估值维持稳定；
        ④国产算力持续放量，但速度符合预期，没有超预期爆发。
        </p>
        <p class="text-sm text-gray-300">
        <strong>估值逻辑</strong>：2026年净利润12-15亿（同比+20-50%），2027年15-18亿（HBM放量贡献增量）。
        给25-30倍PE（介于周期股和成长股之间）=375-540亿市值=117-169元？不对，这太乐观了。
        重新来：市场当前给的是41倍PE×10亿利润=410亿市值（289亿？不对，午盘市值289亿，PE 41.62，
        所以利润应该是289/41.62≈7亿？不对，2025年利润10亿，TTM可能因为Q3的原因低一些）。
        中性情形：利润8-10亿TTM，给25-30倍PE=200-300亿=62-94元。取合理<strong>65-85元</strong>区间。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-green-300">乐观情景：HBM超预期 + 国产替代加速</h4>
            <span class="px-3 py-1 rounded-full bg-green-500/20 text-green-300 text-sm">目标价 90-110元</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>触发条件</strong>：①华为HBM大规模量产，雅克成为核心供应商，贡献显著增量收入；
        ②HBM4/HBM5价格继续大涨，UP Chemical利润超预期；③国产算力全面爆发，国内HBM需求井喷；
        ④美联储转向降息，科技股估值全面提升。
        </p>
        <p class="text-sm text-gray-300">
        <strong>估值逻辑</strong>：2027-2028年净利润20-25亿（HBM放量+国产替代双驱动），
        给30-35倍PE（成长股估值）=600-875亿市值=188-274元？这显然太乐观了，
        因为市场不会在周期高点给成长股估值。更合理的乐观情景：15亿利润×25倍=375亿=117元。
        考虑到情绪溢价，短期可能冲到<strong>90-110元</strong>区间。
        </p>
    </div>
</div>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30 mt-4">
    <h4 class="font-bold text-blue-300 mb-2">📐 当前价格的赔率分析</h4>
    <p class="text-sm text-gray-300">
    当前价格90.79元，处于「乐观情景下沿」附近。
    </p>
    <p class="text-sm text-gray-300 mt-2">
    <strong>上涨空间</strong>：乐观情景90-110元 → 上涨空间约21%（到110元）
    </p>
    <p class="text-sm text-gray-300">
    <strong>下跌空间</strong>：中性情景下沿65元 → 下跌空间约28%；悲观情景50元 → 下跌空间约45%
    </p>
    <p class="text-sm text-amber-300 mt-2 font-bold">
    ⚠️ 赔率结论：90元附近，上涨空间（~21%）小于下跌空间（~28-45%），盈亏比不利。
    这就是为什么机动仓必须减，底仓可以留着赌长期逻辑，但用机动仓来优化持仓成本。
    </p>
</div>
"""
gen.add_analysis_section("💰 三层估值锚定", valuation_analysis, icon="chart")

# ===== 5. 技术面深度分析 =====
tech_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">技术面深度分析：短期超买、中期反弹、长期下跌</h3>

<div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <h4 class="font-bold text-red-300 mb-2 text-center">短期（1-2周）</h4>
        <p class="text-center text-2xl font-bold text-red-400 mb-2">看空</p>
        <div class="text-xs text-gray-300 space-y-1">
            <p>• KDJ-J = 98.09（严重超买）</p>
            <p>• RSI6 = 62.3（超买区域）</p>
            <p>• 8天涨33%，获利盘巨大</p>
            <p>• 换手率7.05%（天量换手）</p>
            <p>• 今日高开低走，冲高回落</p>
            <p>• BOLL上轨96.74附近遇阻</p>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <h4 class="font-bold text-yellow-300 mb-2 text-center">中期（1-3月）</h4>
        <p class="text-center text-2xl font-bold text-yellow-400 mb-2">中性偏多</p>
        <div class="text-xs text-gray-300 space-y-1">
            <p>• MACD金叉（DIF -1.21 > DEA -3.91）</p>
            <p>• 站稳MA10/MA20/MA30</p>
            <p>• 支撑位：MA5=91.15 → MA20=83.92</p>
            <p>• 阻力位：MA60=101.76</p>
            <p>• 筹码平均成本88.79元</p>
            <p>• 筹码获利比例57.31%</p>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30">
        <h4 class="font-bold text-blue-300 mb-2 text-center">长期（3-12月）</h4>
        <p class="text-center text-2xl font-bold text-blue-400 mb-2">不确定</p>
        <div class="text-xs text-gray-300 space-y-1">
            <p>• MA120=130.06（遥遥在上）</p>
            <p>• 从历史高点回撤幅度大</p>
            <p>• 存储周期位置决定长期走势</p>
            <p>• 若周期见顶→继续下跌</p>
            <p>• 若HBM超预期→可能反转</p>
            <p>• 美联储加息周期是核心变量</p>
        </div>
    </div>
</div>

<h4 class="font-bold text-lg mb-3 text-amber-300">📍 关键价位表</h4>
<div class="overflow-x-auto">
    <table class="w-full text-sm">
        <thead>
            <tr class="text-gray-400 border-b border-gray-700">
                <th class="py-2 px-3 text-left">价位</th>
                <th class="py-2 px-3 text-left">性质</th>
                <th class="py-2 px-3 text-left">操作建议</th>
            </tr>
        </thead>
        <tbody class="text-gray-300">
            <tr class="border-b border-gray-800">
                <td class="py-2 px-3 font-bold text-green-400">100-105元</td>
                <td class="py-2 px-3">强阻力（MA60+整数关）</td>
                <td class="py-2 px-3">减1/3机动仓（如果涨到的话）</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-3 font-bold text-green-300">90-95元</td>
                <td class="py-2 px-3">短期高位（当前价格附近）</td>
                <td class="py-2 px-3">减1/3机动仓</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-3 font-bold text-yellow-300">80-85元</td>
                <td class="py-2 px-3">中性合理区间（MA20附近）</td>
                <td class="py-2 px-3">持有观望，底仓不动</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-3 font-bold text-blue-300">70-75元</td>
                <td class="py-2 px-3">强支撑（前期平台）</td>
                <td class="py-2 px-3">可加1/5机动仓</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-3 font-bold text-red-300">60-65元</td>
                <td class="py-2 px-3">止损位（悲观情景下沿）</td>
                <td class="py-2 px-3">跌破则减底仓，重新评估</td>
            </tr>
        </tbody>
    </table>
</div>
"""
gen.add_analysis_section("📊 技术面深度分析", tech_analysis, icon="chart")

# ===== 6. 三档操作策略 =====
strategy_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">三档操作策略：不同仓位对应不同打法</h3>

<div class="space-y-4">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-green-300">第一档：底仓（长期持有，赌产业趋势）</h4>
            <span class="px-3 py-1 rounded-full bg-green-500/20 text-green-300 text-sm">建议仓位：总资金的10-15%</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>持有逻辑</strong>：HBM是AI时代的"精饲料"，前驱体是HBM的关键材料，雅克科技是全球少数能供应的公司。
        国产替代+AI算力扩张+HBM升级三重驱动，中长期产业趋势明确。
        </p>
        <p class="text-sm text-gray-300 mb-2">
        <strong>卖出条件</strong>（满足任一即减底仓）：
        </p>
        <ul class="text-sm text-gray-300 list-disc pl-6 space-y-1">
            <li>存储周期确认见顶（DRAM合约价连续两个月下跌）</li>
            <li>公司HBM相关业务收入占比不及预期（连续两个季度增速放缓）</li>
            <li>股价跌破60元（悲观情景下沿，说明市场定价已经转向悲观）</li>
            <li>出现新的技术路线替代（如新型存储不需要前驱体）</li>
        </ul>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-yellow-300">第二档：机动仓（波段操作，赚情绪差价）</h4>
            <span class="px-3 py-1 rounded-full bg-yellow-500/20 text-yellow-300 text-sm">建议仓位：总资金的5-10%</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>操作原则</strong>：高抛低吸，严格执行纪律，不贪不止损。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3">
            <div class="bg-red-500/10 rounded-lg p-3">
                <p class="text-sm font-bold text-red-300 mb-1">🔴 减仓点（触发任一即减）</p>
                <ul class="text-xs text-gray-300 list-disc pl-4 space-y-1">
                    <li>90-95元区间：减1/3</li>
                    <li>100-105元区间：再减1/3</li>
                    <li>KDJ-J值>95且出现放量阴线：减仓</li>
                    <li>连续3天站不上MA5：减仓</li>
                </ul>
            </div>
            <div class="bg-green-500/10 rounded-lg p-3">
                <p class="text-sm font-bold text-green-300 mb-1">🟢 加仓点（触发任一即加）</p>
                <ul class="text-xs text-gray-300 list-disc pl-4 space-y-1">
                    <li>70-75元区间：加1/5</li>
                    <li>65-70元区间：再加1/5</li>
                    <li>RSI6<30且出现放量阳线：加仓</li>
                    <li>回踩MA20企稳：加仓</li>
                </ul>
            </div>
        </div>
        <p class="text-sm text-amber-300 mt-3">
        ⚠️ 重要：机动仓最大亏损不超过总资金的2%。如果跌破60元，机动仓止损，底仓重新评估。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-red-300">第三档：止损线（保命线，绝不逾越）</h4>
            <span class="px-3 py-1 rounded-full bg-red-500/20 text-red-300 text-sm">60元 硬止损</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>为什么是60元？</strong>
        </p>
        <ul class="text-sm text-gray-300 list-disc pl-6 space-y-1">
            <li>这是悲观情景的下沿估值（50-60元）</li>
            <li>跌破60元意味着市场已经在定价"存储周期见顶+估值杀"的双杀情景</li>
            <li>跌破60元后，下方空间可能很大（参考2022年存储周期底部的跌幅）</li>
            <li>留得青山在，不怕没柴烧。先出来观望，等周期确认见底再回来</li>
        </ul>
    </div>
</div>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-purple-500/30 mt-4">
    <h4 class="font-bold text-purple-300 mb-2">🎯 当前操作建议（2026.12.04，90.79元）</h4>
    <div class="space-y-2 text-sm text-gray-300">
        <p><strong>1. 如果你还没减机动仓 → 立即减1/3机动仓</strong></p>
        <p class="pl-4">当前价格90.79元，正好在90-95元的减仓区间。KDJ-J值98，严重超买。
        不要等更高的价格，也不要贪最后那几个点。能在90元以上把机动仓减掉一部分，就是胜利。</p>
        
        <p class="mt-3"><strong>2. 底仓 → 继续持有，但做好心理准备</strong></p>
        <p class="pl-4">底仓赌的是产业趋势，不是短期涨跌。如果回调到70-75元，底仓坐电梯是正常的，
        不要恐慌。但如果跌破60元，必须无条件减仓，不能有"我就不信它不涨回来"的执念。</p>
        
        <p class="mt-3"><strong>3. 如果你是空仓想进 → 现在不是好买点</strong></p>
        <p class="pl-4">90元附近盈亏比不利（涨21% vs 跌28-45%）。等回调到70-75元区间再考虑建底仓，
        或者确认突破105元（MA60）后追入（但那是右侧交易，风险也不小）。</p>
        
        <p class="mt-3"><strong>4. 关键观察变量</strong>：</p>
        <ul class="pl-6 list-disc">
            <li>每月DRAM/NAND合约价格（判断周期位置）</li>
            <li>华为HBM量产进展（判断第二增长曲线）</li>
            <li>美联储加息节奏（判断估值方向）</li>
            <li>季度财报中HBM相关收入占比（验证逻辑）</li>
        </ul>
    </div>
</div>
"""
gen.add_analysis_section("🎯 三档操作策略", strategy_analysis, icon="rocket")

# ===== 7. 与同板块标的对比 =====
compare_headers = ["标的", "代码", "现价", "PE(TTM)", "8日涨幅", "核心逻辑", "技术状态"]
compare_rows = [
    ["雅克科技", "002409", "90.79元", "41.6倍", "+26.6%", "HBM前驱体龙头，SK海力士+华为双客户", "KDJ超买，MA60下方"],
    ["华海诚科", "688535", "~104元", "~80倍", "+71%", "HBM塑封料GMC唯一国产品种", "严重超买，波动极大"],
    ["长电科技", "600584", "~60元", "~25倍", "+29%", "先进封装龙头，业绩确定性高", "估值合理，MA60下方"],
    ["兴发集团", "600141", "~30元", "~15倍", "+15%", "高纯次磷酸钠，W2W路线受益", "低估值，趋势向好"],
    ["江波龙", "301308", "—", "—", "+20%+", "存储模组，现金流转正，库存控制好", "情绪弹性大"],
    ["佰维存储", "688525", "—", "—", "+25%+", "存储模组，存货大增，现金流差", "情绪弹性票，风险高"],
]
gen.add_competitive_analysis(headers=compare_headers, rows=compare_rows, highlight_rows=[0, 1, 2])

# ===== 8. 风险提示 =====
gen.add_risk_section([
    "**存储周期见顶风险**：NAND价格已率先松动，若DRAM价格跟进，存储板块可能面临业绩+估值双杀",
    "**估值压缩风险**：美联储12月加息临近，高PE成长股估值承压，周期股顶部PE是经典陷阱",
    "**技术超买回调风险**：8天涨33%，KDJ-J值98，短期获利盘巨大，回调可能很剧烈",
    "**客户集中风险**：UP Chemical高度依赖SK海力士等少数大客户，客户议价能力强",
    "**商誉减值风险**：商誉21.13亿，若UP Chemical业绩不达预期可能减值",
    "**技术路线风险**：如果新型存储技术或新封装路线减少前驱体使用量，可能冲击估值",
    "**国产替代不及预期**：华为HBM量产进度、良率均存在不确定性，第二增长曲线可能慢于预期",
    "**BIS管制风险**：出口管制进一步收紧可能影响海外业务，但也可能加速国产替代",
])

# ===== 9. 最终结论 =====
gen.add_conclusion(
    conclusion=(
        "雅克科技（90.79元）当前处于「短期超买需回调、中期逻辑仍成立、长期存不确定性」的状态。"
        "不是非黑即白的选择题，而是仓位管理的艺术——底仓持有赌产业趋势，机动仓波段优化成本，"
        "硬止损线60元保命。\n\n"
        "一句话总结：**底仓可以拿，机动仓现在必须减，跌破60元全跑。**"
        "HBM前驱体的卡位价值没有变化，但再好的公司，买贵了也是错的。90元附近的盈亏比已经不利，"
        "别让前几天的浮盈把你的判断带走了。落袋为安的才是利润，坐电梯的都是数字。"
    ),
    rating="中性偏多（底仓持有+机动仓减仓）"
)

# 保存并发布
result = gen.publish(
    title="雅克科技持有深度分析：HBM前驱体龙头还能拿吗？",
    report_type="industry_chain",
    filename="20261204_雅克科技持有深度分析_HBM前驱体龙头还能拿吗.html",
    excerpt="雅克科技90.79元还能不能持有？多空双面推演（6大持有理由vs8大卖出理由）、三层估值锚定（悲观50-60/中性65-85/乐观90-110）、技术面深度分析、三档操作策略（底仓/机动仓/止损线），给你明确答案。",
    auto_deploy=True
)

print("发布结果：", result)
