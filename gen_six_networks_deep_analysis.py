# -*- coding: utf-8 -*-
"""
中央经济工作会议「六张网」深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard

gen = DeepDiveGenerator(
    title="中央经济工作会议「六张网」深度拆解：26万亿投资换道，不是四万亿重来",
    subtitle="政策闭环×六网投资拆分×核心标的S/A/B/C排序×持仓影响×三情景预判｜2026年12月15日"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "中央经济工作会议两次提及「六张网」（新型电网、算力网、水网、物流网、地下管网、通信网），"
        "形成「定任务+给资金」政策闭环：任务层面写入重点工作，资金层面央行PSL首次纳入六张网+利率降至1.5%+"
        "央企2万亿年度投资+政策性金融8000亿撬动11.6万亿。核心判断：①这是投资结构从「铁公基」到「新六网」的"
        "换道，不是2008年四万亿式大水漫灌；②短期确定性排序=新型电网>算力网>水网≈物流网>通信网>地下管网；"
        "③持仓中最纯正受益标的是英维克（液冷/算力网S级）+长电科技（先进封装/算力网A级），其他5只为间接受益或弱关联；"
        "④短期容易出现概念股涨停潮，中期业绩兑现看订单落地，别为情绪付溢价。"
    ),
    bull_points=[
        "✅「定任务+给资金」双重确认：任务写入中央经济工作会议，资金端PSL降息+政策性金融+央企投资三箭齐发",
        "✅十五五总投资约26-28万亿（中金/发改委测算），年均5.6万亿，较十四五增40%",
        "✅新型电网最确定：2027年【6直2交】特高压核准大年，国网投资+40%超5万亿，设备订单创历史新高",
        "✅算力网4万亿新赛道：智算中心+液冷+光互联+算力调度，AI Capex与政策共振",
        "✅央行9月已将PSL利率从1.75%降至1.5%并首次纳入六张网，2027年1月预计批量落地",
        "✅2026年新型政策性金融工具8000亿已全部投放（撬动11.6万亿），2027年准财政工具预计扩至1万亿",
        "✅央企年度计划投资约2万亿，其中国家电网、三大运营商、中国电建是主力",
        "✅设备类占比上升（vs土木工程占比下降），真业绩兑现集中在设备龙头而非基建总包",
        "✅持仓英维克为算力网液冷刚需，是六张网最纯正受益方向；长电科技先进封装锁定昇腾份额至2027"
    ],
    bear_points=[
        "⚠️26万亿是5年总盘子，年均5.6万亿，不是一次性投放，别用四万亿思路炒作",
        "⚠️水网/地下管网高度依赖财政，今年前10月水利投资同比-16.7%，地方配套可能跟不上",
        "⚠️通信网投资持平甚至收缩（运营商砍通信Capex转算力），要等6G才反转，短期别期待",
        "⚠️12/14已有电网概念股批量涨停（新特电气20cm/望变电气3连板），短期情绪过热，追高风险大",
        "⚠️PSL具体额度尚未公布，1月净投放数据是第一个验证点，低于预期则情绪回吐",
        "⚠️地下管网77万公里改造规划宏伟但财政紧平衡制约落地，管网股短期纯情绪",
        "⚠️美联储12月议息会议本周召开，外围波动可能扰动A股情绪",
        "⚠️历史经验：重磅政策出台后，概念股2-3周涨停潮后分化，真龙头走趋势、伪概念A字杀跌",
        "⚠️对非持仓标的（电网设备）来说，需要新建仓位，当下科技股半仓+防御仓位下仓位空间有限"
    ]
)

# ===== 2. 关键数据卡片 =====
gen.add_stat_cards([
    StatCard(title="十五五总投资", value="~26万亿", subtitle="中金/发改委测算", trend_up=True, variant="blue"),
    StatCard(title="年均投资", value="~5.6万亿", subtitle="较十四五+40%", trend_up=True, variant="purple"),
    StatCard(title="央企年度投资", value="2万亿", subtitle="电网/运营商/电建主力", trend_up=True, variant="green"),
    StatCard(title="PSL利率", value="1.5%", subtitle="9月降息0.25pct首次纳入六张网", trend_up=False, variant="amber"),
])

# ===== 3. 政策闭环解析 =====
gen.add_analysis_section(
    title="🔑 政策闭环：为什么这次不是「喊口号」",
    icon="key",
    content="""
<div class="space-y-4">
    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 rounded-xl p-5 border border-blue-500/20">
        <h4 class="font-bold text-lg mb-2">关键：会议两次提及「六张网」，形成政策闭环</h4>
        <p class="text-gray-300 leading-relaxed mb-3">
            与以往"只给任务不给钱"不同，这次中央经济工作会议在两个关键段落分别部署：
        </p>
        <ul class="list-disc list-inside text-gray-300 space-y-1 ml-2">
            <li><strong class="text-blue-400">「培育完整内需体系」段落</strong>：明确六张网建设任务（新型电网、算力网、水网、物流网、地下管网、新一代通信网）</li>
            <li><strong class="text-green-400">「适度宽松货币政策」段落</strong>：要求"用好结构性货币政策工具，支持六张网建设"——这是资金保障</li>
        </ul>
        <p class="text-gray-300 leading-relaxed mt-3">
            <strong>核心信号</strong>：任务+资金在同一次会议闭环确认，意味着执行层面不再有"钱从哪来"的犹豫。
            参考历史：棚改（PSL+货币化安置）、保障房（PSL+专项借款）都是同样模式——任务写入文件+PSL定向放水。
        </p>
    </div>

    <div class="bg-gradient-to-r from-green-500/10 to-emerald-500/10 rounded-xl p-5 border border-green-500/20">
        <h4 class="font-bold text-lg mb-2">资金供给四大渠道</h4>
        <div class="grid grid-cols-2 gap-3 mt-3">
            <div class="bg-black/30 rounded-lg p-3">
                <p class="text-green-400 font-bold">① PSL（抵押补充贷款）</p>
                <p class="text-sm text-gray-400">央行9月29日降息至1.5%，首次将六张网纳入支持领域，参考棚改经验预计2027年大额投放</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="text-blue-400 font-bold">② 政策性金融工具</p>
                <p class="text-sm text-gray-400">2026年8000亿已全部投放（撬动11.6万亿），2027年预计扩至1万亿</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="text-purple-400 font-bold">③ 央企自有资金</p>
                <p class="text-sm text-gray-400">2026年央企年度投资约2万亿，国网/南网/三大运营商/中国电建是主力</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="text-amber-400 font-bold">④ 社会资本+专项债</p>
                <p class="text-sm text-gray-400">REITs盘活存量+专项债配套+2027年预计降准0.5pct释放流动性</p>
            </div>
        </div>
    </div>

    <div class="bg-gradient-to-r from-amber-500/10 to-orange-500/10 rounded-xl p-5 border border-amber-500/20">
        <h4 class="font-bold text-lg mb-2">不是四万亿重来：三大本质区别</h4>
        <ul class="space-y-2 text-gray-300">
            <li>① <strong class="text-amber-400">投向不同</strong>：2008年四万亿是铁路/公路/机场（铁公基），这次是算力网/电网/水网——设备类投资占比上升，土木工程获益程度降低</li>
            <li>② <strong class="text-amber-400">节奏不同</strong>：四万亿是2年突击投放，六张网是5年26万亿年均5.6万亿，是"慢牛"而非"急涨"</li>
            <li>③ <strong class="text-amber-400">主体不同</strong>：四万亿主要靠地方政府+国企，六张网是"政府投资撬动民间资本"，市场化程度更高</li>
        </ul>
    </div>
</div>
"""
)

# ===== 4. 六张网投资拆分对比表 =====
gen.add_competitive_analysis(
    headers=["网络", "十五五投资", "较十四五", "资金主体", "确定性", "核心增量方向"],
    rows=[
        ["⚡ 新型电网", ">5万亿", "+40%", "国网/南网主导", "⭐⭐⭐⭐⭐", "特高压+配电网+储能"],
        ["💻 算力网", "~4万亿(直接)", "新赛道", "企业+社会资本", "⭐⭐⭐⭐", "智算中心+液冷+光互联"],
        ["💧 水网", ">6万亿", "+6%", "财政主导", "⭐⭐⭐", "引调水+防洪+灌区"],
        ["🚚 物流网", "3.6-4.3万亿", "持平", "国企+企业混合", "⭐⭐⭐", "货运通道+枢纽+多式联运"],
        ["🔧 地下管网", "~5万亿", "+108%", "高度依赖财政", "⭐⭐", "燃/排/供/热老旧改造77万公里"],
        ["📡 通信网", "1.1-1.3万亿", "持平", "运营商主导", "⭐⭐", "5G-A→6G过渡期，Capex向算力倾斜"],
    ],
    highlight_rows=[0, 1]
)

# ===== 5. 逐网深度解析 =====
gen.add_analysis_section(
    title="⚡ 新型电网：确定性最高的核心主线",
    icon="zap",
    content="""
<div class="space-y-4">
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-yellow-400 mb-3">为什么排第一？</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong>资金最确定</strong>：国网/南网是央企，年度投资计划硬约束，不需要等财政拨款；国网2026年投资已超6000亿，2027年预计继续增长</li>
            <li>• <strong>订单已启动</strong>：2027年【6直2交】特高压核准大年，直流项目6个（含6个背靠背），交流环网密集建设，设备招标570亿创历史新高</li>
            <li>• <strong>逻辑已验证</strong>：东吴/东方/平安/上海/长江5家券商联合推荐特高压板块，平高电气、许继电气、国电南瑞是首选标的</li>
            <li>• <strong>结构升级</strong>：新能源大规模并网+算电协同（数据中心绿电直连）倒逼电网升级，不是简单的"多建几条线"，而是智能化+柔性直流+储能配套</li>
        </ul>
    </div>
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-cyan-400 mb-3">细分弹性排序</h4>
        <ol class="space-y-2 text-gray-300 list-decimal list-inside">
            <li><strong>特高压交流设备（弹性最大）</strong>：平高电气（GIS/开关龙头，交流环网最受益）、中国西电</li>
            <li><strong>直流控保+换流阀</strong>：许继电气（背靠背换流阀占比超60%）、国电南瑞</li>
            <li><strong>二次设备/调度自动化</strong>：国电南瑞（绝对龙头CR6第一）、四方股份</li>
            <li><strong>变压器出海</strong>：思源电气（Q1-Q3海外订单+60%）、中国西电</li>
            <li><strong>配电网智能化</strong>：国电南瑞、许继电气、宏力达</li>
        </ol>
    </div>
    <p class="text-amber-400 text-sm">⚠️ 注意：12/14新特电气20cm涨停、望变电气3连板已有情绪炒作成分。望变电气是配网变压器（受益），新特电气偏概念，四方股份（二次设备龙二）是真受益。</p>
</div>
"""
)

gen.add_analysis_section(
    title="💻 算力网：与你现有AI主线共振最强烈",
    icon="cpu",
    content="""
<div class="space-y-4">
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-purple-400 mb-3">为什么排第二？</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong>新赛道增量</strong>：十四五没有单独的算力网，十五五4万亿直接投资是全新增量</li>
            <li>• <strong>AI Capex共振</strong>：不是单纯政策驱动，而是AI大模型训练/推理需求+政策支持双轮驱动</li>
            <li>• <strong>资金多元化</strong>：运营商（移动/电信/联通算力投资破千亿）+互联网厂商+地方政府+央企多渠道投资</li>
            <li>• <strong>持仓直接受益</strong>：英维克液冷、长电先进封装是算力网刚需</li>
        </ul>
    </div>
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-cyan-400 mb-3">细分弹性排序</h4>
        <ol class="space-y-2 text-gray-300 list-decimal list-inside">
            <li><strong>液冷散热（弹性最大）</strong>：英维克（持仓）、高澜股份、申菱环境——高功率密度算力中心PUE<1.2刚需</li>
            <li><strong>光互联/光模块</strong>：中际旭创（800G/1.6T全球龙头）、新易盛、天孚通信</li>
            <li><strong>先进封装</strong>：长电科技（持仓，XDFOI+昇腾封测份额第一）、通富微电</li>
            <li><strong>IDC/AIDC运营</strong>：润泽科技、奥飞数据、光环新网</li>
            <li><strong>算力服务器整机</strong>：中科曙光、浪潮信息、紫光股份</li>
            <li><strong>运营商算力</strong>：中国移动（2027算力投资破1000亿）、中国电信</li>
        </ol>
    </div>
    <p class="text-green-400 text-sm">💡 算力网是与你现有持仓主线最共振的方向：英维克液冷=算力网刚需（S级），长电先进封装=AI算力芯片封装核心（A级），雅克HBM前驱体+华海HBM塑封料=存储/HBM间接受益。</p>
</div>
"""
)

gen.add_analysis_section(
    title="💧🚚🔧📡 水网/物流/管网/通信：为什么确定性靠后",
    icon="info",
    content="""
<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
    <div class="bg-white/5 rounded-xl p-4 border border-blue-500/20">
        <h4 class="font-bold text-blue-400 mb-2">💧 水网（>6万亿，确定性⭐⭐⭐）</h4>
        <p class="text-sm text-gray-400 mb-2">投资规模最大但增速仅+6%，核心瓶颈是财政资金到位慢。今年前10月水利投资同比-16.7%，财政紧平衡制约。</p>
        <p class="text-sm text-gray-300"><strong>关注标的</strong>：中国电建（总包龙头）、青龙管业（PCCP管道）、三峡水利</p>
    </div>
    <div class="bg-white/5 rounded-xl p-4 border border-green-500/20">
        <h4 class="font-bold text-green-400 mb-2">🚚 物流网（3.6-4.3万亿，确定性⭐⭐⭐）</h4>
        <p class="text-sm text-gray-400 mb-2">"通道+枢纽+网络"升级，更多是结构优化而非增量。货运铁路/冷链/多式联运有结构性机会。</p>
        <p class="text-sm text-gray-300"><strong>关注标的</strong>：顺丰控股、京沪高铁、中谷物流</p>
    </div>
    <div class="bg-white/5 rounded-xl p-4 border border-orange-500/20">
        <h4 class="font-bold text-orange-400 mb-2">🔧 地下管网（~5万亿，确定性⭐⭐）</h4>
        <p class="text-sm text-gray-400 mb-2">十四五2.4万亿→十五五5万亿翻倍，但老旧管网改造77万公里高度依赖地方财政，短期落地慢。</p>
        <p class="text-sm text-gray-300"><strong>关注标的</strong>：伟星新材（市政管材）、中国建筑，但短期纯情绪</p>
    </div>
    <div class="bg-white/5 rounded-xl p-4 border border-purple-500/20">
        <h4 class="font-bold text-purple-400 mb-2">📡 通信网（1.1-1.3万亿，确定性⭐⭐）</h4>
        <p class="text-sm text-gray-400 mb-2">投资持平甚至收缩，运营商正在砍传统通信Capex转投算力。5G-A/万兆光网是过渡，6G还要等。</p>
        <p class="text-sm text-gray-300"><strong>关注标的</strong>：运营商（中国移动算力投资）、中兴通讯，但短期弹性有限</p>
    </div>
</div>
"""
)

# ===== 6. 核心标的S/A/B/C排序 =====
gen.add_analysis_section(
    title="🏆 核心受益个股S/A/B/C四级排序（三问法严格筛选）",
    icon="trophy",
    content="""
<div class="space-y-4">
    <p class="text-gray-400 text-sm mb-2">筛选标准：有没有实质订单→业绩弹性多大→估值是否合理。排除纯概念蹭热点标的。</p>

    <div class="bg-gradient-to-r from-yellow-500/10 to-amber-500/10 rounded-xl p-5 border border-yellow-500/30">
        <h4 class="font-bold text-xl text-yellow-400 mb-3">🥇 S级：确定性最高 + 业绩弹性已验证</h4>
        <div class="overflow-x-auto">
        <table class="w-full text-sm">
            <thead><tr class="text-yellow-300 border-b border-yellow-500/30"><th class="py-2 text-left">排序</th><th class="text-left">标的</th><th class="text-left">所属网</th><th class="text-left">核心逻辑</th></tr></thead>
            <tbody class="text-gray-300">
                <tr class="border-b border-white/10"><td class="py-2">1</td><td class="text-yellow-200 font-bold">国电南瑞(600406)</td><td>电网</td><td>电网自动化+调度绝对龙头，"源-网-荷-储-算"全链条，特高压二次设备核心</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">2</td><td class="text-yellow-200 font-bold">平高电气(600312)</td><td>电网</td><td>特高压GIS/交流开关龙头，2027【6直2交】交流环网最受益，券商首选</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">3</td><td class="text-yellow-200 font-bold">许继电气(000400)</td><td>电网</td><td>直流控保+换流阀核心，背靠背换流阀占比超60%，5家券商联合推荐</td></tr>
                <tr><td class="py-2">4</td><td class="text-yellow-200 font-bold">英维克(002837) 🎯</td><td>算力网</td><td><strong>你的持仓</strong>——液冷散热龙头，算力网高功率密度刚需，算电协同核心配套</td></tr>
            </tbody>
        </table>
        </div>
    </div>

    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 rounded-xl p-5 border border-blue-500/30">
        <h4 class="font-bold text-xl text-blue-400 mb-3">🥈 A级：逻辑清晰+订单可见</h4>
        <div class="overflow-x-auto">
        <table class="w-full text-sm">
            <thead><tr class="text-blue-300 border-b border-blue-500/30"><th class="py-2 text-left">排序</th><th class="text-left">标的</th><th class="text-left">所属网</th><th class="text-left">核心逻辑</th></tr></thead>
            <tbody class="text-gray-300">
                <tr class="border-b border-white/10"><td class="py-2">5</td><td>思源电气(002028)</td><td>电网+出海</td><td>海外订单+60%，变压器出海+配网智能化，二次设备份额提升</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">6</td><td>中国西电(601179)</td><td>电网</td><td>换流变+换流阀+套管全产品线，单次中标10亿+，一体化优势</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">7</td><td>四方股份(601126)</td><td>电网</td><td>二次设备龙二，继电保护+配网自动化</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">8</td><td>中际旭创(300308)</td><td>算力网</td><td>光模块全球龙头，800G/1.6T算力集群互联</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">9</td><td>长电科技(600584) 🎯</td><td>算力网</td><td><strong>你的持仓</strong>——先进封装龙头，昇腾封测份额第一锁定至2027</td></tr>
                <tr><td class="py-2">10</td><td>中国移动(600941)</td><td>算力+通信</td><td>2027算力投资破1000亿，智算服务+130%，现金流最稳</td></tr>
            </tbody>
        </table>
        </div>
    </div>

    <div class="bg-gradient-to-r from-gray-500/10 to-slate-500/10 rounded-xl p-5 border border-gray-500/30">
        <h4 class="font-bold text-xl text-gray-400 mb-3">🥉 B级：主题情绪为主，业绩兑现需等</h4>
        <p class="text-sm text-gray-400 mb-2">中国电建（水网总包）、中国建筑（管网/基建央企）、润泽科技（IDC）、青龙管业（PCCP）、伟星新材（管材）、顺丰控股（物流）、宏力达（配网智能柱上开关）</p>
    </div>

    <div class="bg-gradient-to-r from-red-500/10 to-rose-500/10 rounded-xl p-5 border border-red-500/30">
        <h4 class="font-bold text-xl text-red-400 mb-3">❌ C级：伪概念/回避</h4>
        <p class="text-sm text-gray-300">蹭"六张网"但无实质订单的小市值概念股——参考DeepSeek教训，情绪联动≠业绩联动。今日20cm涨停品种中部分属于此类，需甄别。</p>
    </div>
</div>
"""
)

# ===== 7. 持仓7只诊断 =====
gen.add_analysis_section(
    title="💼 持仓7只标的六张网影响逐一诊断",
    icon="briefcase",
    content="""
<div class="space-y-3">
    <div class="grid gap-3">
        <div class="bg-green-500/10 rounded-xl p-4 border border-green-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-green-400 font-bold text-lg">英维克(002837) 36.04元 ⭐⭐⭐⭐⭐</span>
                <span class="text-xs bg-green-500/30 px-2 py-1 rounded">算力网S级直接受益</span>
            </div>
            <p class="text-sm text-gray-300">液冷散热龙头。高功率密度算力中心PUE&lt;1.2刚需；"源-网-荷-储-算"一体化+算电协同绿电直连方案中液冷不可替代。<strong>是六张网持仓中最纯正受益标的</strong>。三季报业绩已验证，液冷渗透率10%→30%加速。</p>
            <p class="text-sm text-green-300 mt-1">操作：核心持仓，33元强支撑加仓，37-38元减1/3，中长期看45+</p>
        </div>
        <div class="bg-blue-500/10 rounded-xl p-4 border border-blue-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-blue-400 font-bold text-lg">长电科技(600584) 58.35元 ⭐⭐⭐⭐</span>
                <span class="text-xs bg-blue-500/30 px-2 py-1 rounded">算力网A级受益</span>
            </div>
            <p class="text-sm text-gray-300">先进封装龙头。XDFOI Chiplet平台量产；昇腾封测份额第一锁定至2027；前三季度运算电子收入+54%。Q3净利+69.58%已验证。算力网扩容直接带动AI芯片HBM/Chiplet封装需求。</p>
            <p class="text-sm text-blue-300 mt-1">操作：持有，54元加仓1/3，65元减仓做T，中长期看70-80</p>
        </div>
        <div class="bg-purple-500/10 rounded-xl p-4 border border-purple-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-purple-400 font-bold text-lg">华海诚科(688535) 106.00元 ⭐⭐⭐</span>
                <span class="text-xs bg-purple-500/30 px-2 py-1 rounded">算力网间接受益</span>
            </div>
            <p class="text-sm text-gray-300">HBM/存储芯片用GMC环氧塑封料国产替代。算力网建设带动HBM需求间接拉动材料需求，但核心驱动仍是HBM景气周期+存储涨价+长鑫扩产，非六张网直接催化。</p>
            <p class="text-sm text-purple-300 mt-1">操作：波段操作，95元低吸，110元减仓，六张网是情绪加成非业绩驱动</p>
        </div>
        <div class="bg-purple-500/10 rounded-xl p-4 border border-purple-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-purple-400 font-bold text-lg">雅克科技(002409) 90.65元 ⭐⭐⭐</span>
                <span class="text-xs bg-purple-500/30 px-2 py-1 rounded">算力网间接受益</span>
            </div>
            <p class="text-sm text-gray-300">HBM前驱体全球前三，SK海力士独家认证至2031；子公司获超20亿战投扩产半导体材料。算力网带动HBM需求间接拉动，但核心逻辑是全球存储周期+长鑫扩产。</p>
            <p class="text-sm text-purple-300 mt-1">操作：持有，84元补仓，90-95元减1/3，HBM是核心逻辑非政策</p>
        </div>
        <div class="bg-gray-500/10 rounded-xl p-4 border border-gray-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-gray-400 font-bold text-lg">铜冠铜箔(301217) 66.86元 ⭐⭐</span>
                <span class="text-xs bg-gray-500/30 px-2 py-1 rounded">电网+算力弱关联</span>
            </div>
            <p class="text-sm text-gray-300">电网5万亿+算力4万亿对铜需求是中长期支撑（五矿/东证指出"电网+算力对铜铝需求拉动强于地产链"），但公司主营锂电铜箔+PCB铜箔，电网用铜是上游铜价逻辑而非直接订单。</p>
            <p class="text-sm text-gray-300 mt-1">操作：底仓持有，60元加仓，铜价支撑是边际利好非核心驱动</p>
        </div>
        <div class="bg-gray-500/10 rounded-xl p-4 border border-gray-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-gray-400 font-bold text-lg">风华高科(000636) 30.68元 ⭐⭐</span>
                <span class="text-xs bg-gray-500/30 px-2 py-1 rounded">通信+算力弱关联</span>
            </div>
            <p class="text-sm text-gray-300">算力服务器+通信基站MLCC用量提升，但通信网投资持平，核心驱动是国产替代+车规MLCC放量（Q3净利+470%）。</p>
            <p class="text-sm text-gray-300 mt-1">操作：底仓持有，29元加仓，MLCC周期底部反转是核心逻辑</p>
        </div>
        <div class="bg-red-500/10 rounded-xl p-4 border border-red-500/30">
            <div class="flex justify-between items-center mb-2">
                <span class="text-red-400 font-bold text-lg">*ST建艺(002789) 6.98元 ❌</span>
                <span class="text-xs bg-red-500/30 px-2 py-1 rounded">无关</span>
            </div>
            <p class="text-sm text-gray-300">建筑装饰，与六张网投资方向无关。今天+2.20%是蹭基建情绪。</p>
            <p class="text-sm text-red-300 mt-1">操作：7元以上坚决减仓，不抱幻想</p>
        </div>
    </div>
</div>
"""
)

# ===== 8. 三情景预判时间线 =====
gen.add_timeline(
    title="📅 关键时间节点与情景预判",
    items=[
        {"date": "2027年1月", "event": "PSL净投放数据——第一个资金落地验证点，若大额放量则六张网逻辑确认", "type": "key"},
        {"date": "2027年Q1", "event": "国网2027年首次特高压招标——验证【6直2交】核准节奏和设备订单", "type": "key"},
        {"date": "2027年3月", "event": "两会预算——赤字率、专项债额度、PSL额度最终确认", "type": "key"},
        {"date": "2027年全年", "event": "特高压设备招标是否达570亿（东吴测算值）——业绩兑现核心指标", "type": "milestone"},
    ]
)

gen.add_analysis_section(
    title="🎯 三情景概率与走势预判",
    icon="target",
    content="""
<div class="space-y-3">
    <div class="bg-green-500/10 rounded-xl p-5 border border-green-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-green-400 font-bold">情景A：政策落地+设备股慢牛</span>
            <span class="text-green-400 font-bold text-lg">50%</span>
        </div>
        <p class="text-sm text-gray-300">PSL 1月批量落地+特高压招标超预期+Q1降准。电网设备（国电南瑞/平高/许继）走业绩趋势行情；算力设备（英维克/中际旭创/长电）跟随AI Capex震荡上行；管网/水利因财政滞后走势弱。是基准情景。</p>
    </div>
    <div class="bg-amber-500/10 rounded-xl p-5 border border-amber-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-amber-400 font-bold">情景B：情绪炒作后快速分化</span>
            <span class="text-amber-400 font-bold text-lg">30%</span>
        </div>
        <p class="text-sm text-gray-300">短线游资猛炒概念但资金/项目落地慢。概念股2-3周涨停潮后退潮，真受益设备龙头抗跌，伪概念A字杀跌——参考DeepSeek概念剧本。12/14已开始预演（新特电气/望变电气批量涨停）。</p>
    </div>
    <div class="bg-red-500/10 rounded-xl p-5 border border-red-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-red-400 font-bold">情景C：资金落地不及预期</span>
            <span class="text-red-400 font-bold text-lg">20%</span>
        </div>
        <p class="text-sm text-gray-300">地方配套跟不上/PSL额度低于预期/财政紧平衡制约。整体回吐政策涨幅，等待一季报订单验证后重新定价。</p>
    </div>
</div>
"""
)

# ===== 9. 风险提示 =====
gen.add_risk_section([
    "PSL额度低于预期或1月投放节奏慢，导致资金落地不及预期",
    "地方财政紧平衡制约水网/地下管网等财政依赖型网络落地",
    "短期概念股涨停潮后A字杀跌，情绪退潮拖累板块整体估值",
    "美联储12月议息会议偏鹰，外围市场波动传导A股",
    "电网/算力投资规划存在调整风险，实际招标进度不及预期",
    "AI Capex周期下行风险：Nscale事件后海外AI基建融资收紧可能波及国内算力链",
    "通信网Capex继续收缩，运营商投资转向可能不及预期",
    "本报告所有投资规模数据来自机构测算（中金/东吴/东方证券等），实际以发改委/央行/国网招标公告为准",
])

# ===== 10. 投资结论 =====
gen.add_conclusion(
    conclusion=(
        "六张网是中央经济工作会议确认的「十五五」核心投资方向，26万亿5年、年均5.6万亿的规模+PSL降息+政策性金融"
        "形成了「任务+资金」闭环，不是口号而是有真金白银支撑的政策红利。但务必清醒认识：这是投资结构从"
        "「铁公基」到「新六网」的换道升级，不是大水漫灌，年均增量相对于GDP并不夸张。短期确定性排序："
        "<strong>新型电网（5万亿+订单已启动）> 算力网（4万亿新赛道+AI共振）> 水网 ≈ 物流网 > 通信网 > 地下管网</strong>。"
        "对持仓而言：<strong>英维克是算力网液冷最纯正受益标的（S级），底仓可从60%提至70%</strong>；"
        "长电科技先进封装A级受益，54元加仓逻辑强化；雅克/华海间接受益（核心逻辑是HBM非政策）；"
        "铜冠/风华弱关联；ST建艺无关坚决减仓。"
        "不在持仓的电网设备龙头（国电南瑞/平高电气/许继电气/思源电气）是六张网最确定性方向，"
        "可考虑10%以内仓位小仓位布局，但需等待情绪分化后低吸，不追涨停。"
        "操作纪律：不追涨停概念、区分情绪联动vs业绩联动、关键验证点看1月PSL数据+Q1特高压招标。"
    ),
    rating="推荐（结构性）"
)

# ===== 11. 发布 =====
result = gen.publish(
    title="中央经济工作会议「六张网」深度拆解：26万亿投资换道，不是四万亿重来",
    report_type="industry_chain",
    filename="20261215_六张网政策深度拆解_26万亿换道而非四万亿.html",
    excerpt="中央经济工作会议六张网政策闭环解读：26万亿十五五投资拆分、六网确定性排序、核心个股S/A/B/C分级、持仓7只逐一诊断、三情景预判",
    auto_deploy=True
)
print("="*60)
print("发布结果：")
for k, v in result.items():
    print(f"  {k}: {v}")
