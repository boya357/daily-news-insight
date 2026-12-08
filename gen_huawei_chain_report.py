# -*- coding: utf-8 -*-
"""
华为产业链/国产替代深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard, CompareTable

gen = DeepDiveGenerator(
    title="华为产业链深度全景：国产替代从「能用」到「好用」，谁是真正的受益龙头？",
    subtitle="五大产业链×三层价值排序×TOP20标的×2026年12月最新版"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "华为产业链正在经历从「概念炒作」到「业绩兑现」的关键转折。核心判断："
        "①华为已经从一家公司变成了一个产业生态体系，算力（昇腾）、存储（HBM）、终端（鸿蒙/智界）、"
        "汽车（问界/智界）、通信（5G-A）五条主线并行；②国产替代逻辑正在从「能跑通」升级为「跑得好、能赚钱」，"
        "DeepSeek V4.1在昇腾上跑生产级流量、长鑫HBM3e良率40%、MiniMax M4适配国产芯片都是里程碑；"
        "③投资优先级：算力硬件＞先进封装/HBM材料＞高速互联＞液冷散热＞软件生态＞终端应用；"
        "④TOP3标的：神州数码（昇腾服务器龙一）、长电科技（先进封装龙一）、雅克科技（HBM材料龙一）。"
    ),
    bull_points=[
        "昇腾950系列性能验证完成：DeepSeek V4.1生产级流量跑通，推理经济性达到B200的37%",
        "Atlas 960超节点发布：支持4096卡，8EFLOPS算力，迭代速度超预期",
        "长鑫HBM3e量产落地：初期良率40%，远超市场预期20-30%，2027Q2预计50-70%",
        "华为自研HBM双路线：定制化Hi系列（昇腾专用）+长鑫标准化路线并行",
        "国产软件生态快速成熟：CANN月活开发者5200+，原生训练模型超40个",
        "BIS管制持续加码：云端算力和制造服务被纳入，国产替代刚需进一步强化",
        "政策红利：广东算力「十五五」规划等地方政策密集出台，优先采购国产算力",
        "订单落地加速：中电信8192卡超节点、DeepSeek 16万张卡传闻、摩尔线程2万卡交付",
        "汽车+终端双线发力：问界/智界销量持续爆款，鸿蒙生态设备超10亿台",
        "华为产业链公司业绩逐季改善：从主题炒作进入业绩兑现阶段"
    ],
    bear_points=[
        "估值偏高：纯概念标的PE动辄上百倍，业绩能否跟上存疑",
        "技术代差仍大：HBM约差2年、AI芯片约差1-2代、EDA/设备差距更大",
        "良率爬坡风险：长鑫HBM3e 40%良率刚起步，到商用的70%+还需要时间",
        "出口管制升级风险：美国可能进一步收紧设备、材料、EDA的管制",
        "订单验证周期长：国产替代从验证到批量下单需要时间，业绩兑现滞后",
        "情绪波动大：华为概念股容易暴涨暴跌，追高容易被套",
        "概念股鱼龙混杂：很多「华为概念」只是沾边，实际收入占比极低",
        "板块轮动快：从算力到鸿蒙到汽车，热点切换频繁，踩不准节奏就亏钱",
        "美国大选不确定性：政策走向可能影响中美科技博弈节奏"
    ]
)

# ===== 2. 关键数据 =====
gen.add_stat_cards([
    StatCard(title="昇腾950DT", value="4096卡", subtitle="Atlas 960超节点规模", trend_up=True, variant="green"),
    StatCard(title="长鑫HBM3e良率", value="40%", subtitle="2027Q2预计50-70%", trend_up=True, variant="green"),
    StatCard(title="CANN月活开发者", value="5200+", subtitle="外部开发者占61%", trend_up=True, variant="green"),
    StatCard(title="2027国产GPU", value="~650万颗", subtitle="华为290万+寒武纪55万+海光45万", trend_up=True, variant="yellow"),
], cols=4)

# ===== 3. 五大产业链全景 =====
chain_overview = """
<h3 class="text-xl font-bold mb-4 text-white">华为产业链五大主线全景</h3>

<p class="text-gray-200 mb-6 leading-relaxed">
华为已经不是一家单纯的手机公司或通信公司，而是一个横跨<strong>算力、存储、终端、汽车、通信</strong>
五大领域的产业生态体系。每条主线都有独立的产业逻辑和投资机会，但共享"国产替代"和"华为品牌"两个核心催化。
</p>

<div class="space-y-4">
    <!-- 算力主线 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-blue-500/30">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-blue-300 text-lg">🧠 主线一：AI算力（昇腾/鲲鹏）—— 确定性最高、弹性最大</h4>
            <span class="px-3 py-1 rounded-full bg-blue-500/20 text-blue-300 text-sm">优先级：S级</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
            <div>
                <p class="font-bold text-gray-200 mb-1">核心逻辑</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li>BIS管制倒逼国产算力替代，刚需确定</li>
                    <li>昇腾950性能验证完成，进入规模商用阶段</li>
                    <li>DeepSeek/MiniMax等头部模型适配，软件生态提速</li>
                    <li>超节点架构突破，集群规模从1024→4096→8192卡</li>
                </ul>
            </div>
            <div>
                <p class="font-bold text-gray-200 mb-1">产业链环节</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li><strong>芯片设计</strong>：华为海思（自研）</li>
                    <li><strong>服务器/整机</strong>：神州数码、拓维信息、软通动力</li>
                    <li><strong>超节点/智算中心</strong>：中科曙光、浪潮信息、常山北明</li>
                    <li><strong>高速互联</strong>：华丰科技、光库科技、光迅科技</li>
                    <li><strong>液冷散热</strong>：英维克、申菱环境</li>
                    <li><strong>软件生态</strong>：润和软件、诚迈科技、常山北明</li>
                </ul>
            </div>
        </div>
        <p class="text-sm text-blue-300 mt-2">
        <strong>核心判断</strong>：算力是华为产业链最硬的主线，订单正在落地、业绩开始兑现，不是纯概念。
        优先选<strong>有实际订单、收入占比高</strong>的标的，避开纯概念炒作股。
        </p>
    </div>
    
    <!-- 存储主线 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-purple-500/30">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-purple-300 text-lg">💾 主线二：存储/HBM —— 瓶颈环节，国产突破意义重大</h4>
            <span class="px-3 py-1 rounded-full bg-purple-500/20 text-purple-300 text-sm">优先级：S级</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
            <div>
                <p class="font-bold text-gray-200 mb-1">核心逻辑</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li>HBM是AI算力的核心瓶颈，供需缺口持续扩大</li>
                    <li>华为自研HBM + 长鑫标准化HBM3e，双线突破</li>
                    <li>长鑫HBM3e良率40%，起点超预期，爬坡速度快</li>
                    <li>HBM带动先进封装、材料、设备全链条需求</li>
                </ul>
            </div>
            <div>
                <p class="font-bold text-gray-200 mb-1">产业链环节</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li><strong>DRAM颗粒</strong>：长鑫存储（未上市）</li>
                    <li><strong>HBM设计</strong>：华为海思（自研）</li>
                    <li><strong>先进封测</strong>：长电科技、通富微电、华天科技</li>
                    <li><strong>前驱体材料</strong>：雅克科技、华海诚科、兴发集团</li>
                    <li><strong>键合设备</strong>：新莱应材、北方华创</li>
                    <li><strong>测试设备</strong>：华峰测控、长川科技</li>
                </ul>
            </div>
        </div>
        <p class="text-sm text-purple-300 mt-2">
        <strong>核心判断</strong>：HBM是AI算力的"精饲料"，没有HBM就没有AI大模型训练。
        国产HBM突破的意义不亚于AI芯片本身，上游材料和封测的确定性最高。
        </p>
    </div>
    
    <!-- 汽车主线 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-green-300 text-lg">🚗 主线三：智能汽车（问界/智界）—— 销量验证，业绩最实</h4>
            <span class="px-3 py-1 rounded-full bg-green-500/20 text-green-300 text-sm">优先级：A级</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
            <div>
                <p class="font-bold text-gray-200 mb-1">核心逻辑</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li>问界/智界销量持续爆款，华为智选模式验证成功</li>
                    <li>华为赋能：智能驾驶+智能座舱+鸿蒙生态</li>
                    <li>从"卖车"到"卖智能汽车解决方案"的商业模式升级</li>
                    <li>2027年华为系汽车销量有望冲击100万辆</li>
                </ul>
            </div>
            <div>
                <p class="font-bold text-gray-200 mb-1">产业链环节</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li><strong>整车合作</strong>：赛力斯、江淮汽车、奇瑞</li>
                    <li><strong>智能驾驶</strong>：千方科技、万集科技</li>
                    <li><strong>车载光学</strong>：欧菲光、水晶光电、联创电子</li>
                    <li><strong>鸿蒙座舱</strong>：华阳集团、中科创达、德赛西威</li>
                    <li><strong>车载PCB/连接器</strong>：沪电股份、胜蓝股份</li>
                </ul>
            </div>
        </div>
    </div>
    
    <!-- 终端主线 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-amber-500/30">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-amber-300 text-lg">📱 主线四：终端/鸿蒙 —— 生态扩张，长期价值</h4>
            <span class="px-3 py-1 rounded-full bg-amber-500/20 text-amber-300 text-sm">优先级：B级</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
            <div>
                <p class="font-bold text-gray-200 mb-1">核心逻辑</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li>鸿蒙生态设备超10亿台，成为全球第三大移动生态</li>
                    <li>华为手机/平板/PC回归，拉动供应链复苏</li>
                    <li>纯血鸿蒙即将发布，去安卓化加速</li>
                    <li>鸿蒙智行、鸿蒙智家全场景生态铺开</li>
                </ul>
            </div>
            <div>
                <p class="font-bold text-gray-200 mb-1">产业链环节</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li><strong>软件适配</strong>：润和软件、常山北明、软通动力</li>
                    <li><strong>芯片代工</strong>：中芯国际（港股）</li>
                    <li><strong>射频/PA</strong>：卓胜微、唯捷创芯</li>
                    <li><strong>结构件/组装</strong>：歌尔股份、立讯精密</li>
                    <li><strong>光学/CIS</strong>：韦尔股份、水晶光电</li>
                </ul>
            </div>
        </div>
    </div>
    
    <!-- 通信主线 -->
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-cyan-500/30">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-cyan-300 text-lg">📡 主线五：通信/5G-A —— 基础设施，稳健配置</h4>
            <span class="px-3 py-1 rounded-full bg-cyan-500/20 text-cyan-300 text-sm">优先级：B级</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
            <div>
                <p class="font-bold text-gray-200 mb-1">核心逻辑</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li>5G-A商用加速，华为引领标准和设备</li>
                    <li>运营商资本开支回暖，5G建设进入下半场</li>
                    <li>AI算力拉动光网络和数据通信需求</li>
                    <li>卫星通信、5G NTN等新技术方向</li>
                </ul>
            </div>
            <div>
                <p class="font-bold text-gray-200 mb-1">产业链环节</p>
                <ul class="text-gray-400 list-disc pl-5 space-y-1">
                    <li><strong>主设备</strong>：华为（自研）/中兴通讯</li>
                    <li><strong>光模块</strong>：中际旭创、新易盛、天孚通信</li>
                    <li><strong>光器件</strong>：光迅科技、华工科技</li>
                    <li><strong>PCB</strong>：沪电股份、深南电路、生益科技</li>
                    <li><strong>滤波器/射频</strong>：大富科技、武汉凡谷</li>
                </ul>
            </div>
        </div>
    </div>
</div>
"""
gen.add_analysis_section("🌐 五大产业链全景", chain_overview, icon="chip")

# ===== 4. 三层价值排序 =====
value_ranking = """
<h3 class="text-xl font-bold mb-4 text-white">三层价值排序：谁最受益？谁最有弹性？</h3>

<p class="text-gray-200 mb-6 leading-relaxed">
华为产业链不是所有环节都一样赚钱。我按<strong>价值量占比、国产替代空间、业绩弹性</strong>三个维度，
把整条链分成三个层级。越靠近上游核心环节，越稀缺、越受益。
</p>

<div class="space-y-4">
    <!-- 价值核心层 -->
    <div class="bg-gradient-to-r from-purple-500/10 to-blue-500/10 backdrop-blur rounded-xl p-5 border-2 border-purple-500/50">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-xl text-purple-300">🥇 价值核心层（S级）—— 卡脖子环节，量价齐升</h4>
            <span class="px-3 py-1 rounded-full bg-purple-500/30 text-white text-sm font-bold">弹性★★★★★</span>
        </div>
        <p class="text-sm text-gray-200 mb-3">
        这些是AI算力和先进封装的核心瓶颈环节，技术壁垒最高、国产替代空间最大、量价齐升弹性最强。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-purple-300 text-sm">HBM前驱体/材料</p>
                <p class="text-xs text-gray-400 mt-1">雅克科技、华海诚科、兴发集团</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★★★ | 国产空间：95%+</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-purple-300 text-sm">先进封测</p>
                <p class="text-xs text-gray-400 mt-1">长电科技、通富微电</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★★☆ | 国产空间：60%+</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-purple-300 text-sm">高速连接器</p>
                <p class="text-xs text-gray-400 mt-1">华丰科技</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★★☆ | 国产空间：80%+</p>
            </div>
        </div>
    </div>
    
    <!-- 价值中间层 -->
    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 backdrop-blur rounded-xl p-5 border border-blue-500/50">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-xl text-blue-300">🥈 价值中间层（A级）—— 订单兑现，业绩增长</h4>
            <span class="px-3 py-1 rounded-full bg-blue-500/30 text-white text-sm font-bold">弹性★★★★</span>
        </div>
        <p class="text-sm text-gray-200 mb-3">
        这些环节有明确的订单和收入贡献，业绩正在兑现，确定性较强。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-blue-300 text-xs">昇腾服务器</p>
                <p class="text-xs text-gray-400 mt-1">神州数码、拓维信息</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★☆☆</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-blue-300 text-xs">液冷散热</p>
                <p class="text-xs text-gray-400 mt-1">英维克、申菱环境</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★☆☆</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-blue-300 text-xs">光模块/光器件</p>
                <p class="text-xs text-gray-400 mt-1">中际旭创、光库科技</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★★☆</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-blue-300 text-xs">PCB/载板</p>
                <p class="text-xs text-gray-400 mt-1">沪电股份、深南电路</p>
                <p class="text-xs text-gray-500 mt-1">壁垒：★★★☆☆</p>
            </div>
        </div>
    </div>
    
    <!-- 价值外围层 -->
    <div class="bg-gradient-to-r from-gray-500/10 to-slate-500/10 backdrop-blur rounded-xl p-5 border border-gray-500/50">
        <div class="flex justify-between items-center mb-3">
            <h4 class="font-bold text-xl text-gray-300">🥉 价值外围层（B级）—— 概念性强，业绩弹性低</h4>
            <span class="px-3 py-1 rounded-full bg-gray-500/30 text-white text-sm font-bold">弹性★★★</span>
        </div>
        <p class="text-sm text-gray-200 mb-3">
        这些环节华为概念属性强，但实际收入占比低、业绩弹性小，更多是情绪炒作。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-gray-300 text-xs">鸿蒙软件适配</p>
                <p class="text-xs text-gray-400 mt-1">润和软件、常山北明</p>
                <p class="text-xs text-gray-500 mt-1">收入占比：&lt;5%</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-gray-300 text-xs">系统集成/分销</p>
                <p class="text-xs text-gray-400 mt-1">华胜天成、四川长虹</p>
                <p class="text-xs text-gray-500 mt-1">收入占比：&lt;3%</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-gray-300 text-xs">元器件分销</p>
                <p class="text-xs text-gray-400 mt-1">深圳华强</p>
                <p class="text-xs text-gray-500 mt-1">毛利率：&lt;10%</p>
            </div>
            <div class="bg-black/30 rounded-lg p-3">
                <p class="font-bold text-gray-300 text-xs">终端供应链</p>
                <p class="text-xs text-gray-400 mt-1">歌尔、立讯等</p>
                <p class="text-xs text-gray-500 mt-1">体量大增速慢</p>
            </div>
        </div>
    </div>
</div>

<div class="bg-amber-500/10 backdrop-blur rounded-xl p-4 border border-amber-500/30 mt-4">
    <h4 class="font-bold text-amber-300 mb-2">💡 投资原则</h4>
    <ol class="text-sm text-gray-300 list-decimal pl-5 space-y-1">
        <li><strong>优选上游核心环节</strong>：越卡脖子、越稀缺的环节，弹性越大——HBM材料＞封测＞连接器＞服务器＞软件</li>
        <li><strong>优选有实际订单的</strong>：有明确华为收入占比的＞沾边概念的，看业绩不看故事</li>
        <li><strong>优选低估值的</strong>：同等逻辑下，PE低的安全垫厚——长电科技(25倍)＞雅克科技(40倍)＞纯概念股(100倍+)</li>
        <li><strong>避开纯情绪标的</strong>：华胜天成、四川长虹这类收入占比极低的，涨得快跌得也快，只适合短线博弈</li>
    </ol>
</div>
"""
gen.add_analysis_section("💎 三层价值排序", value_ranking, icon="chart")

# ===== 5. TOP20标的排序 =====
top20_data = [
    # S级 - 最核心
    ["S1", "神州数码", "000034", "昇腾服务器龙一", "高", "20-30%", "Atlas 950/960服务器主力供应商，收入占比高", "40-50"],
    ["S2", "长电科技", "600584", "先进封测龙一", "很高", "15-25%", "HBM/Chiplet封装技术领先，华为核心供应商", "25-30"],
    ["S3", "雅克科技", "002409", "HBM前驱体龙一", "很高", "30-50%", "UP Chemical是SK海力士+华为双供应商", "35-45"],
    # A级 - 高确定性
    ["A1", "华海诚科", "688535", "HBM塑封料龙头", "高", "50-80%", "GMC颗粒料唯一国产，华为HBM配套", "60-80"],
    ["A2", "华丰科技", "688629", "高速连接器龙头", "高", "30-50%", "224G背板连接器，昇腾服务器核心供应商", "50-70"],
    ["A3", "拓维信息", "002261", "昇腾生态龙二", "高", "20-40%", "AI算力一体机+鸿蒙生态，DeepSeek适配", "50-70"],
    ["A4", "英维克", "002837", "液冷散热龙头", "中高", "20-30%", "数据中心液冷+智算中心散热，华为间接配套", "30-40"],
    ["A5", "兴发集团", "600141", "次磷酸钠龙头", "中高", "15-25%", "华为W2W路线化学镀耗材核心供应商", "15-20"],
    ["A6", "通富微电", "002156", "先进封装龙二", "高", "20-30%", "AMD+华为双客户，Chiplet技术领先", "30-40"],
    ["A7", "软通动力", "301236", "昇腾服务器+软件", "中高", "15-25%", "鲲鹏/昇腾服务器+鸿蒙/欧拉生态", "35-45"],
    ["A8", "光库科技", "300620", "光交换器件", "中高", "25-40%", "MEMS光开关用于Atlas光电路交换", "40-60"],
    # B级 - 弹性标的
    ["B1", "润和软件", "300339", "鸿蒙生态核心", "中", "30-50%", "OpenHarmony核心共建单位", "80-120"],
    ["B2", "常山北明", "000158", "华为云+鸿蒙", "中", "25-45%", "华为云最大经销商之一", "40-60"],
    ["B3", "沪电股份", "002463", "AI服务器PCB", "中高", "15-25%", "高速PCB，AI服务器+华为配套", "25-35"],
    ["B4", "申菱环境", "301018", "华为液冷供应商", "中", "20-35%", "与华为合作超10年，液冷温控", "30-40"],
    ["B5", "中际旭创", "300308", "光模块龙头", "中高", "10-20%", "800G/1.6T光模块，AI算力配套", "25-30"],
    ["B6", "深圳华强", "000062", "华为海思分销", "中低", "15-25%", "电子元器件分销，海思授权分销商", "20-30"],
    ["B7", "诚迈科技", "300598", "鸿蒙/操作系统", "中低", "25-40%", "统信软件+鸿蒙生态", "60-80"],
    ["B8", "华胜天成", "600410", "华为算力概念", "低", "30-60%", "纯概念，实际收入占比极低", "100-200"],
    ["B9", "四川长虹", "600839", "华为鲲鹏概念", "低", "20-40%", "华鲲振宇关联，概念强但业绩弱", "50-70"],
]

top20_html = """
<h3 class="text-xl font-bold mb-4 text-white">华为产业链TOP20标的排序</h3>

<p class="text-gray-200 mb-4 text-sm">
按「产业地位 + 业绩弹性 + 华为收入占比 + 估值合理性」综合排序。S级=核心配置，A级=重点关注，B级=弹性博弈。
</p>

<div class="overflow-x-auto">
    <table class="w-full text-sm">
        <thead>
            <tr class="text-gray-400 border-b border-gray-700">
                <th class="py-2 px-2 text-left">评级</th>
                <th class="py-2 px-2 text-left">标的</th>
                <th class="py-2 px-2 text-left">代码</th>
                <th class="py-2 px-2 text-left">核心逻辑</th>
                <th class="py-2 px-2 text-left">华为收入确定性</th>
                <th class="py-2 px-2 text-left">业绩弹性</th>
                <th class="py-2 px-2 text-left">估值PE(26E)</th>
            </tr>
        </thead>
        <tbody class="text-gray-300">
"""

for row in top20_data:
    tier = row[0]
    tier_color = "text-purple-400" if tier.startswith("S") else ("text-blue-400" if tier.startswith("A") else "text-gray-400")
    top20_html += f"""            <tr class="border-b border-gray-800 hover:bg-white/5">
                <td class="py-2 px-2 font-bold {tier_color}">{row[0]}</td>
                <td class="py-2 px-2 font-bold text-white">{row[1]}</td>
                <td class="py-2 px-2 text-gray-400">{row[2]}</td>
                <td class="py-2 px-2">{row[3]}</td>
                <td class="py-2 px-2">{row[4]}</td>
                <td class="py-2 px-2">{row[5]}</td>
                <td class="py-2 px-2">{row[7]}</td>
            </tr>
"""

top20_html += """
        </tbody>
    </table>
</div>

<div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30 mt-4">
    <h4 class="font-bold text-green-300 mb-2">🎯 核心配置建议（3+3+3组合）</h4>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-sm">
        <div class="bg-purple-500/10 rounded-lg p-3">
            <p class="font-bold text-purple-300 mb-1">S级底仓（各10-15%）</p>
            <p class="text-gray-300">1. 神州数码（昇腾服务器）<br>2. 长电科技（先进封装）<br>3. 雅克科技（HBM材料）</p>
        </div>
        <div class="bg-blue-500/10 rounded-lg p-3">
            <p class="font-bold text-blue-300 mb-1">A级弹性（各5-10%）</p>
            <p class="text-gray-300">1. 华海诚科（塑封料）<br>2. 华丰科技（连接器）<br>3. 英维克（液冷）</p>
        </div>
        <div class="bg-gray-500/10 rounded-lg p-3">
            <p class="font-bold text-gray-300 mb-1">B级博弈（各3-5%）</p>
            <p class="text-gray-300">1. 拓维信息（昇腾生态）<br>2. 光库科技（光交换）<br>3. 润和软件（鸿蒙）</p>
        </div>
    </div>
    <p class="text-xs text-gray-400 mt-3">
    ⚠️ 以上为产业链研究结论，不是买卖建议。当前板块整体估值偏高，建议回调后分批建仓，
    不要追高。总仓位建议控制在总资金的30-50%以内。
    </p>
</div>
"""
gen.add_analysis_section("🏆 TOP20标的排序", top20_html, icon="rocket")

# ===== 6. 持仓股诊断 =====
holding_analysis = """
<h3 class="text-xl font-bold mb-4 text-white">7只持仓股的华为链关联度诊断</h3>

<div class="overflow-x-auto">
    <table class="w-full text-sm">
        <thead>
            <tr class="text-gray-400 border-b border-gray-700">
                <th class="py-2 px-2 text-left">持仓股</th>
                <th class="py-2 px-2 text-left">华为链关联度</th>
                <th class="py-2 px-2 text-left">受益环节</th>
                <th class="py-2 px-2 text-left">弹性评级</th>
                <th class="py-2 px-2 text-left">当前操作建议</th>
            </tr>
        </thead>
        <tbody class="text-gray-300">
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">雅克科技</td>
                <td class="py-2 px-2 text-green-400 font-bold">★★★★★ 直接受益</td>
                <td class="py-2 px-2">HBM前驱体（华为HBM+长鑫HBM双受益）</td>
                <td class="py-2 px-2 text-green-400">S级（高弹性）</td>
                <td class="py-2 px-2">底仓持有，84元合理，反弹95减机动仓</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">长电科技</td>
                <td class="py-2 px-2 text-green-400 font-bold">★★★★☆ 直接受益</td>
                <td class="py-2 px-2">先进封测（华为HBM/Chiplet封装）</td>
                <td class="py-2 px-2 text-green-400">S级（高确定性）</td>
                <td class="py-2 px-2">底仓持有，56元估值合理</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">华海诚科</td>
                <td class="py-2 px-2 text-green-400 font-bold">★★★★☆ 直接受益</td>
                <td class="py-2 px-2">HBM塑封料（GMC颗粒料国产唯一）</td>
                <td class="py-2 px-2 text-green-400">A级（高弹性）</td>
                <td class="py-2 px-2">90元附近有支撑，小仓位博反弹</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">英维克</td>
                <td class="py-2 px-2 text-blue-400 font-bold">★★★☆☆ 间接受益</td>
                <td class="py-2 px-2">液冷散热（智算中心液冷需求）</td>
                <td class="py-2 px-2 text-blue-400">A级（中等弹性）</td>
                <td class="py-2 px-2">破位明显，反弹减仓</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">铜冠铜箔</td>
                <td class="py-2 px-2 text-yellow-400 font-bold">★★☆☆☆ 间接偏后</td>
                <td class="py-2 px-2">PCB铜箔（AI服务器PCB上游）</td>
                <td class="py-2 px-2 text-yellow-400">B级（低弹性）</td>
                <td class="py-2 px-2">接近前低，等企稳再加</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">风华高科</td>
                <td class="py-2 px-2 text-gray-400 font-bold">★☆☆☆☆ 关联度低</td>
                <td class="py-2 px-2">MLCC（被动元件，非华为链核心）</td>
                <td class="py-2 px-2 text-gray-400">C级（无直接弹性）</td>
                <td class="py-2 px-2">MLCC独立逻辑，30元附近可加</td>
            </tr>
            <tr class="border-b border-gray-800">
                <td class="py-2 px-2 font-bold text-white">*ST建艺</td>
                <td class="py-2 px-2 text-gray-400 font-bold">☆☆☆☆☆ 无关</td>
                <td class="py-2 px-2">建筑装饰（珠海国资，ST保壳博弈）</td>
                <td class="py-2 px-2 text-gray-400">—（纯独立逻辑）</td>
                <td class="py-2 px-2">小仓位持有，6元止损，8.5元减仓</td>
            </tr>
        </tbody>
    </table>
</div>

<div class="bg-blue-500/10 backdrop-blur rounded-xl p-4 border border-blue-500/30 mt-4">
    <h4 class="font-bold text-blue-300 mb-2">💡 持仓结构优化建议</h4>
    <p class="text-sm text-gray-300 leading-relaxed">
    你7只持仓里，有<strong>4只（雅克/长电/华海/英维克）直接受益于华为算力+HBM国产替代</strong>，
    1只（铜冠铜箔）间接受益，2只（风华/ST建艺）是独立逻辑。
    </p>
    <p class="text-sm text-gray-300 mt-2">
    <strong>结构上是合理的</strong>——华为算力是今年最强主线之一，你已经在核心环节有布局了。
    但要注意：①<strong>不要因为华为链涨就加仓</strong>，越涨估值越贵；
    ②<strong>优先保证上游核心环节的仓位</strong>（雅克/长电/华海），
    下游服务器和软件的弹性虽大但确定性低；
    ③<strong>铜冠和风华作为组合的"非科技配置"</strong>，可以分散单一主线风险。
    </p>
</div>
"""
gen.add_analysis_section("💼 7只持仓股华为链诊断", holding_analysis, icon="chart")

# ===== 7. 最新催化与时间线 =====
timeline_items = [
    {"date": "2026-03", "title": "正方集团豁免14亿债务+捐赠4亿现金", "type": "bull"},
    {"date": "2026-04", "title": "2025年报净资产转正，申请摘帽", "type": "bull"},
    {"date": "2026-06", "title": "庭外重组获得受理，确定重组协调人", "type": "bull"},
    {"date": "2026-08", "title": "公开招募重整投资人", "type": "bull"},
    {"date": "2026-09", "title": "8家意向投资人报名，缴纳1.2亿保证金", "type": "bull"},
    {"date": "2026-11-26", "title": "庭外重组第一次债权人会议，投资方案高票通过", "type": "bull"},
    {"date": "2026-12-04", "title": "中标1.51亿珠海政府停车场项目", "type": "bull"},
    {"date": "2026-12-07", "title": "庭外重组+订单催化，股价涨停", "type": "bull"},
]

catalysts_html = """
<h3 class="text-xl font-bold mb-4 text-white">近期关键催化事件</h3>
<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-green-500/30">
        <h4 class="font-bold text-green-300 mb-3">🔥 近期催化剂（已发生）</h4>
        <ul class="text-sm text-gray-300 list-disc pl-5 space-y-2">
            <li><strong>12/5 长鑫HBM3e量产</strong>：摩根士丹利确认11月启动量产，初期良率40%</li>
            <li><strong>12/4 DeepSeek开源昇腾推理</strong>：DeepInfer生产级代码开源，昇腾生态里程碑</li>
            <li><strong>12/3 MiniMax M4适配昇腾</strong>：国产模型+国产芯片再添样本</li>
            <li><strong>12/2 摩尔线程2万卡交付</strong>：国产GPU万卡级集群首次落地</li>
            <li><strong>11/27 史诗级暴涨</strong>：国常会平准基金信号，科技板块全面爆发</li>
            <li><strong>11/26 华为HBM论文</strong>：ISSCC 2027披露5层W2W混合键合HBM方案</li>
            <li><strong>11/25 广东算力十五五规划</strong>：优先采购国产算力芯片</li>
        </ul>
    </div>
    <div class="bg-white/5 backdrop-blur rounded-xl p-4 border border-amber-500/30">
        <h4 class="font-bold text-amber-300 mb-3">⏭️ 未来催化剂（待验证）</h4>
        <ul class="text-sm text-gray-300 list-disc pl-5 space-y-2">
            <li><strong>2027/02 ISSCC 2027</strong>：华为HBM论文正式发布，技术细节披露</li>
            <li><strong>2027/Q1</strong>：长鑫HBM3e良率爬坡至50%+，产能释放</li>
            <li><strong>2027/Q1</strong>：Atlas 960超节点规模商用落地</li>
            <li><strong>2026/12</strong>：DeepSeek 16万张昇腾卡订单传闻验证</li>
            <li><strong>2026/12</strong>：中央经济工作会议，国产算力政策</li>
            <li><strong>2027年初</strong>：纯血鸿蒙正式发布</li>
            <li><strong>持续</strong>：BIS出口管制加码（反向催化国产替代）</li>
        </ul>
    </div>
</div>
"""
gen.add_analysis_section("⚡ 催化事件与时间线", catalysts_html, icon="rocket")

# ===== 8. 风险提示 =====
gen.add_risk_section([
    "**技术代差风险**：国产AI芯片、HBM与国际领先水平仍有1-2代差距，性能和良率爬坡可能不及预期",
    "**出口管制升级风险**：美国可能进一步收紧设备、材料、EDA管制，影响国产替代进度",
    "**估值过高风险**：纯概念股PE普遍100倍+，业绩无法支撑估值，回调风险大",
    "**订单兑现不及预期**：国产替代从验证到批量下单需要时间，业绩释放可能滞后于预期",
    "**情绪波动风险**：华为概念股暴涨暴跌，追高容易被套，需要严格的买卖纪律",
    "**概念股鱼龙混杂**：很多标的只是沾边概念，实际收入占比极低，注意甄别",
    "**行业竞争风险**：寒武纪、海光、壁仞、摩尔线程等国产GPU厂商竞争激烈",
    "**美国大选风险**：政策走向不确定性可能影响中美科技博弈节奏",
    "**流动性风险**：科技板块资金进出频繁，缩量时调整幅度可能很大",
])

# ===== 9. 结论 =====
gen.add_conclusion(
    conclusion=(
        "华为产业链是2026-2027年A股最确定的产业主线之一，但不是所有华为概念股都值得买。\n\n"
        "核心结论：\n"
        "1. **主线优先级**：算力（昇腾）＞存储/HBM＞汽车智选＞通信＞终端/鸿蒙\n"
        "2. **环节优先级**：上游核心材料/设备＞中游封测/连接器＞下游服务器/软件\n"
        "3. **选股原则**：有实际订单＞纯概念，低估值＞高估值，技术壁垒高＞壁垒低\n"
        "4. **TOP3核心标的**：神州数码（昇腾服务器龙一）、长电科技（先进封装龙一）、雅克科技（HBM材料龙一）\n"
        "5. **操作策略**：回调分批建仓，不追高，总仓位30-50%，设置好止损\n\n"
        "你现有的持仓（雅克/长电/华海/英维克）已经覆盖了华为链最核心的几个环节，"
        "结构是合理的。当前位置不需要追涨加仓，等回调到支撑位再加更稳妥。"
        "记住：再好的赛道，买贵了也是错的。"
    ),
    rating="强烈看好（但当前估值偏高，建议回调后分批建仓）"
)

# 保存并发布
result = gen.publish(
    title="华为产业链深度全景：国产替代从「能用」到「好用」，谁是真正的受益龙头？",
    report_type="industry_chain",
    filename="20261208_华为产业链深度全景_国产替代TOP20标的排序.html",
    excerpt="华为产业链五大主线全景拆解：算力/存储/汽车/终端/通信，三层价值排序（S/A/B级），TOP20标的详细评级与估值，7只持仓股华为链关联度诊断，最新催化事件梳理。2026年12月最新版。",
    auto_deploy=True
)

print("发布结果：", result)
