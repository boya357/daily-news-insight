# -*- coding: utf-8 -*-
"""
存储芯片上涨深度分析报告
"""
import sys
sys.path.insert(0, '/root/daily-news-insight/v3')
from generators.deep_dive import DeepDiveGenerator
from components.data import StatCard, CompareTable

gen = DeepDiveGenerator(
    title="存储芯片暴涨深度拆解：三星DRAM涨20%+美银看至2030，这波是反弹还是反转？",
    subtitle="四大催化×多空分歧×细分赛道分化×持仓操作策略｜2026年12月8日"
)

# ===== 1. 核心观点 =====
gen.add_summary(
    core_view=(
        "今日存储板块全线爆发，科创50+2.84%，半导体主力净流入超102亿居首，华海诚科20cm涨停。"
        "核心判断：①这是「产业催化+技术超跌反弹+国产替代」三重共振，不是单纯情绪炒作；"
        "②内部结构严重分化：HBM>DRAM设计>NAND>模组，有业绩有技术壁垒的弹性最大；"
        "③中期逻辑没变，但短期涨速过快需要消化，操作上「底仓持有+机动仓逢高减+回踩再加」；"
        "④持仓重点：华海诚科（HBM塑封料弹性最大）> 雅克科技（HBM前驱体）> 长电科技（先进封装）> 风华高科（MLCC间接受益）。"
    ),
    bull_points=[
        "三星DRAM Q4合约价实际涨幅约20%，远超之前市场预期的9.2%，涨价趋势加速确认",
        "HBM基板同步涨15%，产业链成本传导顺畅，上游材料全链条受益",
        "美银最新研报：HBM景气周期延续至2030年，三大厂2027年长约已签满",
        "长鑫HBM3e量产落地，良率40%超预期，国产HBM替代逻辑提前兑现",
        "国产AI算力爆发：摩尔线程2万卡交付、DeepSeek 16万卡传闻，拉动存储需求预期",
        "技术面：存储板块前期回调30-40%，处于超跌区间，反弹动能充足",
        "资金面：半导体今日主力净流入超102亿，机构回补仓位明显",
        "伯恩斯坦看多中国AI资本开支：2025年810亿→2030年5470亿美元，CAGR 46%",
        "存储周期向上趋势明确：DRAM涨价进入第二波，NAND虽有松动但HBM独立景气"
    ],
    bear_points=[
        "伯恩斯坦警告：NAND景气6个月见顶，DRAM 12个月见顶，周期顶部或已不远",
        "NAND 11月合约价转跌（-4~-8%），消费电子需求疲软拖累通用存储",
        "短期涨幅过大：华海诚科单日+12.98%，获利盘兑现压力大",
        "长鑫HBM3e 40%良率还不够（商用需60%+），产能爬坡和业绩兑现滞后",
        "全球经济放缓风险：PC/手机/服务器需求若不及预期，存储涨价难以持续",
        "美国出口管制升级风险：HBM设备、材料可能被进一步限制",
        "国产替代进度不及预期：从验证到量产到上量需要时间",
        "板块轮动风险：当前市场热点切换快，资金可能从存储流向其他板块"
    ]
)

# ===== 2. 关键数据 =====
gen.add_stat_cards([
    StatCard(title="科创50涨幅", value="+2.84%", subtitle="今日收盘", trend_up=True, variant="blue"),
    StatCard(title="半导体净流入", value="102亿+", subtitle="主力资金", trend_up=True, variant="purple"),
    StatCard(title="DRAM Q4涨幅", value="~20%", subtitle="三星实际成交价", trend_up=True, variant="green"),
    StatCard(title="HBM基板涨幅", value="+15%", subtitle="同步上涨", trend_up=True, variant="amber"),
])

# ===== 3. 四大催化 =====
gen.add_analysis_section(
    title="🔥 今日四大催化全解析",
    icon="flame",
    content="""
<div class="space-y-4">
    <div class="bg-gradient-to-r from-red-500/10 to-orange-500/10 rounded-xl p-5 border border-red-500/20">
        <h4 class="font-bold text-lg mb-2 flex items-center">
            <span class="mr-2">催化一</span>三星DRAM涨价超预期：从9%到20%的跳升
        </h4>
        <p class="text-gray-300 leading-relaxed mb-3">
            此前市场普遍预期Q4 DRAM合约价涨幅约9.2%，但最新产业链消息显示，
            三星实际成交价涨幅已达约20%，远超预期。这意味着涨价不是温和复苏，而是加速向上。
        </p>
        <p class="text-gray-300 leading-relaxed">
            <strong>核心原因</strong>：AI服务器需求拉动+三大厂减产+库存去化完成三重共振。
            特别值得注意的是，HBM需求挤占了传统DRAM产能，进一步加剧供需紧张。
        </p>
    </div>
    
    <div class="bg-gradient-to-r from-purple-500/10 to-pink-500/10 rounded-xl p-5 border border-purple-500/20">
        <h4 class="font-bold text-lg mb-2 flex items-center">
            <span class="mr-2">催化二</span>美银研报：HBM景气周期看至2030年
        </h4>
        <p class="text-gray-300 leading-relaxed mb-3">
            美银最新发布的存储行业深度报告指出，HBM的景气周期将远超传统存储，
            预计延续至2030年。三大厂（三星/海力士/美光）2027年的长约已经签满，
            下游客户（英伟达/AMD/谷歌等）为了保产能愿意锁定长期订单。
        </p>
        <p class="text-gray-300 leading-relaxed">
            <strong>对A股的映射</strong>：HBM材料、封装、设备等上游环节的确定性最高，
            雅克科技（前驱体）、华海诚科（塑封料）、长电科技（先进封装）直接受益。
        </p>
    </div>
    
    <div class="bg-gradient-to-r from-blue-500/10 to-cyan-500/10 rounded-xl p-5 border border-blue-500/20">
        <h4 class="font-bold text-lg mb-2 flex items-center">
            <span class="mr-2">催化三</span>技术超跌反弹：跌多了自然要弹
        </h4>
        <p class="text-gray-300 leading-relaxed mb-3">
            存储板块自11月高点以来普遍回调30-40%，华海诚科从150跌到80多，
            雅克科技从130跌到80多，技术上严重超卖。KDJ、RSI等指标均处于低位，
            存在强烈的技术性反弹需求。
        </p>
        <p class="text-gray-300 leading-relaxed">
            <strong>关键观察</strong>：今天的放量上涨是反弹的起点还是反转的确认，
            关键看后续2-3天能否持续放量站稳关键压力位。德明利181.67元是重要观察点。
        </p>
    </div>
    
    <div class="bg-gradient-to-r from-green-500/10 to-emerald-500/10 rounded-xl p-5 border border-green-500/20">
        <h4 class="font-bold text-lg mb-2 flex items-center">
            <span class="mr-2">催化四</span>国产替代加速：长鑫HBM+摩尔线程+DeepSeek
        </h4>
        <p class="text-gray-300 leading-relaxed mb-3">
            近期国产算力链密集催化：长鑫HBM3e量产良率40%超预期、摩尔线程2万卡全功能GPU交付、
            DeepSeek被传要部署16万张华为算力卡。国产AI算力的加速建设必然拉动国产存储需求。
        </p>
        <p class="text-gray-300 leading-relaxed">
            <strong>逻辑链条</strong>：国产AI芯片→国产服务器→国产存储（HBM/DDR5）→
            国产材料/封装/设备。整条链路的国产化率提升是中期大趋势。
        </p>
    </div>
</div>
"""
)

# ===== 4. 多空分歧 =====
gen.add_competitive_analysis(
    headers=["维度", "美银（看多）", "伯恩斯坦（谨慎）"],
    rows=[
        ["HBM周期", "景气延至2030年，长约签满", "未单独讨论HBM，重点看通用存储"],
        ["DRAM周期", "涨价加速，Q4约20%", "12个月内见顶，周期后段"],
        ["NAND周期", "结构性紧张（企业级）", "6个月内见顶，已开始转跌"],
        ["核心逻辑", "AI拉动结构性需求，HBM独立景气", "传统消费电子疲软，周期顶部临近"],
        ["对A股影响", "HBM材料/封装持续受益", "警惕周期股高位回落"],
        ["可信度", "产业链验证充分，数据详实", "周期判断偏宏观，时点争议大"],
    ],
    highlight_rows=[0, 2]
)

# ===== 5. 我的判断 =====
gen.add_analysis_section(
    title="💡 我的判断：周期没坏，但分化加剧",
    icon="lightbulb",
    content="""
<div class="space-y-4">
    <div class="bg-blue-500/10 rounded-xl p-5 border border-blue-500/20">
        <p class="text-lg font-semibold mb-3">一句话结论：DRAM没坏，NAND已松，HBM最硬</p>
        <div class="space-y-2 text-gray-300">
            <p>① <strong>DRAM</strong>：涨价趋势确认，AI服务器拉动+减产支撑，景气至少持续到2027H1，
            但涨幅最大的阶段可能已过去（从跌→涨的第一波最猛）</p>
            <p>② <strong>NAND</strong>：消费电子疲软+部分厂商扩产，11月合约价已转跌，
            企业级相对坚挺但整体偏弱，短期承压</p>
            <p>③ <strong>HBM</strong>：独立景气周期，供需缺口持续扩大，
            2027年前看不到产能过剩，是存储里确定性最高的细分赛道</p>
            <p>④ <strong>国产替代</strong>：长鑫/长江存储加速追赶，材料和设备的国产化率提升空间最大</p>
        </div>
    </div>
    
    <div class="bg-amber-500/10 rounded-xl p-5 border border-amber-500/20">
        <p class="font-semibold mb-2">⚠️ 需要警惕的三个风险点</p>
        <ul class="space-y-1 text-gray-300 text-sm">
            <li>• 短期涨太快：今天半导体净流入102亿，属于集中建仓，后面可能有获利回吐</li>
            <li>• 12月效应：年末机构排名战，资金可能从高位股流向低位补涨股</li>
            <li>• 美国管制：HBM设备和材料的出口管制如果升级，会对情绪有冲击</li>
        </ul>
    </div>
</div>
"""
)

# ===== 6. 产业链受益排序 =====
gen.add_analysis_section(
    title="🏭 产业链受益程度排序与标的筛选",
    icon="factory",
    content="""
<div class="space-y-4">
    <p class="text-gray-300">按受益确定性和弹性从高到低排序，分为四个层级：</p>
    
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="bg-gradient-to-br from-purple-500/20 to-pink-500/20 rounded-xl p-5 border border-purple-500/30">
            <div class="text-2xl mb-2">🏆 S级：HBM核心环节</div>
            <div class="text-sm text-gray-300 space-y-2">
                <p><strong>逻辑</strong>：供需缺口最大，技术壁垒最高，涨价传导最顺畅</p>
                <p><strong>标的</strong>：</p>
                <ul class="ml-4 space-y-1">
                    <li>• 雅克科技 — HBM前驱体国产龙头，最直接受益</li>
                    <li>• 华海诚科 — HBM塑封料/颗粒料，弹性最大</li>
                    <li>• 长电科技 — 先进封装与CoWoS封测龙头</li>
                    <li>• 通富微电 — AMD核心封测伙伴，HBM封装技术领先</li>
                </ul>
            </div>
        </div>
        
        <div class="bg-gradient-to-br from-blue-500/20 to-cyan-500/20 rounded-xl p-5 border border-blue-500/30">
            <div class="text-2xl mb-2">🥇 A级：DRAM设计与利基存储</div>
            <div class="text-sm text-gray-300 space-y-2">
                <p><strong>逻辑</strong>：涨价直接受益，但国产份额低，弹性取决于替代进度</p>
                <p><strong>标的</strong>：</p>
                <ul class="ml-4 space-y-1">
                    <li>• 兆易创新 — NOR Flash龙头+DRAM自研</li>
                    <li>• 北京君正 — 车规SRAM/DRAM龙头</li>
                    <li>• 德明利 — 存储模组+主控，弹性标的</li>
                    <li>• 江波龙 — 企业级存储模组</li>
                </ul>
            </div>
        </div>
        
        <div class="bg-gradient-to-br from-green-500/20 to-emerald-500/20 rounded-xl p-5 border border-green-500/30">
            <div class="text-2xl mb-2">🥈 B级：NAND与模组</div>
            <div class="text-sm text-gray-300 space-y-2">
                <p><strong>逻辑</strong>：NAND价格转跌，景气度弱于DRAM，偏防守</p>
                <p><strong>标的</strong>：</p>
                <ul class="ml-4 space-y-1">
                    <li>• 长江存储产业链（未上市，关注配套）</li>
                    <li>• 佰维存储 — 嵌入式存储+模组</li>
                    <li>• 朗科科技 — 存储模组老牌厂商</li>
                </ul>
            </div>
        </div>
        
        <div class="bg-gradient-to-br from-gray-500/20 to-slate-500/20 rounded-xl p-5 border border-gray-500/30">
            <div class="text-2xl mb-2">🥉 C级：设备与测试</div>
            <div class="text-sm text-gray-300 space-y-2">
                <p><strong>逻辑</strong>：间接受益于扩产，但周期滞后，国产替代空间大</p>
                <p><strong>标的</strong>：</p>
                <ul class="ml-4 space-y-1">
                    <li>• 北方华创 — 半导体设备平台型龙头</li>
                    <li>• 中微公司 — 刻蚀设备龙头</li>
                    <li>• 华峰测控 — 存储测试机龙头</li>
                    <li>• 长川科技 — 测试设备国产替代</li>
                </ul>
            </div>
        </div>
    </div>
</div>
"""
)

# ===== 7. 持仓操作策略 =====
gen.add_analysis_section(
    title="💰 7只持仓股存储链关联度诊断与操作策略",
    icon="trending-up",
    content="""
<table class="w-full text-sm">
    <thead>
        <tr class="border-b border-white/10">
            <th class="text-left py-3 px-2">股票</th>
            <th class="text-center py-3 px-2">今日涨跌</th>
            <th class="text-center py-3 px-2">存储关联度</th>
            <th class="text-center py-3 px-2">受益环节</th>
            <th class="text-center py-3 px-2">操作策略</th>
        </tr>
    </thead>
    <tbody>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">华海诚科</td>
            <td class="text-center py-3 px-2 text-green-400">+12.98% 🔥</td>
            <td class="text-center py-3 px-2"><span class="bg-purple-500/20 text-purple-300 px-2 py-1 rounded text-xs">S级</span></td>
            <td class="text-center py-3 px-2">HBM塑封料</td>
            <td class="py-3 px-2 text-amber-300">冲高110元减1/3机动仓</td>
        </tr>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">雅克科技</td>
            <td class="text-center py-3 px-2 text-green-400">+4.33%</td>
            <td class="text-center py-3 px-2"><span class="bg-purple-500/20 text-purple-300 px-2 py-1 rounded text-xs">S级</span></td>
            <td class="text-center py-3 px-2">HBM前驱体</td>
            <td class="py-3 px-2 text-green-300">底仓持有，95元减机动仓</td>
        </tr>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">长电科技</td>
            <td class="text-center py-3 px-2 text-green-400">+1.41%</td>
            <td class="text-center py-3 px-2"><span class="bg-blue-500/20 text-blue-300 px-2 py-1 rounded text-xs">A级</span></td>
            <td class="text-center py-3 px-2">先进封测</td>
            <td class="py-3 px-2 text-green-300">底仓持有，65元减机动仓</td>
        </tr>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">铜冠铜箔</td>
            <td class="text-center py-3 px-2 text-green-400">+2.92%</td>
            <td class="text-center py-3 px-2"><span class="bg-gray-500/20 text-gray-300 px-2 py-1 rounded text-xs">C级</span></td>
            <td class="text-center py-3 px-2">PCB铜箔（间接受益）</td>
            <td class="py-3 px-2 text-amber-300">反弹减仓，75元附近减机动仓</td>
        </tr>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">风华高科</td>
            <td class="text-center py-3 px-2 text-green-400">+3.21%</td>
            <td class="text-center py-3 px-2"><span class="bg-gray-500/20 text-gray-300 px-2 py-1 rounded text-xs">C级</span></td>
            <td class="text-center py-3 px-2">MLCC（被动元件周期）</td>
            <td class="py-3 px-2 text-green-300">持有，35元减机动仓</td>
        </tr>
        <tr class="border-b border-white/5">
            <td class="py-3 px-2 font-semibold">英维克</td>
            <td class="text-center py-3 px-2 text-green-400">+2.03%</td>
            <td class="text-center py-3 px-2"><span class="bg-gray-500/20 text-gray-300 px-2 py-1 rounded text-xs">C级</span></td>
            <td class="text-center py-3 px-2">液冷（算力配套）</td>
            <td class="py-3 px-2 text-amber-300">反弹减仓，42元减机动仓</td>
        </tr>
        <tr>
            <td class="py-3 px-2 font-semibold">*ST建艺</td>
            <td class="text-center py-3 px-2 text-red-400">-3.53%</td>
            <td class="text-center py-3 px-2"><span class="bg-gray-500/20 text-gray-300 px-2 py-1 rounded text-xs">无</span></td>
            <td class="text-center py-3 px-2">ST保壳（独立逻辑）</td>
            <td class="py-3 px-2 text-red-300">反弹减仓，控制仓位</td>
        </tr>
    </tbody>
</table>
"""
)

# ===== 8. 未来走势预判 =====
gen.add_timeline([
    {
        "date": "短期（1-3天）",
        "title": "冲高震荡，分化加剧",
        "content": "获利盘兑现+板块轮动，龙头可能连板但跟风股分化，重点看量能能否持续"
    },
    {
        "date": "中期（1-2周）",
        "title": "回踩确认，再上台阶",
        "content": "回踩关键支撑位后企稳，若产业催化持续（如长鑫官方确认HBM量产），可能开启第二波"
    },
    {
        "date": "长期（1-3个月）",
        "title": "业绩验证，分化为王",
        "content": "2026年报和2027Q1业绩披露期，有业绩的继续涨，纯概念的会回落"
    },
])

# ===== 9. 风险提示 =====
gen.add_risk_section([
    "周期见顶风险：伯恩斯坦认为DRAM 12个月内见顶，若需求不及预期可能提前",
    "短期回调风险：今日大涨后获利盘丰厚，2-3天内可能出现技术性回调",
    "美国出口管制风险：HBM设备、材料、EDA可能被进一步限制",
    "国产替代进度不及预期：长鑫HBM3e良率爬坡、产能释放可能慢于预期",
    "市场整体风险：若大盘继续走弱，存储板块难以独善其身",
    "业绩兑现风险：很多公司收入中HBM占比还很低，股价涨幅可能超前于业绩"
])

# ===== 10. 投资结论 =====
gen.add_conclusion(
    rating="推荐",
    conclusion=(
        "存储板块今日大涨是「产业催化+技术反弹+国产替代」三重共振，不是单纯情绪炒作。"
        "HBM是确定性最高的细分赛道，DRAM涨价趋势确认，NAND相对偏弱。"
        "操作策略：底仓持有不动，机动仓逢高减仓（华海诚科110/雅克95/长电65），"
        "等回踩支撑位后再加回来。不要追高，保持纪律，宁可错过也别做错。"
        "重点跟踪：德明利能否站上181.67元（存储情绪风向标）、长鑫HBM官方消息、美光/海力士财报指引。"
    )
)

# ===== 发布 =====
result = gen.publish(
    title="存储芯片暴涨深度拆解：三星DRAM涨20%+美银看至2030，这波是反弹还是反转？",
    report_type="industry_chain",
    filename="20261208_存储芯片暴涨深度拆解_HBM景气看至2030年.html",
    excerpt="四大催化全解析（三星DRAM涨20%/美银看至2030/技术反弹/国产替代）、多空分歧（美银vs伯恩斯坦）、产业链S/A/B/C四级标的排序、7只持仓股操作策略。核心结论：HBM最硬、DRAM没坏、NAND已松，底仓持有+机动仓逢高减。",
    auto_deploy=True
)

print("=== 报告发布完成 ===")
print(f"文件路径: {result.get('filepath', 'N/A')}")
print(f"在线地址: {result.get('url', 'N/A')}")
