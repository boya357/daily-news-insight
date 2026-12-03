# -*- coding: utf-8 -*-
"""
DeepSeek DeepInfer昇腾开源深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard, CompareTable
from components.layout import Section

gen = DeepDiveGenerator(
    title="DeepInfer昇腾开源深度分析：国产AI全栈生产级闭环与产业链TOP10",
    subtitle="98K Tokens输入/P50首字时延277ms/每卡每小时收入117.9元/算力利用率98.5%"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "2026年12月1日，DeepSeek正式开源DeepInfer在华为昇腾平台上的生产级推理代码——"
        "这不是又一个实验室Demo，而是已经在生产环境承接DeepSeek V4.1 Flash大规模用户流量的成熟方案。"
        "核心数据：平均98K Tokens输入下，P50首字时延277ms，单流输出速度138 Tokens/s，"
        "昇腾950DT算力利用率达98.5%，每卡每小时收入117.9元（约为英伟达B200的37%）。"
        "这是国产AI产业的里程碑：从「能跑通」到「跑得好、能赚钱」，"
        "标志着国产「模型+芯片+推理栈」正式跑通生产级闭环。"
        "产业链受益顺序：昇腾整机（弹性最大）> 先进封装/液冷（业绩确定性高）> "
        "软件生态/AI应用（边际改善）> 光模块/网络设备（间接受益）。"
    ),
    bull_points=[
        "生产级验证：已承接DeepSeek V4.1 Flash大规模真实流量，不是PPT和实验室数据",
        "性能量化：算力利用率98.5%、首字时延277ms、每卡每小时收入117.9元",
        "全栈闭环：「国模+国芯」首次跑通生产级推理，软件短板被头部模型厂商补齐",
        "开源放大效应：DeepSeek把工程经验开放给全行业，降低昇腾使用门槛，加速生态扩散",
        "政策三重催化：BIS管制收紧+中国移动超节点集采(锁定昇腾)+广东十五五算力规划",
        "业绩开始兑现：神州数码Q3营收+61.82%、拓维信息+43.84%、华丰科技+43.01%",
        "持仓直接受益：长电科技(封装)、英维克(液冷)、雅克科技(HBM材料)、华海诚科(塑封料)"
    ],
    bear_points=[
        "数据来自DeepSeek自报，尚无第三方独立复现，存在一定的选择性披露风险",
        "97.2%缓存命中率是特定场景（长文档/Agent），普通短对话场景收益会打折扣",
        "昇腾950DT单卡性能约为B200的1/3，硬件代差仍显著，只是靠软件优化缩小了差距",
        "开源的是核心推理引擎，KV缓存系统、负载均衡等完整服务组件并未全部公开",
        "板块情绪已处于高位：常山北明6连板、拓维信息3连板，短期获利盘巨大",
        "美联储12月加息临近，全球科技股估值承压，可能传导至A股",
        "推理需求增长不等于算力硬件需求线性增长：软件优化提升利用率后，单位Token所需算力反而下降"
    ]
)

# ===== 2. 关键数据 =====
gen.add_stat_cards([
    StatCard(title="首字时延P50", value="277ms", subtitle="98K Tokens输入", trend_up=True, variant="purple"),
    StatCard(title="单流输出速度", value="138 tok/s", subtitle="全球第一梯队", trend_up=True, variant="blue"),
    StatCard(title="算力利用率", value="98.5%", subtitle="Prefill阶段", trend_up=True, variant="green"),
    StatCard(title="每卡每小时收入", value="117.9元", subtitle="约为B200的37%", trend_up=True, variant="indigo"),
], cols=4)

# ===== 3. 事件本质深度解析 =====
event_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">事件本质：不是又一个开源项目，而是国产AI全栈的「生产级毕业考试」</h3>

<p class="mb-4 text-gray-200 leading-relaxed">
DeepInfer开源昇腾代码这件事，表面看是"又一个开源项目"，但本质上是国产AI产业的一次<strong>生产级毕业考试</strong>。
理解它的分量，需要搞清楚三个层次的变化：
</p>

<div class="space-y-4 mb-6">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-purple-500/30">
        <h4 class="font-bold text-purple-300 mb-2">第一层：从「跑通」到「跑得好」——评价标准变了</h4>
        <p class="text-sm text-gray-300">
        过去国产芯片的适配新闻往往是"XX模型成功跑通"——但"跑通"和"能赚钱"之间隔着十万八千里。
        赛迪研究院钟新龙说的很到位：<strong>"国产算力的评价标准正从'离线跑分'转向真实业务的词元生产能力。"</strong>
        这次DeepSeek给出的是<strong>首字时延277ms、单流138 tok/s、每卡每小时收入117.9元</strong>——
        这不是跑分，这是线上业务的账单。能拿账单说话，才说明昇腾真的具备了商业部署的可行性。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30">
        <h4 class="font-bold text-blue-300 mb-2">第二层：从「硬件瓶颈」到「软件补齐」——短板被头部模型厂商填上了</h4>
        <p class="text-sm text-gray-300 mb-2">
        长期以来，国产AI算力的瓶颈<strong>从来不在硬件本身，而在于软件栈成熟度不足</strong>。
        CUDA生态经过十几年沉淀，算子库、通信组件、推理框架、调优工具形成完整闭环。
        国产NPU普遍面临：算子适配零散、内存调度策略缺失、分布式通信不稳定、长上下文推理优化不足等问题。
        </p>
        <p class="text-sm text-gray-300">
        DeepSeek这次开源的价值在于：它不是零散的算子补丁，而是<strong>生产级全链路方案</strong>——
        从FlashMLA稀疏注意力（Prefill 425 TFLOPS，利用率98.5%）、DeepGEMM矩阵乘（利用率99.8%）、
        DeepEP专家并行通信（带宽达物理上限90-95%），到异步调度、确定性采样、有界重放等系统级能力，
        把线上流量验证过的完整工程经验一次性开放出来。等于由头部模型厂商承担了最昂贵的底层工程试错成本，
        然后把结果免费给全行业用。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <h4 class="font-bold text-green-300 mb-2">第三层：从「单打独斗」到「协同迭代」——生态正循环开始转动</h4>
        <p class="text-sm text-gray-300">
        更深层的意义在于，它确立了<strong>"国产模型+国产算力"协同迭代</strong>的可行范式：
        昇腾提供硬件底座+CANN软件栈+超节点组网方案 → DeepSeek基于真实业务需求打磨推理引擎和算子 →
        成果开源回馈社区 → 更多模型厂商和开发者加入 → 反向推动硬件优化方向。
        这个闭环一旦转起来，就会像滚雪球一样加速。过去是"芯片厂单向推工具、模型厂被动移植"，
        现在变成"模型厂带着真实业务需求反向打磨软件栈"——这才是生态繁荣的正确姿势。
        </p>
    </div>
</div>

<h4 class="font-bold text-lg mb-3 text-amber-300">⚠️ 关键问题：每卡每小时收入117.9元，真的很牛吗？</h4>
<p class="mb-3 text-gray-200 leading-relaxed">
答案是：<strong>意义大于数字本身。</strong>需要理性看待这组数据：
</p>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-amber-500/30">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
            <h5 class="font-bold text-green-300 mb-2">✅ 值得肯定的部分</h5>
            <ul class="text-sm text-gray-300 space-y-1 list-disc pl-5">
                <li>首次公开国产芯片在<strong>真实生产环境</strong>中的收入数据，有了量化参照</li>
                <li>约为英伟达B200的37%，考虑到硬件代差（昇腾950约B200算力的1/3），<strong>软件优化已经把差距压缩到了硬件比例附近</strong></li>
                <li>97.2%的缓存命中率+98.5%的算力利用率，<strong>工程调优水平达到了全球第一梯队</strong></li>
                <li>对企业采购决策有实质影响：国产算力不再只是"安全合规的备选"，而是<strong>能兼顾体验与盈利的主算力选项</strong></li>
            </ul>
        </div>
        <div>
            <h5 class="font-bold text-red-300 mb-2">⚠️ 需要打折扣的部分</h5>
            <ul class="text-sm text-gray-300 space-y-1 list-disc pl-5">
                <li>数据来自<strong>DeepSeek自报</strong>，尚无第三方独立复现</li>
                <li>98K Tokens的平均输入是<strong>长文档/Agent场景</strong>，普通短对话收益会显著下降</li>
                <li>这是<strong>收入</strong>不是利润，包含了硬件折旧、电力、运维、带宽等成本</li>
                <li>完整服务所需的KV缓存、负载均衡等<strong>核心组件并未全部开源</strong></li>
                <li>硬件规格差距仍大：昇腾950 FP8算力约为GB200的17%，HBM带宽约为50%</li>
            </ul>
        </div>
    </div>
</div>
"""
gen.add_analysis_section("🔬 事件本质深度解析", event_analysis, icon="chip")

# ===== 4. 产业链传导路径 =====
chain_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">产业链传导路径与价值分布</h3>

<p class="mb-4 text-gray-200 leading-relaxed">
DeepInfer开源带来的产业影响不是均匀分布的，而是沿着<strong>"硬件→软件→应用"</strong>逐层传导，
越靠近硬件端业绩确定性越高，越靠近应用端弹性越大但兑现周期越长。具体可以分为五个层级：
</p>

<div class="space-y-3">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-red-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-red-300">第1层：昇腾整机/服务器（弹性最大、直接受益）</h4>
            <span class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-300">第一受益层</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        推理成本下降 → 更多客户愿意采购昇腾算力 → 整机/服务器订单增加。
        这是最直接的受益逻辑，因为开源直接降低了客户的试错成本和部署门槛。
        </p>
        <p class="text-sm text-gray-300">
        <strong>核心标的</strong>：<strong>神州数码</strong>（华为鲲鹏+昇腾双领先整机伙伴，中标中国移动超节点集采2048卡/117亿，Q3营收+61.82%）、
        <strong>拓维信息</strong>（昇腾整机核心厂商，V4全系列适配，3连板，Q3营收+43.84%）、
        <strong>常山北明</strong>（华为钻石级伙伴，6连板，政企集成+算力中心运营）、
        <strong>华丰科技</strong>（华为高速互联部件核心供应商，Q3营收+43.01%）、
        <strong>四川长虹</strong>（昇腾+鲲鹏服务器整机制造）
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-orange-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-orange-300">第2层：先进封装/HBM材料（业绩确定性最高）</h4>
            <span class="text-xs px-2 py-1 rounded bg-orange-500/20 text-orange-300">第二受益层</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        昇腾芯片出货量增加 → 先进封装需求增加 → HBM材料需求增加。
        这一层的业绩确定性最高，因为不管哪家国产GPU胜出，都需要封测和HBM材料。
        </p>
        <p class="text-sm text-gray-300">
        <strong>核心标的</strong>：<strong>长电科技</strong>（国内封测龙头，华为核心合作伙伴，XDFOI先进封装平台）、
        <strong>雅克科技</strong>（HBM前驱体全球核心供应商，SK海力士+华为双路径）、
        <strong>华海诚科</strong>（国内唯一HBM专用GMC塑封料量产）、
        <strong>兴发集团</strong>（存储级高纯次磷酸钠全球最大产能）、
        <strong>通富微电</strong>（5nm Chiplet已量产）
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-yellow-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-yellow-300">第3层：液冷散热（基础设施刚需）</h4>
            <span class="text-xs px-2 py-1 rounded bg-yellow-500/20 text-yellow-300">第三受益层</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        昇腾超节点单柜支持千卡互联，风冷已经满足不了散热需求，液冷成为必选项。
        推理需求增长带动智算中心建设，液冷是基础设施层的刚性需求。
        </p>
        <p class="text-sm text-gray-300">
        <strong>核心标的</strong>：<strong>英维克</strong>（液冷龙头，算力+储能双轮驱动，持仓标的）、
        <strong>申菱环境</strong>（数据中心液冷温控）、
        <strong>烽火通信</strong>（长江计算液冷超算与超节点产品）、
        <strong>高澜股份</strong>（液冷散热）
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-green-300">第4层：软件生态/AI应用（边际改善，弹性大）</h4>
            <span class="text-xs px-2 py-1 rounded bg-green-500/20 text-green-300">第四受益层</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        推理成本下降 → AI应用更便宜 → 应用侧放量 → 软件公司受益。
        这一层弹性大但兑现周期长，需要跟踪实际订单和收入变化。
        </p>
        <p class="text-sm text-gray-300">
        <strong>核心标的</strong>：<strong>软通动力</strong>（天璇MaaS平台，AI工程服务）、
        <strong>润和软件</strong>（HopeOS操作系统+AIRUNS训推平台，金融机构落地）、
        <strong>创意信息</strong>（昇腾生态合作伙伴，数据库+AI）、
        <strong>先进数通</strong>（金融IT+昇腾生态）、
        <strong>掌阅科技</strong>（短剧+AI应用间接受益）
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-blue-300">第5层：光模块/网络设备（间接受益）</h4>
            <span class="text-xs px-2 py-1 rounded bg-blue-500/20 text-blue-300">第五受益层</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        智算中心建设需要光模块和高速网络设备。但这一层受海外需求影响更大，
        国产算力建设的边际贡献相对有限。
        </p>
        <p class="text-sm text-gray-300">
        <strong>核心标的</strong>：<strong>中际旭创</strong>（全球光模块龙头）、
        <strong>新易盛</strong>（高速光模块）、
        <strong>天孚通信</strong>（光器件）
        </p>
    </div>
</div>
"""
gen.add_analysis_section("🏭 产业链传导路径与价值分布", chain_analysis, icon="factory")

# ===== 5. 核心标的排序TOP10 =====
top10_headers = ["排名", "标的", "代码", "受益层级", "关联度", "核心逻辑", "弹性评级"]
top10_rows = [
    ["S1", "神州数码", "000034", "昇腾整机", "★★★★★",
     "华为鲲鹏+昇腾双领先整机伙伴，中标移动超节点2048卡/117亿，Q3营收+61.82%", "S级"],
    ["S2", "拓维信息", "002261", "昇腾整机", "★★★★★",
     "昇腾整机核心厂商，DeepSeek V4全系列适配，3连板龙一，Q3营收+43.84%", "S级"],
    ["S3", "长电科技", "600584", "先进封装", "★★★★☆",
     "国内封测龙头，华为核心合作伙伴，昇腾+壁仞双线受益，业绩确定性最高", "S级"],
    ["A1", "雅克科技", "002409", "HBM材料", "★★★★",
     "HBM前驱体全球核心供应商，昇腾+HBM+国产替代三重逻辑", "A级"],
    ["A2", "英维克", "002837", "液冷散热", "★★★★",
     "液冷龙头，昇腾超节点液冷刚需，算力+储能双轮驱动", "A级"],
    ["A3", "华丰科技", "688629", "高速互联", "★★★☆",
     "华为高速互联部件核心供应商，超节点高速互联需求爆发，Q3营收+43.01%", "A级"],
    ["B1", "常山北明", "000158", "昇腾生态", "★★★",
     "华为钻石级伙伴，政企集成+算力中心运营，6连板情绪龙头", "B级"],
    ["B2", "华海诚科", "688535", "塑封料", "★★★★",
     "国内唯一HBM专用GMC塑封料，先进封装放量直接受益", "B级"],
    ["B3", "创意信息", "300366", "软件生态", "★★★",
     "昇腾生态合作伙伴，数据库+AI双轮，20CM弹性标的", "B级"],
    ["B4", "软通动力", "301236", "AI应用", "★★☆",
     "天璇MaaS平台，AI工程服务，受益于推理成本下降带动应用放量", "B级"],
]

table = CompareTable(headers=top10_headers, rows=top10_rows, highlight_rows=[0, 1, 2])
gen.report.add(Section("🏆 核心受益标的排序TOP10", table))

# ===== 6. 持仓股影响分析 =====
holding_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">持仓股影响深度分析</h3>

<div class="space-y-4">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-green-300">✅ 长电科技（600584）：受益最确定，先进封装量价齐升</h4>
            <span class="px-3 py-1 rounded-full bg-green-500/20 text-green-300 text-sm font-bold">S级受益</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>受益逻辑</strong>：长电是华为昇腾芯片的核心封测合作伙伴。
        DeepInfer开源降低了昇腾的使用门槛，会带动更多客户采购昇腾算力，
        进而拉动昇腾芯片出货量，长电作为封测厂直接受益。
        先进封装已从"后道工序"升级为"性能决定因素"，量价齐升逻辑最硬。
        </p>
        <p class="text-sm text-amber-300">
        📈 现价约52.58元（上周五收盘价，本周继续上涨）。操作建议：
        底仓持有不动；机动仓反弹至55元以上减1/4，58元以上再减1/4；
        回踩48-50元区间可加仓。注意：连续上涨后短期获利盘大，不追高。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-blue-300">✅ 英维克（002837）：液冷刚需，间接受益</h4>
            <span class="px-3 py-1 rounded-full bg-blue-500/20 text-blue-300 text-sm font-bold">A级受益</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>受益逻辑</strong>：昇腾超节点单柜支持千卡互联，功耗巨大，
        风冷满足不了散热需求，液冷成为必选项。推理成本下降带动昇腾算力采购增加，
        智算中心建设加速，液冷散热是基础设施层的刚性需求。
        英维克作为液冷龙头，同时受益于算力和储能两条主线。
        </p>
        <p class="text-sm text-amber-300">
        📈 现价约33.64元（上周五涨停价）。操作建议：
        32.5元以上减1/3机动仓，35元以上再减1/3；回踩30元以下可加仓1/4，
        跌破28.5元止损。液冷逻辑是中长期的，但短期涨幅已大，按纪律执行。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-purple-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-purple-300">✅ 雅克科技（002409）：HBM材料，产业链上游受益</h4>
            <span class="px-3 py-1 rounded-full bg-purple-500/20 text-purple-300 text-sm font-bold">A级受益</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>受益逻辑</strong>：昇腾芯片需要HBM，HBM制造需要前驱体。
        雅克科技UP Chemical是SK海力士HBM4前驱体核心供应商，
        同时正在联合华为开发HBM级前驱体。昇腾出货量增加 → HBM需求增加 → 前驱体需求增加。
        但注意：雅克的逻辑更多受全球HBM扩产周期驱动，昇腾的边际贡献是增量而非核心变量。
        </p>
        <p class="text-sm text-amber-300">
        📈 现价约80.14元（上周五涨停价）。操作建议：
        75元以上减1/3机动仓，80元以上再减1/3；
        回踩70元以下轻仓1/5，65元以下加1/5，跌破60元止损。
        今日已到80元减仓位，按纪律执行。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-pink-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-pink-300">✅ 华海诚科（688535）：塑封料弹性标的</h4>
            <span class="px-3 py-1 rounded-full bg-pink-500/20 text-pink-300 text-sm font-bold">A级受益</span>
        </div>
        <p class="text-sm text-gray-300 mb-2">
        <strong>受益逻辑</strong>：先进封装需要高端塑封料，HBM封装需要GMC颗粒状塑封料。
        华海诚科是国内唯一量产HBM专用GMC塑封料的公司，已通过长电/通富认证。
        昇腾出货量增加 → 先进封装需求增加 → 塑封料需求增加。
        </p>
        <p class="text-sm text-amber-300">
        📈 现价约78.35元（上周五20cm涨停价）。操作建议：
        65元以上就该减1/3，现在已远超减仓位，明天冲高时果断减1/3机动仓；
        回踩60元以下轻仓1/5，55元以下加1/5，跌破50元止损。
        20cm涨停后波动会加剧，纪律比逻辑更重要。
        </p>
    </div>
    
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-gray-500/30">
        <div class="flex justify-between items-center mb-2">
            <h4 class="font-bold text-gray-300">➖ 风华高科、铜冠铜箔、*ST建艺：弱关联或无关</h4>
            <span class="px-3 py-1 rounded-full bg-gray-500/20 text-gray-300 text-sm font-bold">弱受益</span>
        </div>
        <p class="text-sm text-gray-300">
        <strong>风华高科</strong>（MLCC）：与昇腾/DeepSeek无直接关联，
        AI算力扩张是间接利好。Q3净利+470%业绩拐点明确，优先加仓逻辑不变。
        </p>
        <p class="text-sm text-gray-300 mt-2">
        <strong>铜冠铜箔</strong>：PCB铜箔与昇腾无直接关系，
        AI服务器PCB用铜箔有间接利好，但逻辑链条较长。
        </p>
        <p class="text-sm text-gray-300 mt-2">
        <strong>*ST建艺</strong>：完全无关。
        </p>
    </div>
</div>
"""
gen.add_analysis_section("📊 持仓股影响分析", holding_analysis, icon="chart")

# ===== 7. 三大里程碑对比 =====
milestone_headers = ["里程碑事件", "时间", "意义等级", "核心验证点", "产业链影响"]
milestone_rows = [
    ["华为HBM技术突破", "2026.11.23", "★★★★☆",
     "W2W混合键合+4096bit位宽，架构创新绕开EUV",
     "HBM材料/先进封装受益最直接，国产存储链预期提升"],
    ["壁仞BR20X送测", "2026.11.25", "★★★☆☆",
     "性能达H200水平，BIS清单后全面国产替代",
     "国产GPU板块情绪提振，先进封装间接受益"],
    ["DeepInfer昇腾开源", "2026.12.01", "★★★★★",
     "生产级验证+全栈闭环+开源放大效应，软件短板补齐",
     "全链条受益，昇腾整机弹性最大，软件/应用边际改善最显著"],
]
gen.add_competitive_analysis(headers=milestone_headers, rows=milestone_rows, highlight_rows=[2])

# ===== 8. 催化时间线 =====
gen.add_timeline([
    {"date": "2026年9月", "title": "DeepSeek集中开源6项昇腾基础组件（TileLang/DeepGEMM/FlashMLA等）", "type": "info"},
    {"date": "2026年10月", "title": "DeepInfer推理框架开源，同时支持英伟达和昇腾", "type": "info"},
    {"date": "2026年11月19日", "title": "华为云ModelArts支持一键部署DeepSeek V4.1 Flash", "type": "success"},
    {"date": "2026年11月23日", "title": "华为ISSCC 2027连发4篇3D集成论文，自研HBM方案曝光", "type": "warning"},
    {"date": "2026年11月25日", "title": "壁仞BR20X性能达H200水平，已送测头部客户", "type": "warning"},
    {"date": "2026年11月30日", "title": "华为云昇腾950智算集群面向海外商用，单集群1EFLOPS FP8", "type": "success"},
    {"date": "2026年12月1日", "title": "DeepSeek开源DeepInfer昇腾生产级推理代码，披露完整线上数据", "type": "danger"},
    {"date": "2026年12月", "title": "新一代国产模型加速发布（中信证券预测）；中国移动超节点集采落地", "type": "warning"},
    {"date": "2027年", "title": "国产芯片满足更多大型模型的训练和推理需求（中信证券预测）", "type": "danger"},
    {"date": "2027年Q1", "title": "昇腾960预计送样，下一代自研HBM容量翻倍", "type": "warning"},
], title="📅 催化时间线与操作节奏")

# ===== 9. 风险提示 =====
gen.add_risk_section([
    "**数据真实性风险**：性能和收入数据来自DeepSeek自报，尚无第三方独立复现",
    "**场景局限性**：97.2%缓存命中率是长文档/Agent场景的结果，普通短对话场景收益会打折扣",
    "**硬件代差风险**：昇腾950算力约为B200的1/3，硬件差距不是软件优化能完全弥补的",
    "**开源不完整**：KV缓存系统、负载均衡等完整服务组件并未全部公开，第三方部署仍有门槛",
    "**情绪过热风险**：常山北明6连板、拓维信息3连板，板块短期情绪过热，获利盘巨大",
    "**加息压制风险**：美联储12月加息临近，全球科技股估值承压",
    "**推理效率反论**：软件优化提升算力利用率，意味着单位Token所需硬件可能减少，长期可能压制硬件需求增速",
    "**竞争加剧风险**：国产GPU/算力赛道参与者众多，价格战可能压缩利润空间",
])

# ===== 10. 投资结论 =====
gen.add_conclusion(
    conclusion=(
        "DeepInfer昇腾开源是国产AI产业的里程碑事件——它标志着「国产模型+国产算力」"
        "正式跑通了生产级闭环，从「能跑通」进入「跑得好、能赚钱」的新阶段。"
        "软件短板的补齐会降低全行业使用昇腾的门槛，加速生态扩散，形成正向循环。\n\n"
        "操作策略：①核心持仓（长电科技、英维克、雅克科技、华海诚科）继续持有底仓，"
        "但连续暴涨后必须按纪律减机动仓——80元以上雅克减、78元以上华海减、55元以上长电减、35元以上英维克减；"
        "②弹性标的（拓维信息、神州数码等昇腾整机）情绪已在高位，不追高，等回踩再考虑；"
        "③风华高科业绩确定性最强，优先加仓逻辑不变，调仓时可向业绩股倾斜；"
        "④总仓位控制在5-6成，保留现金应对美联储加息和板块回调风险；"
        "⑤这是一条中长期主线，不要用短线思维去做，分批建仓、波段操作、纪律第一。"
    ),
    rating="推荐"
)

# 保存并发布
result = gen.publish(
    title="DeepInfer昇腾开源深度分析：国产AI全栈生产级闭环与产业链TOP10",
    report_type="industry_chain",
    filename="20261201_DeepInfer昇腾开源深度分析_国产AI全栈生产级闭环与产业链TOP10.html",
    excerpt="DeepSeek开源DeepInfer昇腾生产级推理代码：98K输入下首字时延277ms/算力利用率98.5%/每卡每小时收入117.9元。国产「模型+芯片+推理栈」正式跑通生产级闭环，全链条受益标的排序与7只持仓股逐只诊断。",
    auto_deploy=True
)

print("发布结果：", result)
