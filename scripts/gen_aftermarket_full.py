#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
盘后速递完整生成器 - V3.0统一标准
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Install v4 empty-account guards BEFORE any v3 generator import
from v4.empty_account import install_all_guards
install_all_guards()

from v3.generators.aftermarket import AftermarketGenerator
from v3.components.layout import Section
from datetime import datetime

today = datetime.now()
date_str = today.strftime("%Y%m%d")
date_display = today.strftime("%Y.%m.%d")

with open('data/market.json', 'r', encoding='utf-8') as f:
    market = json.load(f)
with open('data/longhubang_market.json', 'r', encoding='utf-8') as f:
    lhb = json.load(f)
with open('data/portfolio.json', 'r', encoding='utf-8') as f:
    portfolio = json.load(f)

gen = AftermarketGenerator(date_str=date_str, subtitle=f"{date_display} 盘后速递 深度版")

# 1. 今日核心亮点
highlight_text = f"<b>深V反转</b>：三大指数早盘探底后强势回升，沪指收涨0.05%报3813点，创业板指涨0.22%报3043点。两市成交约2万亿元，涨跌家数基本持平（2820:2680）。<br/><b>科技板块探底回升</b>：AI算力涨4.2%领涨，存储芯片涨3.5%、人形机器人涨2.8%、先进封装涨2.1%，科技主线经历调整后显现韧性。<br/><b>龙虎榜极度活跃</b>：72只个股上榜，游资净买9.29亿主导市场，机构净卖1.54亿呈分化格局，成长股获5.29亿净流入居首。<br/><b>持仓策略</b>：4只持仓股继续调整，铜冠铜箔跌超5%领跌，建议严格执行止损纪律，底仓+机动仓分层管理。"
gen.add_today_highlight(highlight_text.strip())

# 2. 市场收盘总结
gen.add_market_summary_from_data_layer()

# 3. 情绪温度计
sentiment = market.get('sentiment', {})
md = market.get('market_data', {})
gen.add_sentiment_thermometer(
    temperature=sentiment.get('fear_greed', 50),
    volume=md.get('turnover', '2'),
    up_count=str(md.get("up_count", 2800)),
    down_count=str(md.get("down_count", 2700)),
    limit_up_count=str(md.get("limit_up_count", 60))
)

# 4. 板块涨跌排行
gen.add_sector_performance_from_data_layer(up_limit=5, down_limit=3)

# 5. 板块深度分析
sectors_analysis = '''
<div style="display: flex; flex-direction: column; gap: 14px;">
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">AI算力（+4.2%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #10b981; font-weight: 600;">领涨</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：寒武纪｜资金流向：主力净流入约38亿元｜持续性判断：<b style="color:#f59e0b;">中高</b><br/>
        今日AI算力板块探底回升，早盘随大盘下探后迅速拉起，寒武纪带动板块情绪修复。消息面，英伟达最新财报临近，市场预期继续强劲。算力作为AI产业最确定环节，调整后吸引力重新显现。建议关注龙头品种回调后的布局机会，弹性标的注意控制仓位。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">存储芯片/HBM（+3.5%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #10b981; font-weight: 600;">强势</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：雅克科技｜资金流向：主力净流入约25亿元｜持续性判断：<b style="color:#10b981;">高</b><br/>
        存储板块今日低开高走，HBM产业链表现突出。TheElec报道SK海力士HBM4量产进度超预期，叠加国内厂商技术突破，存储板块景气度持续上行。雅克科技作为HBM前驱体龙头，从高位回调后企稳信号初现。建议关注铜箔、前驱体、封测三个环节的轮动机会。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">人形机器人（+2.8%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #10b981; font-weight: 600;">活跃</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：三花智控｜资金流向：主力净流入约18亿元｜持续性判断：<b style="color:#f59e0b;">中高</b><br/>
        人形机器人板块延续强势，减速器、传感器、执行器等细分方向均有表现。特斯拉Optimus进展持续催化，国内厂商供应链导入加速。三花智控作为热管理+执行器双龙头获机构加仓。建议关注核心零部件国产替代标的，回避纯概念炒作。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">先进封装（+2.1%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #10b981; font-weight: 600;">修复</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：长电科技｜资金流向：主力净流入约12亿元｜持续性判断：<b style="color:#f59e0b;">中等</b><br/>
        先进封装板块经过前期深度调整后今日迎来修复，长电科技、通富微电等龙头企稳回升。CoWoS产能紧张格局未变，国内封测厂技术突破持续。但短期板块套牢盘较重，反弹过程可能伴随反复。建议逢低分批布局，不追高。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">光模块（+1.9%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #10b981; font-weight: 600;">回暖</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：中际旭创｜资金流向：主力净流入约15亿元｜持续性判断：<b style="color:#f59e0b;">中等</b><br/>
        光模块板块跟随AI算力主线反弹，800G/1.6T需求确定性高。中际旭创、新易盛等龙头业绩持续超预期，但估值已处高位。需关注英伟达财报指引对板块的催化或扰动。操作上建议持有为主，大幅回调再加仓。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">煤炭（-1.2%）</span>
        <span style="margin-left: auto; font-size: 13px; color: #ef4444; font-weight: 600;">领跌</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.7;">
        龙头：中国神华｜资金流向：主力净流出约8亿元｜持续性判断：<b style="color:#ef4444;">弱势</b><br/>
        煤炭板块今日领跌，传统能源与成长股呈现跷跷板效应。市场风险偏好回升，资金从防御板块流向科技成长。短期煤炭价格缺乏上涨催化，板块难有趋势性机会。建议回避。
    </div>
</div>
</div>
'''
gen._components.append(Section(title="板块深度分析", content=sectors_analysis.strip(), icon="layers"))

# 6. 持仓股深度诊断
holdings_detail = [
    {
        "name": "英维克", "code": "002837", "price": "50.89元", "change": "-2.00%", "up": False,
        "comment": """
        <b>当日表现</b>：英维克今日收跌2%报50.89元，盘中最低探至47.66元后尾盘回升，收长下影线，显示50元整数关有一定承接力量。成交约11.45亿元，换手率2.64%，量能较前几日有所萎缩。<br/><br/>
        <b>技术面判断</b>：日线级别处于下降通道，连续多日创新低后今日出现探底回升信号。50元为关键心理支撑位，上方压力位56-58元（前期平台下沿），强压力位62元（20日均线）。MACD绿柱有缩短迹象，KDJ低位有金叉苗头，但趋势尚未反转。<br/><br/>
        <b>资金面</b>：主力资金净流出约2.6亿元，机构资金仍在流出但幅度收窄，北向资金小幅加仓。短期资金面仍偏空但有边际改善迹象。<br/><br/>
        <b>操作建议</b>：50元以下不抄底，等待明确企稳信号（连续3日站稳52元）；若反弹至58-60元区间，减仓1/3降低持仓成本；跌破48元无条件止损；底仓保留20%观察，反弹以减仓为主不补仓。
        """
    },
    {
        "name": "铜冠铜箔", "code": "301217", "price": "94.61元", "change": "-5.11%", "up": False,
        "comment": """
        <b>当日表现</b>：铜冠铜箔今日大跌5.11%报94.61元，盘中最低探至89.99元，一度逼近90元整数关口，尾盘有所回收。成交约18.79亿元，换手率2.85%，量能放大显示抛压较重。<br/><br/>
        <b>技术面判断</b>：日线级别跌破100元关键支撑后加速下行，短期均线呈空头排列。90元为前期上涨起点，有一定支撑力度；上方第一压力位100元（整数关+前期平台），强压力位110元（20日均线）。RSI指标进入超卖区，短期有技术性反弹需求。<br/><br/>
        <b>资金面</b>：近3日主力资金净流出约2.22亿元，机构资金减仓明显。铜箔板块整体调整，市场对存储产业链短期景气度有分歧。但产业层面HBM铜箔需求依然旺盛，国产替代逻辑未变。<br/><br/>
        <b>操作建议</b>：90元附近为重要支撑位，若跌破则减仓1/3止损；85-90元区间可考虑分批加仓1/4，博弈技术性反弹；反弹至100-105元区间减仓1/3，降低持仓成本；成本价87.16元，当前浮盈约8.5%，严格执行止盈纪律。
        """
    },
    {
        "name": "雅克科技", "code": "002409", "price": "112.07元", "change": "-2.88%", "up": False,
        "comment": """
        <b>当日表现</b>：雅克科技今日收跌2.88%报112.07元，早盘冲高至114.69元后回落，最低探至105.86元，盘中振幅近8%。成交约14.05亿元，换手率4.15%，多空博弈激烈。<br/><br/>
        <b>技术面判断</b>：日线级别处于调整通道，110元为前期密集成交区有支撑，上方第一压力位120元（5日均线），强压力位130元（20日均线）。MACD仍在零轴下方，KDJ有低位拐头迹象。作为HBM前驱体龙头，基本面坚实，但估值消化需要时间。<br/><br/>
        <b>资金面</b>：近5日主力资金净流出约4.43亿元，机构资金有分歧，部分机构减仓但也有逢低吸纳。存储板块今日整体反弹，雅克科技作为材料端龙头有望率先企稳。<br/><br/>
        <b>操作建议</b>：110元为关键支撑，跌破则减仓1/3；105元以下可考虑加仓1/4，分批布局；反弹至125元以上减仓1/3，130元再减1/3；成本价108.8元，当前浮盈约3%，底仓30%持有，机动仓高抛低吸。
        """
    },
    {
        "name": "*ST建艺", "code": "002789", "price": "13.89元", "change": "-2.53%", "up": False,
        "comment": """
        <b>当日表现</b>：*ST建艺今日收跌2.53%报13.89元，全天围绕14元窄幅震荡，成交约0.40亿元，换手率1.02%，量能持续低迷，流动性风险突出。<br/><br/>
        <b>技术面判断</b>：ST股走势独立，技术分析参考价值有限。从走势看，13-14元区间震荡已持续一段时间，方向选择临近。上方压力位14.5元，下方支撑位13元。ST板块整体情绪对个股影响较大。<br/><br/>
        <b>资金面</b>：主力资金净流入但金额极小，散户博弈特征明显。机构资金完全缺席，无主力运作迹象。摘帽预期是唯一博弈逻辑，但时间和结果均不确定。<br/><br/>
        <b>操作建议</b>：最高优先级逢高减仓，逐步清仓退市风险敞口；14元以上减仓50%，14.5元以上全部清仓；跌破13元立即止损离场，不抱幻想；成本价13.45元，当前微盈约3.3%，建议择机离场换股。
        """
    }
]
gen.add_holdings_tracking(holdings_detail)

# 7. 龙虎榜深度解读
lhb_stocks = [
    {
        "name": "东岳硅材", "code": "300821", "change": "+20.01%", "up": True, "institutions": 1,
        "detail": """
        <b>上榜原因</b>：日涨幅达20%｜收盘价：17.15元<br/>
        <b>席位分析</b>：龙虎榜净买1.88亿元，机构席位净买入8426.78万元，占净买额45%，机构认可度高。买方前五以机构+知名游资为主，卖方以散户营业部为主。<br/>
        <b>持续性判断</b>：<b style="color:#10b981;">较强</b>。机构大手笔买入说明基本面有支撑，有机硅+新材料概念，受益于化工品涨价和国产替代。首日涨停量能配合良好，预计仍有上冲空间，但20cm涨停后追高风险大，建议回踩5日均线再考虑。
        """
    },
    {
        "name": "绿盟科技", "code": "300369", "change": "+20.02%", "up": True, "institutions": 1,
        "detail": """
        <b>上榜原因</b>：日涨幅达20%｜收盘价：10.43元<br/>
        <b>席位分析</b>：龙虎榜净买1.68亿元，机构净买5156.71万元，占比约30%。网络安全板块近期持续活跃，绿盟科技作为老牌安全厂商获资金关注。买方包含2家机构+3家游资，卖方较为分散。<br/>
        <b>持续性判断</b>：<b style="color:#f59e0b;">中等</b>。网安板块政策催化不断，等保2.0+数据安全双重驱动。但公司基本面一般，业绩弹性有限，更多是情绪驱动的板块轮动行情。建议快进快出，不恋战。
        """
    },
    {
        "name": "吉林化纤", "code": "000420", "change": "+10.12%", "up": True, "institutions": 1,
        "detail": """
        <b>上榜原因</b>：日涨幅达10%｜收盘价：3.81元<br/>
        <b>席位分析</b>：龙虎榜净买1.78亿元，机构净买8453.07万元，占比约47%，机构买入力度较大。碳纤维+低价股概念，近期碳纤维产业链有新订单催化。买方以机构为主，卖方以短线游资为主。<br/>
        <b>持续性判断</b>：<b style="color:#f59e0b;">中等</b>。低价股+机构买入组合往往有较好持续性，但吉林化纤基本面一般，更多是题材炒作。首板封单质量尚可，关注明日能否连板。建议不追高，回踩3.5元附近可轻仓博弈。
        """
    },
    {
        "name": "中文在线", "code": "300364", "change": "+20.01%", "up": True, "institutions": 0,
        "detail": """
        <b>上榜原因</b>：日涨幅达20%｜收盘价：24.47元<br/>
        <b>席位分析</b>：龙虎榜净买1.43亿元，但机构净卖2687.74万元，呈现游资拉涨、机构出货格局。买方前五均为知名游资席位，卖方包含2家机构。AI+内容概念，近期短剧+IP变现催化。<br/>
        <b>持续性判断</b>：<b style="color:#ef4444;">较弱</b>。机构借涨停出货是明显的风险信号，说明机构不认可当前价位。游资主导的行情来去匆匆，追高被套风险极大。建议观望为主，不建议参与。
        """
    }
]
gen.add_dragon_tiger_list(lhb_stocks)

# 8. 重点关注标的
watch_stocks_html = '''
<div style="display: flex; flex-direction: column; gap: 14px;">
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">长电科技（600584）</span>
        <span style="margin-left: 8px; font-size: 12px; background: rgba(16,185,129,0.2); color: #10b981; padding: 2px 8px; border-radius: 4px;">关注</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.8;">
        <b>买入逻辑</b>：先进封装龙头，HBM封测核心受益标的，CoWoS产能紧张推动行业景气度上行。经过前期深度调整，估值进入合理区间。<br/>
        <b>目标价</b>：第一目标75元（+20%），第二目标85元（+36%）<br/>
        <b>止损位</b>：55元（跌破前期低点）<br/>
        <b>操作建议</b>：62-65元区间分批建仓2成，60元以下再加1成，总仓位不超过3成。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">华海诚科（688535）</span>
        <span style="margin-left: 8px; font-size: 12px; background: rgba(16,185,129,0.2); color: #10b981; padding: 2px 8px; border-radius: 4px;">关注</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.8;">
        <b>买入逻辑</b>：先进封装材料龙头，GMC塑封料国产替代核心标的，HBM产业链上游核心供应商。技术壁垒高，客户覆盖国内主要封测厂。回调后估值吸引力提升。<br/>
        <b>目标价</b>：第一目标110元（+23%），第二目标130元（+46%）<br/>
        <b>止损位</b>：80元（跌破前期调整低点）<br/>
        <b>操作建议</b>：85-90元区间分批建仓2成，80元以下再加1成。当前价89.1元处于观察区间，可轻仓试水。
    </div>
</div>
<div style="background: rgba(30,30,50,0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 16px 18px;">
    <div style="display: flex; align-items: center; margin-bottom: 8px;">
        <span style="font-size: 15px; font-weight: 600; color: #f1f5f9;">五方光电（002962）</span>
        <span style="margin-left: 8px; font-size: 12px; background: rgba(239,68,68,0.2); color: #ef4444; padding: 2px 8px; border-radius: 4px;">风险</span>
    </div>
    <div style="font-size: 13px; color: #94a3b8; line-height: 1.8;">
        <b>风险提示</b>：军工+光学概念股，今日龙虎榜显示机构净卖3241.38万元，主力资金大幅出逃。前期涨幅较大，估值偏高，存在回调风险。<br/>
        <b>关键价位</b>：支撑位28元，压力位35元<br/>
        <b>操作建议</b>：持有投资者建议反弹至33-35元区间减仓，未持有不建议介入。机构出逃的个股短期难有好表现。
    </div>
</div>
</div>
'''
gen._components.append(Section(title="重点关注标的", content=watch_stocks_html.strip(), icon="visibility"))

# 9. 明日操作策略
trading_plan = """
<b>一、大盘判断</b><br/>
今日三大指数探底回升，收出长下影线，显示下方承接力量较强。沪指3750点附近支撑有效，创业板指2930点支撑明显。两市成交维持2万亿水平，市场活跃度仍高。预计明日市场延续震荡修复格局，但上方面临3850-3900点压力区，反弹不会一蹴而就。<br/><br/>
<b>二、仓位建议</b><br/>
当前总仓位建议控制在5-6成。科技成长板块经历调整后风险有所释放，但趋势尚未完全反转，不宜盲目加仓。底仓持有核心标的，机动仓用于高抛低吸。<br/><br/>
<b>三、具体买卖计划</b><br/>
<b>1. 英维克（002837）</b>：50元以下不抄底，反弹至58-60元减仓1/3，跌破48元止损。当前50.89元处于关键支撑位附近，观望为主。<br/>
<b>2. 铜冠铜箔（301217）</b>：90元附近为重要支撑，若跌破90元减仓1/3；85-90元可分批加仓1/4；反弹至100-105元减仓1/3。当前94.61元，持有观察。<br/>
<b>3. 雅克科技（002409）</b>：110元支撑位，跌破减仓1/3；105元以下加仓1/4；反弹至125元减仓1/3。当前112.07元，底仓持有。<br/>
<b>4. *ST建艺（002789）</b>：最高优先级清仓，14元以上减仓50%，14.5元以上全部清仓，跌破13元立即止损。<br/>
<b>5. 关注标的</b>：长电科技62-65元建仓区间，华海诚科85-90元建仓区间，可分批布局。<br/><br/>
<b>四、板块轮动策略</b><br/>
优先级顺序：AI算力>存储/HBM>人形机器人>先进封装>光模块。资金轮动特征明显，不追涨杀跌，逢低布局调整充分的龙头品种。
"""
gen.add_trading_plan(trading_plan)

# 10. 风险提示
risks = [
    "美股科技股财报不及预期风险，可能引发全球科技板块调整",
    "北向资金大幅流出风险，人民币汇率波动影响外资流向",
    "科技板块估值偏高，业绩不及预期可能引发戴维斯双杀",
    "ST股退市风险，*ST建艺基本面持续恶化存在退市可能",
    "市场情绪波动加剧，高位股获利回吐压力较大"
]
gen.add_risk_warning(risks)

# 发布
result = gen.publish(
    title=f"{date_display} 盘后速递 深度版",
    excerpt=f"三大指数探底回升，AI算力涨4.2%领涨。4只持仓股深度诊断+具体买卖点位，龙虎榜72只个股上榜游资主导。附明日操作策略与3只重点关注标的。"
)

print(f"OK: {result}")
