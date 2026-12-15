# -*- coding: utf-8 -*-
"""
消费税改革深度分析报告 - 2026年12月15日
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard

gen = DeepDiveGenerator(
    title="消费税改革深度拆解：1.7万亿税源换道，哪些是真受益哪些是伪概念？",
    subtitle="征收环节后移×五大核心变化×S/A/B/C标的排序×持仓影响×三情景预判｜2026年12月15日"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "12月14日财政部等三部门发布2026年第31号公告，自2027年1月1日起将小汽车/摩托车/游艇/其他贵重珠宝玉石消费税从生产端后移至零售端，"
        "同时人工宝石免征、珠宝玉石10%→5%、实木复合地板取消消费税。核心判断：①这是1994年以来消费税最重大结构性改革的第一步，"
        "但首批5个品目仅占消费税总额6-10%（1000-1700亿元），白酒/烟/成品油三个大头未动，市场短期反应过度；"
        "②真受益方向排序=培育钻石/人工宝石（免征最确定）> 珠宝品牌（翡翠彩宝10%→5%）> 整车企业（现金流释放）> 实木复合地板；"
        "③今天涨停的6只百货股（茂业/中兴/中百/南百/宁波中百/ST文峰）是伪概念炒作——成为纳税人≠受益，本质是增加合规成本；"
        "④白酒本轮明确不涉及，不要恐慌；第二批品目后移才是真正的大地震；⑤对你现有7只科技/制造持仓无直接影响，不需要因此调仓。"
    ),
    bull_points=[
        "✅ 培育钻石/人工宝石直接免征消费税（原5-10%），是最确定、幅度最大的减税利好，力量钻石/中兵红箭/黄河旋风直接受益",
        "✅ 翡翠/珍珠/彩宝等其他贵重珠宝税率从10%降至5%，品牌珠宝商（老凤祥/潮宏基）非黄金品类税负减半",
        "✅ 整车企业不再在生产端提前垫缴消费税，经营性现金流改善，卖出才缴税（年节约资金成本3-4亿元全行业）",
        "✅ 实木复合地板/实木指接地板取消5%消费税，直接增厚相关企业毛利",
        "✅ 纯电动车（非超豪华）继续免征消费税，政策保持不变，新能源车企无负面影响",
        "✅ 地方政府激励从「招工厂」转向「促消费」，中长期利好消费大省/商业活跃城市",
        "✅ 合成宝石/玻璃仿制品不再征税，培育钻石行业税负抹平与传统珠宝差距",
        "✅ 木制一次性筷子取消消费税（环保信号：可重复使用筷子受益，但体量极小）",
        "✅ 中小企业税务合规体系将加速龙头集中（4S店/珠宝店不合规渠道出清）"
    ],
    bear_points=[
        "⚠️首批5品目仅占消费税6-10%（1000-1700亿元），白酒/烟/成品油（占80%+）本轮未动，实际影响远小于市场情绪",
        "⚠️改革初期税收仍归中央，下划地方方案未定，地方促消费的财政激励尚未兑现",
        "⚠️经销商（4S店/珠宝店）从「旁观者」变成「纳税人」，合规成本+资金占用压力上升，小微经销商受冲击",
        "⚠️税基从出厂价扩至零售价（含精品/配饰/服务费），计税基数扩大可能部分抵消厂家现金流改善",
        "⚠️今天涨停的6只小市值百货股是伪逻辑炒作（成为纳税人≠受益），后续大概率A字杀跌",
        "⚠️大型游艇（24米以上）税率从10%升至15%，税负增加5个点",
        "⚠️汽车经销商在车市内卷+价格倒挂背景下，很难将消费税转嫁给消费者或厂家，利润承压",
        "⚠️第二批品目（白酒/烟/成品油）后移才是真正的大事，如果推进将引发产业链大地震",
        "⚠️市场存在「借税改恶意调价」风险，官方已明确警告但实际执行中仍可能出现局部涨价",
        "⚠️珠宝玉石有2个月过渡期（至2027年2月底），3月1日才全面执行，短期业绩兑现有限"
    ]
)

# ===== 2. 关键数据卡片 =====
gen.add_stat_cards([
    StatCard(title="消费税年规模", value="1.69万亿", subtitle="2025年国内消费税", trend_up=False, variant="blue"),
    StatCard(title="首批5品目占比", value="6-10%", subtitle="毛税源池1011-1686亿", trend_up=False, variant="purple"),
    StatCard(title="珠宝税率变化", value="10%→5%", subtitle="其他贵重首饰减半", trend_up=True, variant="green"),
    StatCard(title="实施时间", value="2027.1.1", subtitle="珠宝过渡期至2027.3.1", trend_up=False, variant="amber"),
])

# ===== 3. 政策核心变化对比表 =====
gen.add_competitive_analysis(
    headers=["品目", "原征收环节", "新征收环节", "税率变化", "受益方"],
    rows=[
        ["🚗 小汽车", "生产(进口)", "零售环节", "不变(1%-40%分档)", "整车厂现金流改善"],
        ["🏍️ 摩托车", "生产(进口)", "零售环节", "不变(3%/10%)", "摩托车企业现金流改善"],
        ["🛥️ 游艇", "生产(进口)", "零售环节", "5-24米10%/24米+15%", "中小型游艇;大型游艇不利"],
        ["💎 其他贵重珠宝", "生产(进口)", "零售环节", "10%→5%", "翡翠/彩宝/珍珠品牌零售商"],
        ["🎆 烟花爆竹", "生产环节", "生产+批发双环节", "生产10%+批发5%=15%", "中性"],
        ["🧪 人工宝石", "生产(进口)", "——", "免征(原5-10%)", "培育钻石/人造宝石企业"],
        ["🪵 实木复合地板", "生产环节", "——", "取消(原5%)", "复合地板企业"],
        ["🥢 木制一次性筷子", "生产环节", "——", "取消", "影响极小"],
    ],
    highlight_rows=[4, 5, 6]
)

# ===== 4. 政策深层逻辑 =====
gen.add_analysis_section(
    title="🔑 政策深层逻辑：从「抓生产」到「促消费」的制度切换",
    icon="key",
    content="""
<div class="space-y-4">
    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 rounded-xl p-5 border border-blue-500/20">
        <h4 class="font-bold text-lg mb-2">为什么是这5个品目？为什么是现在？</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong class="text-blue-400">「先征管可控、后收入大的」</strong>：官方明确选择「征管可控、收入规模适中」的品目先行试点。小汽车有机动车注册登记、摩托车/游艇有牌照管理、珠宝玉石有经营资质——这些品目零售环节可追溯，偷逃税难度大</li>
            <li>• <strong class="text-blue-400">「先税制、后财政」两步走</strong>：第一步先把征收环节改了（税制改革），初期收入仍归中央；等运行稳定、各地形成数据后，第二步才是下划地方（财政体制改革）。所以短期不要期待地方立刻拿钱促消费</li>
            <li>• <strong class="text-blue-400">「抓生产→促消费」的激励重构</strong>：现在地方政府靠招商引资（工厂落地带来税收），未来要靠繁荣消费（本地消费越多税收越多）。这是地方政府行为模式的根本性转变</li>
        </ul>
    </div>
    <div class="bg-gradient-to-r from-red-500/10 to-rose-500/10 rounded-xl p-5 border border-red-500/20">
        <h4 class="font-bold text-lg mb-2">⚠️ 三个必须警惕的误读</h4>
        <ol class="space-y-2 text-gray-300 list-decimal list-inside">
            <li><strong class="text-red-400">「零售端纳税=零售企业受益」——❌错</strong>：纳税是义务不是收益。4S店/珠宝店以前不用管消费税，现在要申报、要缴、要合规，成本上升。龙头企业因为规范能力强，小经销商/不合规渠道出清，才是相对利好</li>
            <li><strong class="text-red-400">「26万亿减税大礼包」——❌错</strong>：官方明确「全产业链税负基本不变」。除了珠宝10%→5%和人工宝石/复合地板免征，其他品目只是把纳税环节换了，总税负没变。不是减税是改革</li>
            <li><strong class="text-red-400">「白酒也要消费税后移」——❌目前不涉及</strong>：官方明确「其他品目收入规模大或零售环节监管还不完备，暂不具备后移条件」。白酒/烟/成品油是后续议题，现在只是试点</li>
        </ol>
    </div>
    <div class="bg-gradient-to-r from-amber-500/10 to-orange-500/10 rounded-xl p-5 border border-amber-500/20">
        <h4 class="font-bold text-lg mb-2">📊 税源规模测算（东吴证券）</h4>
        <p class="text-gray-300 leading-relaxed">2025年国内消费税16857亿元，首批5品目按保守/基准/乐观约6%/8.5%/10%测算，毛税源池1011-1686亿元：</p>
        <ul class="space-y-1 text-gray-300 mt-2">
            <li>• 增量分成（消费增速3%）：地方年新增约<strong class="text-amber-400">43亿元</strong>（几乎可以忽略）</li>
            <li>• 央地50:50共享：地方年新增约<strong class="text-amber-400">716亿元</strong></li>
            <li>• 全额下划地方：地方年新增约<strong class="text-amber-400">1433亿元</strong>（占地方本级收入约1.17%）</li>
        </ul>
        <p class="text-amber-300 text-sm mt-2">→ 即便全额下划，1433亿相对于地方本级收入12万亿+土地出让金缩水，是「缓解」不是「解决」</p>
    </div>
</div>
"""
)

# ===== 5. 行业深度拆解 =====
gen.add_analysis_section(
    title="💎 培育钻石/人工宝石：最确定的减税（免征）",
    icon="gem",
    content="""
<div class="space-y-4">
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-cyan-400 mb-3">为什么是S级第一？</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong>唯一直接免征的品类</strong>：合成刚玉、合成宝石、玻璃仿制品等人工宝石从「5-10%消费税」直接降为0，是本次改革中唯一真正「免税」的品类</li>
            <li>• <strong>税负直接转化为利润</strong>：不经过「经销商博弈」「价格传导」，就是生产企业少交一笔税，增厚毛利5-10个百分点</li>
            <li>• <strong>抹平与天然宝石的税负差</strong>：天然宝石仍在零售环节征5%，培育钻石从生产端10%→免征，培育钻石的成本优势进一步扩大</li>
            <li>• <strong>行业出清期的边际利好</strong>：培育钻石行业正经历产能过剩出清，此时减税有助于加速龙头集中度提升</li>
        </ul>
    </div>
    <p class="text-amber-400 text-sm">⚠️ 风险提示：培育钻石行业仍处于产能过剩阶段，价格战未结束，减税是边际改善而非反转信号。力量钻石/中兵红箭基本面分化大，需结合公司业绩判断。</p>
</div>
"""
)

gen.add_analysis_section(
    title="💍 珠宝零售：翡翠彩宝10%→5%，黄金不变",
    icon="ring",
    content="""
<div class="space-y-4">
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-yellow-400 mb-3">弹性取决于产品结构</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong>金银铂钻（5%不变）</strong>：老凤祥/周大生/菜百/周大福的主力品类，本就在零售环节征5%，本次无变化</li>
            <li>• <strong>其他贵重珠宝（10%→5%）</strong>：翡翠/珍珠/彩宝/红蓝宝石等，这部分直接减税5个点，是核心受益品类</li>
            <li>• <strong>弹性排序</strong>：彩宝/翡翠占比高 > 镶嵌为主 > 黄金为主。潮宏基（彩宝/K金占比高）弹性 > 老凤祥（黄金为主+翡翠少量）> 周大生（钻石镶嵌为主）> 菜百（黄金为主）</li>
            <li>• <strong>过渡期注意</strong>：珠宝玉石有2个月过渡期（2027年1-2月），3月1日才全面新规，短期业绩兑现有限</li>
        </ul>
    </div>
    <p class="text-blue-300 text-sm">💡 注意：11月黄金增值税政策调整（取消部分进项抵扣）对珠宝股已有冲击（潮宏基当时跌停），本次消费税率下调是对冲利好。</p>
</div>
"""
)

gen.add_analysis_section(
    title="🚗 汽车整车：现金流改善≠利润增加",
    icon="car",
    content="""
<div class="space-y-4">
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-red-400 mb-3">利好车企，但不是利润利好而是现金流利好</h4>
        <ul class="space-y-2 text-gray-300">
            <li>• <strong>核心变化</strong>：以前车辆出厂即缴税（车企垫税），现在卖出才缴税（4S店缴），车企不再提前占用资金</li>
            <li>• <strong>弹性测算</strong>：全行业乘用车生产环节年垫缴消费税约593-626亿元，按库存周期2个月/资金成本3.5%测算，年节约资金成本约<strong>3.1-3.4亿元</strong>（全行业），对头部车企单车现金流改善有限</li>
            <li>• <strong>计税基数扩大</strong>：以前按出厂价计税，现在按零售价（含精品/装潢/服务费），计税基数可能扩大5-10%，部分抵消现金流改善</li>
            <li>• <strong>谁受益最大？</strong>盈利薄、库存周期长的车企（现金流改善边际效应大）> 高溢价品牌（可能通过压缩出厂价让渡给经销商）</li>
            <li>• <strong>纯电车不受影响</strong>：纯电/燃料电池乘用车（非超豪华）本就不征消费税，比亚迪/特斯拉/蔚小理纯电车型无变化</li>
        </ul>
    </div>
    <div class="bg-white/5 rounded-xl p-5 border border-white/10">
        <h4 class="font-bold text-lg text-gray-400 mb-3">⚠️ 经销商是双刃剑</h4>
        <p class="text-gray-300 text-sm">4S店从「不交消费税」变成「法定纳税人」，需要重构进销存系统、税务台账、申报体系；在当前车市内卷、价格倒挂的背景下，经销商利润本就微薄，很难将消费税转嫁给消费者，可能要求厂家提高返利——<strong>最终是车企和经销商之间的利益再分配博弈，不是单边利好</strong>。</p>
    </div>
</div>
"""
)

gen.add_analysis_section(
    title="🏪 零售百货：今天涨停的6只股全是伪概念",
    icon="store",
    content="""
<div class="bg-red-500/10 rounded-xl p-5 border border-red-500/30">
    <h4 class="font-bold text-lg text-red-400 mb-3">❌ 核心驳斥：成为纳税人 ≠ 受益</h4>
    <p class="text-gray-300 leading-relaxed mb-3">
        今天（12/15）商贸零售板块6股涨停（茂业商业/中兴商业/中百集团/南宁百货/宁波中百/ST文峰），市场炒作逻辑是「零售终端成为法定纳税人=零售价值重估」。
        这个逻辑是<strong class="text-red-400">完全错误</strong>的：
    </p>
    <ol class="space-y-2 text-gray-300 list-decimal list-inside">
        <li>消费税是<strong>价内税</strong>，最终由消费者承担，零售企业只是「代收代缴」，不增加零售企业收入</li>
        <li>零售企业新增了<strong>纳税申报、发票管理、合规审查</strong>的义务和成本，小商户的合规成本是净增加</li>
        <li>地方收入下划<strong>尚未启动</strong>（初期仍归中央），「地方拿钱促消费」是远期预期，短期不产生业绩</li>
        <li>这些涨停标的全是<strong>小市值+低股价+亏损</strong>品种，是典型游资炒作，类似DeepSeek概念中蹭热点的小票</li>
    </ol>
    <p class="text-amber-300 text-sm mt-3">⚡ 真正受益零售逻辑的是<strong>汽车4S店龙头</strong>（广汇汽车/中升控股）和<strong>品牌珠宝零售商</strong>（老凤祥/周大生），它们有规范开票能力、可通过合规能力挤掉小商户。但这些龙头今天没怎么涨，说明资金还在炒概念。</p>
</div>
"""
)

# ===== 6. 核心标的排序 =====
gen.add_analysis_section(
    title="🏆 核心受益个股S/A/B/C四级排序",
    icon="trophy",
    content=""""
<div class="space-y-4">
    <div class="bg-gradient-to-r from-yellow-500/10 to-amber-500/10 rounded-xl p-5 border border-yellow-500/30">
        <h4 class="font-bold text-xl text-yellow-400 mb-3">🥇 S级：确定性减税+直接增厚利润</h4>
        <div class="overflow-x-auto">
        <table class="w-full text-sm">
            <thead><tr class="text-yellow-300 border-b border-yellow-500/30"><th class="py-2 text-left">排序</th><th class="text-left">标的</th><th class="text-left">逻辑</th><th class="text-left">弹性</th></tr></thead>
            <tbody class="text-gray-300">
                <tr class="border-b border-white/10"><td class="py-2">1</td><td class="text-yellow-200 font-bold">力量钻石(301071)</td><td>培育钻石龙头，人工宝石免征消费税（原5-10%→0），最直接最大幅度减税</td><td>★★★★★</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">2</td><td class="text-yellow-200 font-bold">中兵红箭(000519)</td><td>中南钻石全球最大培育钻石/工业金刚石生产商，人工宝石免征直接受益</td><td>★★★★</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">3</td><td class="text-yellow-200 font-bold">老凤祥(600612)</td><td>珠宝龙头，翡翠彩宝10%→5%减负，品牌渠道护城河深</td><td>★★★</td></tr>
                <tr><td class="py-2">4</td><td class="text-yellow-200 font-bold">比亚迪(002594)</td><td>整车龙头现金流改善，纯电车型免消费税不受影响，插混按排量受益</td><td>★★★</td></tr>
            </tbody>
        </table>
        </div>
    </div>

    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 rounded-xl p-5 border border-blue-500/30">
        <h4 class="font-bold text-xl text-blue-400 mb-3">🥈 A级：逻辑清晰+受益确定</h4>
        <div class="overflow-x-auto">
        <table class="w-full text-sm">
            <thead><tr class="text-blue-300 border-b border-blue-500/30"><th class="py-2 text-left">排序</th><th class="text-left">标的</th><th class="text-left">逻辑</th></tr></thead>
            <tbody class="text-gray-300">
                <tr class="border-b border-white/10"><td class="py-2">5</td><td>潮宏基(002345)</td><td>彩宝/K金/珍珠占比高，10%→5%减税弹性大于黄金为主的同行</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">6</td><td>大亚圣象(000910)</td><td>实木复合地板龙头，复合地板取消5%消费税（需核实复合地板收入占比）</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">7</td><td>周大生(002867)</td><td>珠宝连锁，镶嵌品类享减税但黄金为主弹性略小</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">8</td><td>黄河旋风(600172)</td><td>培育钻石+工业金刚石，人工宝石免征受益</td></tr>
                <tr class="border-b border-white/10"><td class="py-2">9</td><td>长城汽车(601633)</td><td>燃油车占比高=垫税多，现金流改善幅度相对大</td></tr>
                <tr><td class="py-2">10</td><td>菜百股份(605599)</td><td>区域黄金珠宝龙头，翡翠彩宝享减税但黄金为主弹性有限</td></tr>
            </tbody>
        </table>
        </div>
    </div>

    <div class="bg-gradient-to-r from-gray-500/10 to-slate-500/10 rounded-xl p-5 border border-gray-500/30">
        <h4 class="font-bold text-xl text-gray-400 mb-3">🥉 B级：情绪主题/需甄别真伪</h4>
        <p class="text-sm text-gray-400 mb-2">广汇汽车/中升控股（汽车经销商龙头，合规溢价但合规成本也上升）、中国中免（免税渠道价差待观察）、春风动力/钱江摩托（摩托车消费税现金流改善）、兔宝宝/德尔未来（复合地板但占比不确定）、四方达/惠丰钻石（培育钻石小市值）、迪阿股份（钻戒5%不变，镶嵌边际利好）</p>
    </div>

    <div class="bg-gradient-to-r from-red-500/10 to-rose-500/10 rounded-xl p-5 border border-red-500/30">
        <h4 class="font-bold text-xl text-red-400 mb-3">❌ C级：伪概念/回避</h4>
        <p class="text-sm text-gray-300">今日涨停小市值百货（茂业商业/中兴商业/中百集团/南宁百货/宁波中百/ST文峰）——纯情绪炒作，成为纳税人≠受益；大型游艇制造商（24米+税率升至15%）；小微4S店（合规成本飙升）；白酒短期不受影响（不要被恐慌情绪带节奏）</p>
    </div>
</div>
"""
)

# ===== 7. 持仓7只诊断 =====
gen.add_analysis_section(
    title="💼 持仓7只标的消费税改革影响：基本无关",
    icon="briefcase",
    content="""
<div class="space-y-3">
    <div class="bg-gray-500/10 rounded-xl p-5 border border-gray-500/30 text-center">
        <p class="text-xl text-gray-300 font-bold mb-2">消费税改革对你现有7只持仓无直接影响</p>
        <p class="text-gray-400">消费税改革仅涉及汽车/珠宝/游艇/摩托/烟花5个消费品目，与科技/半导体/算力/材料/电子元器件无直接关系</p>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3">
        <div class="bg-white/5 rounded-lg p-3 border border-white/10">
            <p class="text-gray-300"><strong>英维克/长电科技/华海诚科/雅克科技</strong>：算力/HBM/先进封装/半导体材料——科技制造，非消费品类，完全无关</p>
        </div>
        <div class="bg-white/5 rounded-lg p-3 border border-white/10">
            <p class="text-gray-300"><strong>铜冠铜箔/风华高科</strong>：铜箔/MLCC电子元器件——上游材料，不是终端消费品，无关</p>
        </div>
    </div>
    <p class="text-green-400 text-center mt-3">✅ 不需要因为消费税改革调整任何持仓。你的核心主线（AI算力/HBM/液冷/先进封装）与消费板块是不同资金方向，互不影响。</p>
</div>
"""
)

# ===== 8. 三情景+时间线 =====
gen.add_timeline(
    title="📅 关键时间节点",
    items=[
        {"date": "2027年1月1日", "event": "政策正式实施，小汽车/摩托/游艇/珠宝零售端开征", "type": "key"},
        {"date": "2027年3月1日", "event": "珠宝玉石2个月过渡期结束，全面新规执行", "type": "key"},
        {"date": "2027年H1", "event": "观察是否启动第二批品目（白酒/烟/成品油）征求意见", "type": "milestone"},
        {"date": "2027年下半年", "event": "运行稳定后央地收入划分方案出台，决定地方促消费实际力度", "type": "milestone"},
    ]
)

gen.add_analysis_section(
    title="🎯 三情景概率与走势预判",
    icon="target",
    content="""
<div class="space-y-3">
    <div class="bg-green-500/10 rounded-xl p-5 border border-green-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-green-400 font-bold">情景A：情绪退潮，真受益标的估值修复</span>
            <span class="text-green-400 font-bold text-lg">45%</span>
        </div>
        <p class="text-sm text-gray-300">1-2周概念炒作退潮后，资金回归业绩兑现。培育钻石（力量钻石/中兵红箭）+珠宝龙头（老凤祥/潮宏基）+整车龙头（比亚迪/吉利）走估值修复；小百货/小经销商A字杀跌。是基准情景。</p>
    </div>
    <div class="bg-amber-500/10 rounded-xl p-5 border border-amber-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-amber-400 font-bold">情景B：消费板块轮动持续1-2周</span>
            <span class="text-amber-400 font-bold text-lg">30%</span>
        </div>
        <p class="text-sm text-gray-300">中央经济工作会议扩内需政策+消费税改革+年末消费旺季，汽车+零售+免税+食品饮料轮涨，但无持续性，参考DeepSeek概念剧本。注意止盈。</p>
    </div>
    <div class="bg-red-500/10 rounded-xl p-5 border border-red-500/30">
        <div class="flex justify-between mb-2">
            <span class="text-red-400 font-bold">情景C：第二批品目（白酒）后移预期发酵</span>
            <span class="text-red-400 font-bold text-lg">25%</span>
        </div>
        <p class="text-sm text-gray-300">若市场开始博弈白酒/成品油也将后移，白酒板块短期承压（生产端不再垫税的利好vs经销商成本上升+终端价格博弈的利空）。这才是真正的大地震，关注政策信号。</p>
    </div>
</div>
"""
)

# ===== 9. 风险提示 =====
gen.add_risk_section([
    "政策执行细则可能存在补充调整，以国税总局后续文件为准",
    "培育钻石/珠宝/汽车受益弹性测算基于公开数据，实际业绩增厚幅度需等公司公告验证",
    "汽车经销商与厂家的税负分担博弈存在不确定性，可能影响最终利润分配",
    "第二批品目（白酒/烟/成品油）后移若超预期推进，将对消费板块产生重大影响",
    "市场短期情绪炒作可能导致概念股暴涨暴跌，追高风险极大",
    "珠宝玉石过渡期内（2027年1-2月）存在库存出清/抢跑等扰动因素",
    "实木复合地板企业受益幅度取决于复合地板收入占比，部分公司可能以独板实木/强化地板为主",
    "本报告不构成投资建议，个股推荐基于产业链逻辑分析，买卖决策请结合自身仓位风控",
])

# ===== 10. 投资结论 =====
gen.add_conclusion(
    conclusion=(
        "消费税改革是1994年以来最重要的消费税结构性调整，核心方向是「从生产端征税到消费端征税」，"
        "激励地方政府从「招工厂」转向「促消费」。但务必清醒认识：首批5个品目仅占消费税总额6-10%，"
        "白酒/烟/成品油三个大头（占80%+）未动，实际影响远小于今天的市场情绪反应。"
        "<br><br>"
        "<strong>确定性排序：培育钻石（免征最确定）> 珠宝品牌（10%→5%）> 整车企业（现金流改善）> 实木复合地板（取消消费税）> 摩托车/免税</strong>。"
        "<br><br>"
        "今天涨停的6只小市值百货股（茂业商业/中兴商业/中百/南百/宁波中百/ST文峰）是伪概念炒作——"
        "「成为纳税人≠受益」，本质是增加了合规成本，后续大概率A字杀跌，坚决不追。"
        "<br><br>"
        "对你现有7只持仓（英维克/长电/华海/雅克/铜冠/风华/ST建艺）<strong>无任何直接影响</strong>，"
        "消费税是消费板块独立逻辑，与你科技/算力/HBM主线互不干扰，不需要调仓。"
        "<br><br>"
        "真正值得关注的大事件是<strong>第二批品目后移</strong>——白酒/烟/成品油占消费税80%+，"
        "如果启动将引发产业链大地震，那才是需要重新评估大消费板块的时候。"
        "当前这5个品目只是「试验田」，情绪炒作价值大于业绩兑现价值。"
    ),
    rating="谨慎（概念炒作期回避，等分化后低吸真受益）"
)

# ===== 11. 发布 =====
result = gen.publish(
    title="消费税改革深度拆解：1.7万亿税源换道，哪些是真受益哪些是伪概念？",
    report_type="industry_chain",
    filename="20261215_消费税改革深度拆解_真受益与伪概念.html",
    excerpt="消费税改革首批5品目后移征收环节深度解读：培育钻石免征最确定/珠宝10%→5%/整车现金流改善/今日6只涨停百货全是伪概念/7只持仓无影响/三情景预判",
    auto_deploy=True
)
print("="*60)
print("发布结果：")
for k, v in result.items():
    print(f"  {k}: {v}")
