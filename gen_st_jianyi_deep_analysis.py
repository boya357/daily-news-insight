# -*- coding: utf-8 -*-
"""
*ST建艺深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard, CompareTable

gen = DeepDiveGenerator(
    title="*ST建艺深度拆解：珠海国资入主，退市边缘的博弈还是重生？",
    subtitle="戴帽原因·国资入主逻辑·重整预期·多空双面推演·操作策略·2026年12月最新版"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "*ST建艺（6.79元，2026.12.07）是一只典型的「国资入主ST保壳博弈股」，不是价值投资标的，"
        "而是典型的事件驱动型投机标的。核心结论：①**极度不建议重仓**，这是高风险高波动的ST股，"
        "退市风险真实存在；②**如果已经持有**，严格控制仓位在总资金的3-5%以内，把它当彩票而不是持仓；"
        "③**核心博弈点**：珠海正方集团（香洲区属国企）29.95%控股入主，有保壳+资产注入预期，"
        "但保壳能否成功、什么时候注入、注入什么资产，都是未知数；④**操作策略**："
        "6元附近是ST股保壳博弈的经典入场区间（安全垫尚可），但必须设好止损，跌破5.5元无条件离场。"
    ),
    bull_points=[
        "珠海国资入主：正方集团持股29.95%成为第一大股东，香洲区属国企背书",
        "筹码极度集中：仅4916户股东，户均持股3.25万股，主力控盘度极高",
        "市值极小：总市值约10.8亿（6.79元×1.596亿股），典型的袖珍壳股",
        "保壳预期强：国资入主不可能放任退市，保壳是大概率事件",
        "资产注入预期：正方集团旗下有大量优质资产（城市更新、建筑、产业园）",
        "技术面超跌：从年内高点14元跌至6.79元，跌幅超50%，短期RSI超卖",
        "股东户数持续减少：5858→4916户，筹码不断集中",
        "建筑装饰行业：城中村改造+城市更新有政策红利"
    ],
    bear_points=[
        "退市风险真实：2025年末净资产-16.59亿，已连续资不抵债，2026年报若仍为负将强制退市",
        "2025年巨亏7.52亿：EPS -4.71元，经营状况持续恶化",
        "资产负债率94%：总负债71.53亿，总资产仅76亿，财务极度危险",
        "经营现金流-3.19亿：主业造血能力丧失，靠借债维持",
        "商誉2.74亿：存在减值风险，雪上加霜",
        "重整未落地：目前只是预期，没有正式的重整计划公告",
        "ST股流动性差：日成交额小，进出都不容易，大资金无法进出",
        "政策风险：注册制下壳价值大幅贬值，ST保壳难度越来越大",
        "主力高度控盘：4916户股东意味着筹码在少数人手里，涨跌全看主力心情",
        "无业绩支撑：纯博弈标的，没有基本面可以锚定估值"
    ]
)

# ===== 2. 关键数据 =====
gen.add_stat_cards([
    StatCard(title="现价", value="6.79元", subtitle="年内高点14元，跌51.5%", trend_up=False, variant="red"),
    StatCard(title="总市值", value="~10.8亿", subtitle="袖珍壳股", trend_up=True, variant="green"),
    StatCard(title="净资产", value="-16.59亿", subtitle="严重资不抵债", trend_up=False, variant="red"),
    StatCard(title="股东户数", value="4916户", subtitle="极度集中", trend_up=True, variant="yellow"),
], cols=4)

# ===== 3. 戴帽原因与公司基本面 =====
basic_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">公司基本面与戴帽原因深度拆解</h3>

<h4 class="font-bold text-lg mb-3 text-amber-300">🏢 公司基本情况</h4>
<p class="text-gray-200 leading-relaxed mb-4">
建艺集团（002789）成立于1994年，2016年在深交所上市，主营建筑装饰施工和设计。
原实控人刘海云，是深圳老牌装饰企业。2022-2023年房地产暴雷后，公司应收账款大量坏账，
业绩持续恶化，最终触发退市风险警示。
</p>

<div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <h4 class="font-bold text-red-300 mb-2">🔴 为什么被*ST？</h4>
        <div class="text-sm text-gray-300 space-y-2">
            <p><strong>触发条件</strong>：最近一个会计年度经审计的期末净资产为负值</p>
            <p><strong>2024年报</strong>：净资产为负，被实施退市风险警示（*ST）</p>
            <p><strong>2025年报</strong>：净资产-16.59亿，继续恶化，亏损扩大</p>
            <p><strong>退市倒计时</strong>：如果2026年年报净资产仍为负 → 直接终止上市</p>
            <p class="text-red-400 font-bold">⚠️ 距离2026年年报披露还有约4个月，保壳时间窗口正在收窄</p>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <h4 class="font-bold text-yellow-300 mb-2">📊 财务状况有多糟？</h4>
        <div class="text-sm text-gray-300 space-y-1">
            <p>• 总资产：76.04亿</p>
            <p>• 总负债：71.53亿</p>
            <p>• 资产负债率：<strong class="text-red-400">94.1%</strong>（极高）</p>
            <p>• 净资产：-16.59亿（资不抵债）</p>
            <p>• 2025年营收：35.93亿</p>
            <p>• 2025年亏损：-7.52亿</p>
            <p>• 经营现金流：-3.19亿（失血）</p>
            <p>• 商誉：2.74亿（可能减值）</p>
            <p>• 货币资金：7.57亿（短债5.56亿+长债2.87亿）</p>
        </div>
    </div>
</div>

<h4 class="font-bold text-lg mb-3 text-green-300">🏛️ 珠海国资入主：最大的变量和希望</h4>
<p class="text-gray-200 leading-relaxed mb-4">
这是*ST建艺最核心的博弈逻辑——<strong>珠海正方集团有限公司持股29.95%，是第一大股东和实际控制人</strong>。
</p>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30 mb-4">
    <h5 class="font-bold text-green-300 mb-2">珠海正方集团是什么来头？</h5>
    <div class="text-sm text-gray-300 space-y-2">
        <p>• <strong>性质</strong>：珠海市香洲区属国有独资企业，区属平台</p>
        <p>• <strong>主营业务</strong>：城市更新、城市建设、产业园运营、商业运营</p>
        <p>• <strong>资产规模</strong>：据传总资产超千亿（香洲区核心平台）</p>
        <p>• <strong>入主时间</strong>：2022-2023年逐步接手，目前持股29.95%</p>
        <p>• <strong>入主成本</strong>：推测在10-12元区间（2022年转让价格），现价6.79元浮亏约30-40%</p>
    </div>
</div>

<p class="text-gray-200 leading-relaxed mb-4">
<strong>国资入主的核心逻辑</strong>：
正方集团花了真金白银成为第一大股东，不可能放任公司退市。
退市对国资来说是重大资产损失，政治上也说不过去。
所以<strong>保壳是大概率事件</strong>，关键是用什么方式保、什么时候保、保完之后注入什么资产。
</p>

<div class="bg-yellow-500/10 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
    <h5 class="font-bold text-yellow-300 mb-2">⚠️ 但要注意几个不确定性</h5>
    <ul class="text-sm text-gray-300 list-disc pl-5 space-y-1">
        <li><strong>时间不确定性</strong>：保壳动作什么时候出？年报前还是年报后？</li>
        <li><strong>方式不确定性</strong>：债务豁免？资产注入？破产重整？每种方式对股价影响完全不同</li>
        <li><strong>资产质量不确定性</strong>：注入的是优质资产还是一般资产？决定了摘帽后的估值高度</li>
        <li><strong>审批不确定性</strong>：国资运作需要层层审批，节奏可能慢于市场预期</li>
        <li><strong>主力运作不确定性</strong>：4916户股东，筹码高度集中，主力完全可以先砸盘洗筹再拉升</li>
    </ul>
</div>
"""
gen.add_analysis_section("🏢 戴帽原因与基本面拆解", basic_analysis, icon="chart")

# ===== 4. 多空双面推演 =====
bull_bear_st = """
<h3 class="text-xl font-bold mb-4 text-white">多空双面推演：保壳博弈的赔率分析</h3>

<div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <h4 class="font-bold text-green-300 mb-3">🟢 多头逻辑（博弈向上）</h4>
        <div class="space-y-3 text-sm text-gray-300">
            <div>
                <p class="font-bold text-green-200">1. 国资保壳是硬需求</p>
                <p class="text-xs mt-1">珠海正方29.95%控股，成本估计在10元以上，目前浮亏30%+。
                国资不会放任上市公司退市，保壳动力极强。只要保壳成功，股价至少回到10元（国资成本线），涨幅50%+。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">2. 袖珍壳股弹性大</p>
                <p class="text-xs mt-1">总市值仅10.8亿，是A股最小市值梯队。一旦有保壳或重整消息，
                连续涨停是ST股的常规操作。翻一倍才20亿市值，依然很小。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">3. 筹码极度集中</p>
                <p class="text-xs mt-1">仅4916户股东，户均持股3.25万股，而且还在持续减少（5858→5565→4916）。
                筹码越集中，拉升越容易，因为浮动筹码少。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">4. 技术面超跌+超卖</p>
                <p class="text-xs mt-1">从14元跌到6.79元，跌幅51.5%。RSI6=33.2接近超卖区，
                KDJ-J=10.69处于低位，BOLL下轨5.88元有支撑。技术上有反弹需求。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">5. 资产注入预期</p>
                <p class="text-xs mt-1">正方集团旗下有城市更新、产业园运营等优质资产。
                保壳只是第一步，后续大概率会有资产注入，那才是真正的大戏。
                如果注入优质资产，估值可以从"壳价值"跳到"成长股估值"。</p>
            </div>
            <div>
                <p class="font-bold text-green-200">6. 政策红利</p>
                <p class="text-xs mt-1">城中村改造、城市更新是国家战略方向，
                珠海作为粤港澳大湾区核心城市，正方集团的业务正好对政策风口。</p>
            </div>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <h4 class="font-bold text-red-300 mb-3">🔴 空头逻辑（退市风险）</h4>
        <div class="space-y-3 text-sm text-gray-300">
            <div>
                <p class="font-bold text-red-200">1. 退市是真实风险</p>
                <p class="text-xs mt-1">2026年年报净资产仍为负就强制退市，这不是开玩笑的。
                虽然有国资，但保壳也可能失败——比如重整方案被否、债务化解不及预期、审计意见不利等。
                一旦退市，股价可能跌到1-2元，亏损70-80%。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">2. 基本面烂透了</p>
                <p class="text-xs mt-1">2025年亏7.52亿，净资产-16.59亿，经营现金流-3.19亿。
                这不是"暂时困难"，是"病入膏肓"。即使保壳成功，要恢复盈利能力也很难，
                除非有重大资产重组。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">3. 保壳不等于上涨</p>
                <p class="text-xs mt-1">很多人以为"保壳成功就会涨"，但现实是：
                保壳消息出来前股价可能已经炒上去了（买预期卖事实）；
                保壳方式如果是低价定增+债务豁免，老股东权益会被稀释；
                摘帽后没有业绩支撑，估值会回归。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">4. 壳价值在贬值</p>
                <p class="text-xs mt-1">注册制全面推行后，IPO门槛降低，壳资源价值大幅下降。
                以前一个干净壳值30-50亿，现在可能只值10-20亿。
                而且退市常态化，ST股的风险溢价在上升。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">5. 主力控盘=散户被宰</p>
                <p class="text-xs mt-1">4916户股东，意味着筹码高度集中在少数人手里。
                主力可以随意操纵股价，想拉就拉想砸就砸。
                散户在这种股票里基本是待宰的羔羊，信息差和资金差都太大。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">6. 流动性差</p>
                <p class="text-xs mt-1">日成交额低的时候只有几千万元，
                大资金根本进不去也出不来。你想卖的时候可能没人接盘，
                特别是跌停的时候，根本卖不掉。</p>
            </div>
            <div>
                <p class="font-bold text-red-200">7. 时间成本</p>
                <p class="text-xs mt-1">ST保壳可能是个漫长的过程，
                横盘半年一年都很正常。资金被锁住，错过其他机会，
                时间成本也是成本。而且越靠近年报，波动越大，心态越容易崩。</p>
            </div>
        </div>
    </div>
</div>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-purple-500/30">
    <h4 class="font-bold text-purple-300 mb-2">📐 赔率分析：值不值得赌？</h4>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-sm">
        <div class="bg-green-500/10 rounded-lg p-3">
            <p class="font-bold text-green-300">乐观情景（保壳+注入）</p>
            <p class="text-gray-300 text-xs mt-1">目标价：12-15元<br>涨幅：+77%~+121%<br>概率：30%</p>
        </div>
        <div class="bg-yellow-500/10 rounded-lg p-3">
            <p class="font-bold text-yellow-300">中性情景（仅保壳）</p>
            <p class="text-gray-300 text-xs mt-1">目标价：8-10元<br>涨幅：+18%~+47%<br>概率：40%</p>
        </div>
        <div class="bg-red-500/10 rounded-lg p-3">
            <p class="font-bold text-red-300">悲观情景（退市）</p>
            <p class="text-gray-300 text-xs mt-1">目标价：1-2元<br>跌幅：-70%~-85%<br>概率：30%</p>
        </div>
    </div>
    <p class="mt-3 text-sm text-amber-300">
    <strong>期望收益</strong> = 30%×100% + 40%×30% + 30%×(-75%) = 30% + 12% - 22.5% = <strong>+19.5%</strong>
    <br>数学期望为正，但波动率极大，且概率是主观估算的。<strong>这不是投资，是赌博。</strong>
    赌对了翻倍甚至更多，赌错了亏七成。仓位必须严格控制。
    </p>
</div>
"""
gen.add_analysis_section("⚖️ 多空双面推演", bull_bear_st, icon="chip")

# ===== 5. 技术面分析 =====
tech_st = """
<h3 class="text-xl font-bold mb-4 text-white">技术面分析：超跌后处于关键支撑位</h3>

<div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4">
        <h4 class="font-bold text-blue-300 mb-3">📈 技术指标一览</h4>
        <div class="text-sm text-gray-300 space-y-2">
            <div class="flex justify-between">
                <span>MA5 / MA10 / MA20</span>
                <span>7.12 / 7.23 / 7.45（全在股价上方，空头排列）</span>
            </div>
            <div class="flex justify-between">
                <span>MA60</span>
                <span class="text-red-400">10.88元（强压力位）</span>
            </div>
            <div class="flex justify-between">
                <span>MACD (DIF/DEA)</span>
                <span class="text-green-400">-0.85 / -0.99（底部金叉雏形）</span>
            </div>
            <div class="flex justify-between">
                <span>KDJ (K/D/J)</span>
                <span>34.7 / 46.7 / 10.7（J值低位，有反弹需求）</span>
            </div>
            <div class="flex justify-between">
                <span>RSI6 / RSI12</span>
                <span>33.2 / 32.5（接近超卖区）</span>
            </div>
            <div class="flex justify-between">
                <span>SAR（抛物线指标）</span>
                <span class="text-red-400">8.00（价格在SAR下方，看空）</span>
            </div>
            <div class="flex justify-between">
                <span>BOLL（上/中/下轨）</span>
                <span>9.03 / 7.45 / 5.88</span>
            </div>
            <div class="flex justify-between">
                <span>CCI</span>
                <span>-75.7（弱势区间）</span>
            </div>
            <div class="flex justify-between">
                <span>筹码平均成本</span>
                <span class="text-red-400">9.10元（现价6.79远低于成本）</span>
            </div>
            <div class="flex justify-between">
                <span>筹码获利比例</span>
                <span class="text-red-400">5.30%（几乎全被套）</span>
            </div>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4">
        <h4 class="font-bold text-amber-300 mb-3">📍 关键价位</h4>
        <div class="text-sm text-gray-300 space-y-3">
            <div class="flex items-center">
                <span class="w-16 text-red-400 font-bold">压力3</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-red-500 h-2 rounded-full" style="width: 90%"></div>
                </div>
                <span class="w-20 text-right">10.88元（MA60）</span>
            </div>
            <div class="flex items-center">
                <span class="w-16 text-orange-400 font-bold">压力2</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-orange-500 h-2 rounded-full" style="width: 70%"></div>
                </div>
                <span class="w-20 text-right">8.00元（SAR）</span>
            </div>
            <div class="flex items-center">
                <span class="w-16 text-yellow-400 font-bold">压力1</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-yellow-500 h-2 rounded-full" style="width: 55%"></div>
                </div>
                <span class="w-20 text-right">7.45元（MA20）</span>
            </div>
            <div class="flex items-center justify-center my-2">
                <span class="bg-white/20 px-3 py-1 rounded-full text-white font-bold">现价 6.79元</span>
            </div>
            <div class="flex items-center">
                <span class="w-16 text-green-400 font-bold">支撑1</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-green-500 h-2 rounded-full" style="width: 45%"></div>
                </div>
                <span class="w-20 text-right">6.20元（前期低点）</span>
            </div>
            <div class="flex items-center">
                <span class="w-16 text-blue-400 font-bold">支撑2</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-blue-500 h-2 rounded-full" style="width: 35%"></div>
                </div>
                <span class="w-20 text-right">5.88元（BOLL下轨）</span>
            </div>
            <div class="flex items-center">
                <span class="w-16 text-purple-400 font-bold">止损位</span>
                <div class="flex-1 bg-gray-700 rounded-full h-2 mx-2">
                    <div class="bg-purple-500 h-2 rounded-full" style="width: 25%"></div>
                </div>
                <span class="w-20 text-right">5.50元（硬止损）</span>
            </div>
        </div>
    </div>
</div>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-amber-500/30">
    <h4 class="font-bold text-amber-300 mb-2">📊 技术面综合判断</h4>
    <ul class="text-sm text-gray-300 list-disc pl-5 space-y-1">
        <li><strong>趋势</strong>：中长期空头排列（所有均线都在股价上方），趋势向下</li>
        <li><strong>短期</strong>：KDJ和RSI接近超卖，MACD有金叉迹象，存在技术性反弹需求</li>
        <li><strong>筹码</strong>：95%的人被套，平均成本9.10元，上方套牢盘沉重</li>
        <li><strong>支撑</strong>：6.20元前期低点是第一道支撑，5.88元BOLL下轨是第二道</li>
        <li><strong>压力</strong>：7.45元MA20是短期第一压力，8元SAR是第二道，10.88元MA60是强压力</li>
        <li><strong>量能</strong>：ST股涨跌停限制5%，量能相对稳定，但流动性差</li>
    </ul>
</div>
"""
gen.add_analysis_section("📊 技术面深度分析", tech_st, icon="chart")

# ===== 6. 操作策略 =====
strategy_st = """
<h3 class="text-xl font-bold mb-4 text-white">操作策略：只拿闲钱玩，别当正经持仓</h3>

<div class="bg-red-500/10 backdrop-blur rounded-xl p-4 border-2 border-red-500/50 mb-6">
    <h4 class="font-bold text-red-300 mb-2 text-lg">⚠️ 最重要的前提：仓位纪律</h4>
    <p class="text-gray-200 leading-relaxed">
    <strong>*ST建艺不是投资标的，是投机博弈标的。</strong>
    它和你持仓里的雅克科技、长电科技、英维克这些有产业逻辑的股票完全不是一个物种。
    如果你打算持有它，必须遵守以下铁律：
    </p>
    <ul class="text-gray-200 list-disc pl-5 mt-3 space-y-1">
        <li><strong>仓位上限：总资金的3-5%</strong>——亏光了也不影响生活的程度</li>
        <li><strong>绝对不能加仓摊平成本</strong>——ST股越跌越买=找死</li>
        <li><strong>设好止损无条件执行</strong>——跌破5.5元立即清仓，不要有任何幻想</li>
        <li><strong>不要重仓/满仓</strong>——你玩的是概率，不是确定性</li>
        <li><strong>不要听信消息</strong>——ST股的消息90%是陷阱</li>
    </ul>
</div>

<div class="space-y-4">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <h4 class="font-bold text-green-300 mb-2">✅ 如果你已经持有（当前价6.79元）</h4>
        <div class="text-sm text-gray-300 space-y-2">
            <p><strong>1. 评估仓位</strong>：如果超过总资金5%，立即减到5%以内</p>
            <p><strong>2. 设好止损</strong>：5.50元硬止损，跌破无条件离场</p>
            <p><strong>3. 反弹减仓</strong>：
                <br>• 涨到7.5元附近（MA20）：减1/3
                <br>• 涨到8-8.5元附近：再减1/3
                <br>• 涨到10元附近（国资成本线）：清仓或留底仓
            </p>
            <p><strong>4. 等待催化剂</strong>：保壳公告、重整公告、资产注入公告——这些是爆发点，
            但记住"买预期卖事实"，消息出来的时候可能就是高点。</p>
            <p><strong>5. 时间止损</strong>：如果到2027年2-3月还没有保壳动作，
            越靠近年报风险越大，建议提前撤退，不要赌到最后一刻。</p>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <h4 class="font-bold text-yellow-300 mb-2">🤔 如果你想建仓</h4>
        <div class="text-sm text-gray-300 space-y-2">
            <p><strong>1. 最佳建仓区间</strong>：5.5-6.5元</p>
            <p>理由：接近前期低点和BOLL下轨，有技术支撑；
            距离退市还有时间，保壳预期还在；
            赔率比较好（下跌空间15% vs 上涨空间50-100%）。</p>
            <p><strong>2. 现在6.79元可不可以建仓？</strong></p>
            <p>可以建底仓，但只能建计划仓位的1/3（即总资金的1-2%），
            等跌到6元以下再加。不要一把梭。</p>
            <p><strong>3. 分批建仓计划</strong>：
                <br>• 第一档：6.5-7.0元 → 建1/3仓
                <br>• 第二档：5.8-6.2元 → 再加1/3仓
                <br>• 第三档：5.5元附近 → 最后1/3仓（如果能跌到的话）
                <br>• 总仓位不超过总资金的5%
            </p>
            <p><strong>4. 绝对不能在8元以上追高</strong>——那时候赔率已经很差了。</p>
        </div>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <h4 class="font-bold text-red-300 mb-2">❌ 以下情况必须离场</h4>
        <ul class="text-sm text-gray-300 list-disc pl-5 space-y-1">
            <li>股价跌破5.50元——止损离场，不抱幻想</li>
            <li>公司公告重整失败或保壳失败——立即挂跌停价卖</li>
            <li>审计机构出具非标意见/无法表示意见——重大利空</li>
            <li>大股东（正方集团）减持——说明国资也不看好了</li>
            <li>到2027年3月还没有任何保壳动作——时间窗口耗尽</li>
            <li>你发现自己因为这只股睡不着觉——说明仓位超了你的承受力</li>
        </ul>
    </div>
</div>

<div class="bg-purple-500/10 backdrop-blur rounded-xl p-4 border border-purple-500/30 mt-4">
    <h4 class="font-bold text-purple-300 mb-2">🎯 一句话总结</h4>
    <p class="text-gray-200 leading-relaxed">
    <strong>*ST建艺是典型的"国资入主ST保壳博弈股"，有翻倍潜力也有退市归零的风险。</strong>
    珠海正方29.95%控股+袖珍市值+筹码极度集中=保壳成功概率不低，
    但<strong>请把它当彩票，不当持仓</strong>。仓位控制在总资金的3-5%，
    设好5.5元的硬止损，赚钱了分批卖，亏钱了不补仓。
    如果你做不到严格止损，那就一股都别买——ST股不适合所有人。
    </p>
</div>
"""
gen.add_analysis_section("🎯 操作策略", strategy_st, icon="rocket")

# ===== 7. 风险提示 =====
gen.add_risk_section([
    "**退市风险**：2026年年报净资产仍为负将强制退市，一旦退市股价可能跌70-85%",
    "**保壳失败风险**：国资入主不等于一定能保壳成功，重整方案可能被否、债务化解可能不及预期",
    "**基本面持续恶化风险**：2025年巨亏7.52亿，经营现金流-3.19亿，主业造血能力丧失",
    "**流动性风险**：ST股日成交额小，大资金进出困难，跌停时可能无法卖出",
    "**主力操纵风险**：仅4916户股东，筹码高度集中，散户信息差和资金差极大",
    "**时间成本风险**：保壳过程可能漫长，资金被锁住错过其他机会",
    "**政策风险**：注册制下壳价值贬值，退市常态化，ST股风险溢价上升",
    "**商誉减值风险**：2.74亿商誉可能进一步减值，恶化本已脆弱的财务状况",
    "**资产注入不及预期**：即使保壳成功，注入资产质量也可能一般，股价涨幅有限",
    "**操作纪律风险**：ST股极易让人心态失控，不设止损可能导致巨额亏损",
])

# ===== 8. 结论 =====
gen.add_conclusion(
    conclusion=(
        "*ST建艺（6.79元）是一只高风险高收益的ST博弈股，核心博弈点是珠海正方集团29.95%控股后的保壳+资产注入预期。\n\n"
        "多空逻辑都很硬：多头赌的是国资不可能让公司退市、袖珍市值弹性大、筹码集中易拉升；"
        "空头怕的是退市风险真实存在、基本面烂透了、壳价值在贬值。\n\n"
        "**最终建议：仓位决定一切。** 3-5%仓位当彩票玩，设好5.5元止损，"
        "赚了分批卖（7.5/8.5/10元三档），亏了不补仓，退市也不影响生活。"
        "如果你做不到严格止损，或者总仓位已经超过5%，那就减到合规为止。\n\n"
        "记住：ST股不是不能玩，但要用玩的心态去玩，别用投资的心态去重仓。"
        "你真正的持仓主线还是存储/算力/先进封装那些有产业逻辑的票，"
        "*ST建艺只是配菜，别让配菜抢了主菜的风头。"
    ),
    rating="高风险投机（仅适合小仓位博弈，不建议重仓持有）"
)

# 保存并发布
result = gen.publish(
    title="*ST建艺深度拆解：珠海国资入主，退市边缘的博弈还是重生？",
    report_type="industry_chain",
    filename="20261207_ST建艺深度拆解_珠海国资入主保壳博弈分析.html",
    excerpt="*ST建艺(6.79元)深度分析：珠海正方集团29.95%控股入主、4916户股东筹码极度集中、10亿袖珍市值。保壳成功概率有多大？目标价多少？止损位在哪？多空双面推演+三层情景分析+明确操作策略。",
    auto_deploy=True
)

print("发布结果：", result)
