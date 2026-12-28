#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-28 盘中快报生成脚本（空仓兼容层 / V3.0）。"""

import sys
from pathlib import Path

ROOT = Path("/root/daily-news-insight")
sys.path.insert(0, str(ROOT))

from v4.empty_account import AccountAwareIntradayGenerator
from components.data import MetricsRow
from components.layout import Section

DATE_CN = "2026年12月28日"
OUT = ROOT / "docs" / "intraday" / "20261228_盘中快报.html"

gen = AccountAwareIntradayGenerator(
    DATE_CN,
    subtitle="2026年12月28日 · 午盘速递｜指数12:05、板块约12:10、消息截至12:30",
)

# 1. 午盘焦点
gen.add_focus_point(
    """
    <span style="color:rgba(255,255,255,.90)">
    <strong>缩量分化、个股普跌，算力硬件率先修复，但尚不能确认趋势反转。</strong>
    截至午间收盘，上证指数跌0.10%报3554.36点，深证成指跌0.17%报10292.25点，
    创业板指涨0.48%报2199.78点，科创50跌0.55%报1227.82点，北证50涨1.03%。
    沪深两市成交7666.72亿元，较上一交易日同期缩量98.60亿元；全市场2266只上涨、3137只下跌。
    光纤、PCB、覆铜板、电子布与玻纤领涨，贵金属、养殖、CRO、教育等走弱。
    硬件链今日回流与近5日资金净流出并存，午后重点看前排封板质量、扩散范围及下跌家数能否收敛。
    </span>
    """
)

# 2. 指数概览
gen.add_market_overview(
    [
        {"name": "上证指数", "value": "3554.36", "change": "-0.10%", "up": False, "icon": "trending_down"},
        {"name": "深证成指", "value": "10292.25", "change": "-0.17%", "up": False, "icon": "trending_down"},
        {"name": "创业板指", "value": "2199.78", "change": "+0.48%", "up": True, "icon": "trending_up"},
        {"name": "科创50", "value": "1227.82", "change": "-0.55%", "up": False, "icon": "trending_down"},
    ],
    market_status="震荡分化",
)

# 3. 市场广度与资金
metrics = MetricsRow(
    [
        ("上涨家数", "2,266"),
        ("下跌家数", "3,137"),
        ("涨停（全市场）", "45"),
        ("跌停（全市场）", "38"),
    ]
).render()
metrics = metrics.replace(
    "border-right: 1px solid #f3f4f6;",
    "border-right: 1px solid rgba(255,255,255,.08);",
)

breadth_html = (
    metrics
    + """
    <div style="margin-top:16px;font-size:13px;line-height:1.9;color:#cbd5e1;">
      <p style="margin:0 0 10px;">
        <strong style="color:#f1f5f9;">成交与广度：</strong>
        沪深两市半日成交 <strong style="color:#fbbf24;">7666.72亿元</strong>，较上一交易日同期减少98.60亿元。
        指数波动不大，但下跌家数超过3100家，呈现“权重与指数相对稳定、个股赚钱效应偏弱”的结构。
        北证50午间收涨1.03%至776.39点，相对主板更强。
      </p>
      <p style="margin:0 0 10px;">
        <strong style="color:#f1f5f9;">板块资金：</strong>
        腾讯自选股板块口径（约12:10，原始字段按万元换算）显示，通信设备、元件、电池今日主力净流入约
        <strong style="color:#34d399;">18.90亿元、10.96亿元、10.40亿元</strong>；
        但通信设备、元件近5日仍分别净流出约 <strong style="color:#f87171;">236.28亿元、165.73亿元</strong>。
        这组数据更符合“下跌后的资金回补/修复”，尚不足以证明中期资金趋势已经逆转。
      </p>
      <p style="margin:0 0 10px;">
        <strong style="color:#f1f5f9;">另一资金口径：</strong>
        财联社10:52盯盘数据显示，主力净流入5G、光通信、光纤光缆等方向，净流出人工智能、智能驾驶、算力工程等方向，
        其中人工智能板块净流出超22亿元。不同终端的板块划分、主动买卖与主力单口径不同，跨源数据不可直接相加。
      </p>
      <p style="margin:0;font-size:12px;color:#94a3b8;">
        广度与涨跌停采用界面新闻/智通财经转述的全市场午盘口径；21财经雷达的沪深两市口径为2055只上涨、3001只下跌、45只涨停、39只跌停，
        统计范围与跌停口径略有差异，本报告不混用。
      </p>
    </div>
    """
)
gen._components.append(Section(title="📊 市场广度与资金", content=breadth_html, icon="chart"))

# 4. 异动梯队与可核验事件
events_html = """
<div style="font-size:13px;line-height:1.95;color:#cbd5e1;">
  <p style="margin:0 0 12px;">
    <strong style="color:#f1f5f9;">短线梯队：</strong>
    财联社不含ST及未开板新股口径下，午间涨停41家、连板股4家；天融信3连板（9天5板），
    浙江东方、华宏科技、梅雁吉祥2连板。其不同午间稿件对封板率分别给出80.39%与67%，
    统计时点或口径未完全说明，因此本报告不采用单一封板率数值。
  </p>
  <p style="margin:0 0 12px;">
    <strong style="color:#f1f5f9;">龙虎榜：</strong>
    当日龙虎榜通常在收盘后由交易所披露，<strong>午间数据暂缺</strong>；盘后应以交易所正式榜单核对机构、游资与沪/深股通席位，
    不以盘中分时成交代替龙虎榜。
  </p>
  <p style="margin:0 0 12px;">
    <strong style="color:#f1f5f9;">① 工业企业利润（已核验，12月27日发布）：</strong>
    国家统计局数据显示，1—11月规模以上工业企业利润同比增长14.8%；
    计算机、通信和其他电子设备制造业利润同比增长1.0倍。财联社进一步援引分行业数据称，
    光纤制造、光缆制造利润分别增长6.6倍和1.7倍。该数据是累计行业利润口径，不等于单季增速，也不直接等同于相关上市公司利润。
    <a href="https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html" target="_blank" rel="noopener" style="color:#a5b4fc;">国家统计局原文</a>
  </p>
  <p style="margin:0 0 12px;">
    <strong style="color:#f1f5f9;">② 人工智能立法（已核验，12月28日）：</strong>
    《中华人民共和国人工智能法（草案）》提请十四届全国人大常委会第二十六次会议初次审议，共6章81条，
    涉及发展促进、分级分类治理、安全风险防治与法律责任。初次审议属于立法进程事件，不能直接折算为短期订单或业绩。
    <a href="http://www.xinhuanet.com/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html" target="_blank" rel="noopener" style="color:#a5b4fc;">新华社原文</a>
  </p>
  <p style="margin:0;">
    <strong style="color:#f1f5f9;">③ 核技术应用政策（文件为近日印发，并非今日新发）：</strong>
    据智通财经转述，国家原子能机构等十三部门印发《核技术应用产业发展指导意见》（国原发〔2026〕14号），
    提出到2030年产业发展质量效益显著跃升、基础供给稳定自主可控。文件今日再度成为核电/核聚变题材催化；
    其中“核技术应用”与可控核聚变工程订单并非同一概念，不宜把政策目标直接外推为所有相关公司的收入。
  </p>
</div>
"""
gen._components.append(Section(title="🧾 异动梯队与可核验事件", content=events_html, icon="shield"))

# 5. 热点解析
gen.add_hot_topics(
    [
        {
            "tag": "算力硬件",
            "title": "光纤、PCB、覆铜板、电子布与玻纤集体修复",
            "content": """
            概念板块中，覆铜板、电子布、光纤概念、光通信午间分别约涨3.82%、3.20%、3.13%、2.59%；
            行业板块中，玻璃玻纤、元件、通信设备分别约涨3.34%、2.38%、2.36%。
            长进光子20CM涨停，通鼎互联、永鼎股份、中京电子、宏和科技、山东玻纤等盘中涨停，
            中际旭创、新易盛、天孚通信等成交居前。
            <br><br>
            <strong>驱动与反证：</strong>
            国家统计局电子制造业利润高增、光纤光缆景气数据，叠加电子布/覆铜板涨价预期与AI高速互联需求，构成主要催化。
            但上述板块近5日、近20日仍普遍下跌：通信设备分别约-13.23%、-20.87%，元件约-12.82%、-22.07%，
            玻璃玻纤约-8.38%、-15.42%。同时，通信设备板块内部为52家上涨、86家下跌，并非行业内全面普涨。
            因此今日首先按“超跌+催化”的修复行情观察，
            只有前排封板稳定、跟风扩散且成交改善，才有进一步演化为持续主线的证据。
            涨价幅度与订单传闻需以公司公告、产业链报价继续核验。
            """,
            "hot": True,
        },
        {
            "tag": "核电/聚变",
            "title": "政策文件再发酵，可控核聚变分支活跃",
            "content": """
            兰石重装、海陆重工、立航科技、锡装股份等涨停，百利电气、应流股份等涨幅居前。
            直接消息是《核技术应用产业发展指导意见》再度传播，同时市场在交易聚变工程招中标与产业链工程化预期。
            <br><br>
            需区分核技术应用、核电设备与可控核聚变三条产业链：政策覆盖范围较广，
            具体公司是否获得订单、订单规模及确认收入节奏仍需公告验证。该方向偏事件驱动，午后重点观察涨停前排是否扩散，
            而不是把题材涨幅直接视为产业业绩兑现。
            """,
            "hot": True,
        },
        {
            "tag": "工业母机",
            "title": "海外并购消息催化，秦川机床3天2板",
            "content": """
            日发精机、秦川机床涨停，欧科亿、恒而达、沈阳机床等跟涨。
            据证券时报报道，德国联邦卡特尔局批准特斯拉收购德国精密机床制造商埃马克（EMAG）集团部分资产。
            这是海外产业并购事件，与A股公司尚无直接订单关系，更多影响机床板块的情绪与产业整合预期。
            秦川机床3天2板后的封板质量、板块是否出现新的首板，是判断持续性的盘面证据。
            """,
        },
        {
            "tag": "固态电池",
            "title": "产能治理与产业化预期共振，板块反复活跃",
            "content": """
            滨海能源、时代万恒、石大胜华等涨停，龙蟠科技盘中触板后午间涨幅收窄，曼恩斯特、尚水智能等跟涨。
            消息面上，全国工业和信息化工作会议提出综合整治无序非理性竞争、做好锂电池等产能调控；
            同时市场关注2027年上半年规模化全固态产线设备招标预期。
            政策有助于改善供给秩序预期，但产能调控细则、招标节奏与车规级交付仍需跟踪，不宜把研究机构预测当成已发生事实。
            """,
        },
        {
            "tag": "网安/量子",
            "title": "高标延续与个股兑现并存，分歧加大",
            "content": """
            天融信3连板、9天5板，麒麟信安盘中20CM涨停，神州信息一度大幅异动并获主力资金净买入居前；
            但启明星辰遭主力净卖出超3亿元，太极股份、荣联科技等跌停或走弱。
            人工智能法草案初次审议提供中长期制度关注点，但短线板块内部已出现明显分化。
            这里的个股仅作为情绪与资金结构的观察样本，不构成推荐；高标能否维持与亏钱效应是否扩散比单一题材标签更重要。
            """,
        },
        {
            "tag": "农业/种业",
            "title": "种业相对活跃，养殖反向走弱",
            "content": """
            万向德农涨停，登海种业、隆平高科、农发种业等跟涨；世界气象组织关于本轮厄尔尼诺接近预期峰值的判断，
            成为农产品供给预期的催化。与此同时，养殖方向明显调整，东瑞股份、巨星农牧、牧原股份等跌幅居前。
            种业与养殖的分化说明农业内部并非统一逻辑；天气预期尚未形成可量化的公司业绩，需警惕题材快速轮动。
            """,
        },
    ]
)

# 6. 走弱方向
gen.add_decline_sectors(
    [
        {
            "name": "贵金属",
            "change": "约-3.63%",
            "reason": "现货黄金亚市早盘一度失守3600美元/盎司、日内跌幅约1%，美元与全球债券收益率高位压制金价；山金国际、西部黄金、山东黄金等走弱。实际利率、美元及美联储政策预期仍是主要定价变量，短线波动可能继续放大。",
        },
        {
            "name": "养殖/猪肉/养鸡",
            "change": "猪肉约-1.94%",
            "reason": "东瑞股份、巨星农牧、牧原股份等明显下挫，养鸡方向同步走弱。公开盘面暂未发现可统一核验的新增行业利空，先按前期活跃后的轮动与兑现处理；猪价、出栏和成本数据需另行验证。",
        },
        {
            "name": "CRO/精准医疗",
            "change": "凯莱英跌停",
            "reason": "凯莱英A股早盘跌停，奥浦迈、博腾股份、昭衍新药、泰格医药等跟跌。截至午间未检索到可核验的单一公司公告利空，不对下跌原因作确定归因；同日创新药方向仍有活跃个股，医药内部呈现明显分化。",
        },
        {
            "name": "教育、传媒地产与部分软件",
            "change": "多股走弱",
            "reason": "中公教育跌停，教育、影视院线、房地产、证券IT、智能穿戴等方向跌幅居前。热点快速切换且增量资金不足时，前期题材与流动性较弱个股更容易出现集中兑现。",
        },
    ]
)

# 7. 风险提示
gen.add_risk_warning(
    [
        "半日成交继续缩量、下跌家数超过3100家，指数稳定并不代表个股风险已释放，午后仍需防止亏钱效应扩散",
        "算力硬件近5日与近20日仍有较大跌幅，今日资金回流与涨价/订单叙事尚需持续成交和公告验证，不能把单日反弹直接认定为趋势反转",
        "贵金属受美元、实际利率与海外货币政策影响较大；CRO等个别权重股盘中急跌且暂无可核验单一利空，不宜凭传闻补写原因",
        "盘中涨停、资金流与板块排名均为午间口径，封板率存在源间差异；当日龙虎榜、全天资金和最终涨跌停数据均待收盘后确认",
    ]
)

# 8. 总结与午后观察
gen.add_summary(
    """
    <p style="margin:0 0 12px;">
      <strong style="color:#f1f5f9;">上午的核心不是指数涨跌，而是“缩量分化中的硬件修复”。</strong>
      创业板指与北证50相对较强，沪指、科创50偏弱；AI硬件吸引回流，但网络安全、机器人等前期方向分歧，
      养殖、贵金属与部分医药走弱。热点仍在快速轮动，市场尚未形成广度与量能共振的全面转强信号。
    </p>
    <p style="margin:0 0 8px;"><strong style="color:#fbbf24;">午后三个验证点（仅作市场观察，不构成交易指令）：</strong></p>
    <ul style="margin:0 0 12px;padding-left:20px;color:#cbd5e1;">
      <li><strong>硬件主线的持续性：</strong>观察长进光子、通鼎互联、中京电子、宏和科技等前排能否维持强势，以及上涨是否由光纤向光模块、PCB、覆铜板等更多环节扩散；若前排批量开板、跟风回落，则仍按轮动脉冲看待。</li>
      <li><strong>市场广度能否修复：</strong>观察下跌家数是否由3100家附近收敛、跌停数量是否下降。只有指数与个股广度同步改善，赚钱效应才算真正修复。</li>
      <li><strong>量能与高标反馈：</strong>观察午后成交是否较上午同期放大，以及天融信等连板高标、工业母机/固态电池新热点能否形成正向反馈；若量能继续收缩，快速轮动格局难明显改变。</li>
    </ul>
    <p style="margin:0;color:#94a3b8;font-size:12px;">
      以上情景用于描述市场强弱的验证条件，不针对任何资金规模或个人风险承受能力，也不构成买卖建议或收益承诺。
    </p>
    """
)

# 9. 数据来源与缺口
sources_html = """
<div style="font-size:12px;line-height:1.9;color:#94a3b8;">
  <p style="margin:0 0 8px;">
    行情：腾讯行情（指数202612281205）、腾讯自选股板块（约12:10，经 stock-data-skill 获取）；
    成交与广度：界面新闻/智通财经午间口径；消息截至2026-12-28 12:30。
  </p>
  <p style="margin:0 0 8px;">
    主要来源：
    <a href="https://cj.sina.com.cn/articles/view/5182171545/134e1a99902002ma5k" target="_blank" rel="noopener" style="color:#a5b4fc;">界面午评</a> ·
    <a href="https://finance.jrj.com.cn/2026/12/28114059677385.shtml" target="_blank" rel="noopener" style="color:#a5b4fc;">智通财经午评</a> ·
    <a href="https://c.m.163.com/news/a/LF82MRKI05198CJN.html" target="_blank" rel="noopener" style="color:#a5b4fc;">财联社午报</a> ·
    <a href="https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html" target="_blank" rel="noopener" style="color:#a5b4fc;">国家统计局</a> ·
    <a href="http://www.xinhuanet.com/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html" target="_blank" rel="noopener" style="color:#a5b4fc;">新华社</a> ·
    <a href="https://finance.sina.com.cn/stock/bxjj/2026-12-28/doc-inkfrzyq6140540.shtml" target="_blank" rel="noopener" style="color:#a5b4fc;">黄金市场</a> ·
    <a href="https://www.cls.cn/detail/2574164" target="_blank" rel="noopener" style="color:#a5b4fc;">贵金属利率背景</a> ·
    <a href="https://www.mrjjxw.com/articles/2026-12-28/4688788.html" target="_blank" rel="noopener" style="color:#a5b4fc;">CRO异动</a>
  </p>
  <p style="margin:0;">
    暂缺项：当日龙虎榜、全市场统一口径主力净流入、北向实时净买入、午后完整成交与最终涨跌停数据。
    本报告仅分析市场结构与公开信息，不生成个性化账户诊断、具体交易数量或无条件买卖指令。
  </p>
</div>
"""
gen._components.append(Section(title="🔎 数据口径、来源与缺口", content=sources_html, icon="book"))

html = gen.save(str(OUT))
print(f"saved={OUT}")
print(f"bytes={OUT.stat().st_size}")
print(f"components={len(gen._components)}")
