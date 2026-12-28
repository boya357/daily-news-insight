#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""盘前真实快讯采集与筛选（独立于 v3 生产代码）。

来源：新浪财经 7x24 直播公开接口。只保留时间窗口内、可回溯到直播条目的内容；
不生成、不补写任何新闻。原始条目按目标日期归档，便于复核与重跑。
"""
from __future__ import annotations

import html
import json
import re
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

FEED_URL = "https://zhibo.sina.com.cn/api/zhibo/feed"
FEED_PAGE = "https://finance.sina.com.cn/7x24/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://finance.sina.com.cn/7x24/",
}
BANNED_NEWS = {
    "国务院发布新一批稳经济政策组合拳",
    "证监会发布上市公司监管新规",
    "央行宣布下调存款准备金率0.25个百分点",
    "财政部：加大财政政策逆周期调节力度",
    "5月CPI同比上涨0.3%，PPI降幅收窄",
    "制造业PMI回升至扩张区间",
    "社会融资规模增量超预期",
    "房地产市场销售边际改善",
    "沪指放量上涨，成交额突破1.5万亿",
    "北向资金单日净买入超100亿",
    "市场情绪指数大幅回升",
    "两融余额创近3个月新高",
    "新能源汽车销量再创历史新高",
    "半导体设备国产化进程加速",
    "医药板块集采政策边际缓和",
    "消费电子行业需求复苏迹象明显",
    "贵州茅台发布年度报告，业绩稳健增长",
    "宁德时代发布新一代电池技术",
    "字节跳动拟赴港上市，估值超万亿",
    "华为发布全新旗舰手机系列",
}

CATEGORY_RULES = [
    ("政策", ["国务院", "中央政治局", "政治局会议", "央行", "中国人民银行", "证监会", "银保监", "金融监管总局",
             "财政部", "发改委", "工信部", "商务部", "科技部", "住建部", "能源局", "政策", "条例", "规划",
             "专项方案", "行动计划", "减税", "降准", "降息", "LPR", "监管", "补贴", "关税"]),
    ("宏观", ["CPI", "PPI", "PMI", "GDP", "社融", "信贷", "M2", "出口", "进口", "外贸", "固定资产投资",
             "社会消费品零售", "房地产销售", "失业率", "美联储", "非农", "通胀", "加息", "降息", "汇率",
             "人民币", "美债", "国债收益率"]),
    ("科技", ["AI", "人工智能", "大模型", "算力", "液冷", "芯片", "半导体", "光刻", "存储", "HBM", "先进封装",
             "机器人", "量子", "6G", "操作系统", "数据中心", "云计算", "CPO", "光模块", "碳化硅", "PCB",
             "MLCC", "消费电子", "华为", "英伟达", "台积电"]),
    ("行业", ["行业", "产业", "销量", "产量", "装机", "招标", "中标", "订单", "价格", "产能", "开工率",
             "库存", "新能源", "光伏", "储能", "锂电", "汽车", "医药", "白酒", "旅游", "航运", "军工",
             "低空", "商业航天", "有色", "钢铁", "煤炭", "银行", "券商", "保险", "地产"]),
    ("公司", ["公告", "业绩", "净利", "营收", "年报", "季报", "回购", "增持", "减持", "重组", "收购",
             "中标", "签约", "上市", "IPO", "停牌", "复牌", "涨停", "跌停", "股价", "公司", "集团"]),
    ("金融", ["银行", "券商", "保险", "基金", "公募", "私募", "融资", "并购", "IPO", "资本市场", "A股",
             "沪指", "深成指", "创业板", "科创50", "北向资金", "两融", "成交额"]),
    ("周期", ["原油", "WTI", "布伦特", "黄金", "白银", "铜", "铝", "锂", "稀土", "煤炭", "铁矿石",
             "螺纹钢", "天然气", "化工", "水泥", "航运", "波罗的海"]),
    ("市场", ["A股", "沪指", "深成指", "创业板", "科创50", "成交额", "上涨家数", "下跌家数", "涨停",
             "跌停", "板块", "北向资金", "两融", "两市", "收评", "午评", "早盘", "尾盘", "指数"]),
]

PRICE_ONLY_RE = re.compile(
    r"(早盘|盘中|午后|尾盘|今日|沪指|深成指|创业板指|科创50).{0,28}"
    r"(拉升|走高|走强|上涨|下跌|跳水|翻绿|涨超|跌超|涨停|跌停|飘红|震荡)"
)
SUBSTANCE_RE = re.compile(
    r"公告|业绩|净利|营收|政策|国务院|央行|证监会|财政部|发改委|工信部|商务部|规划|方案|"
    r"数据显示|公布|发布|同比|环比|中标|订单|合同|收购|重组|回购|增持|减持|技术|突破|"
    r"产能|投产|涨价|降价|关税|利率|CPI|PPI|PMI|社融|会议|协议|批准|获批"
)

# 对全市场有新增信息或能纠正题材叙事的条目加权；热度本身不构成评级。
PRIORITY_RULES = [
    (r"HBM4E|芯片管制法案|银企直连|融资余额较上日减少|重要财经信息提醒|AI大厂CDS|美股期货小幅走低", 18),
    (r"证监会.*交流|工信部.*工业经济|中证协.*平准基金|SK海力士|网络安全|跨境支付", 8),
]

# 只补“主体、时点、口径和反证”，不改写原标题、不生成新事实。
EDITORIAL_RULES = [
    (r"HBM4E", "这是SK海力士的韩国厂商量产进展，不能直接推导为A股公司订单或收入；需继续验证客户认证、出货与产业链份额。", "https://news.skhynix.com/en/mass-production-hbm4e/", "SK海力士官方公告"),
    (r"特朗普.*芯片管制法案", "严格按原始表态理解：特朗普称不会签署，但允许法案继续推进；不能写成法案已被否决、管制已取消或新限制已生效。", "", ""),
    (r"ERP、财务软件与银行直连|银企服务器立即断电", "每日经济新闻核实部分机构确受攻击；‘50多家’等范围、损失金额及AI参与程度仍应以监管通报或完整技术报告为准，不能扩大为整个银行体系被攻破。", "https://finance.eastmoney.com/a/202612273965269384.html", "每日经济新闻转载页"),
    (r"两市融资余额.*减少", "融资余额下降是杠杆资金口径，不等同于主力资金净流出。新浪快讯写减少199.62亿元；上证报09:24按沪深交易所分项报道为199.61亿元（110.77+88.84），该复核晚于09:15，属事后核验。", "http://www.cnstock.com/commonDetail/848258", "上海证券报（09:24事后复核）"),
    (r"AI大厂CDS", "这是媒体所述信用风险线索，不应夸大为信用危机；需核对CDS期限、报价来源、基准与各厂商债务结构。", "", ""),
    (r"周一重要财经信息提醒", "这是媒体汇总的当日日程线索，不等于已逐条回到官方日历核验；具体公布时间、指标口径与是否变更以官方为准。", "", ""),
    (r"小摩：|43.86GW", "43.86GW是主要前沿AI实验室已公开宣布的计划部署容量口径，不是已交付、已运营或已确认收入；预测份额与订单口径不得混用。", "", ""),
    (r"中证协建议.*平准基金", "定性校正：这是中证协内部刊物研究文章的建议，不是监管政策、协会行政决定或平准基金已经入市；文中历史规模也不是当前新增资金。", "", ""),
    (r"工业和信息化部.*明年|工信部.*明年", "这是2027年工作部署，不是实施细则、订单、涨价决定或已完成产能出清；具体执行仍待后续文件。", "https://www.miit.gov.cn/xwfb/bldhd/art/2026/art_1743ee71b5ad410f94f4322bb7f7f4eb.html", "工信部官方会议稿"),
    (r"A股市场蓄势筑底|跨年行情仍值得期待", "这是机构策略观点，不是市场事实或收益承诺。原文所谓ETF资金持续流入需以份额、申赎或净流入数据核验；ETF成交额本身不等于资金净流入。", "", ""),
    (r"中信建投：海外科技扰动|银河证券：港股建议", "这是券商配置观点，不代表已发生的资金流向、订单或确定性催化；其中的关注方向不进入题材加分。", "", ""),
    (r"美股期货小幅走低", "这是12月28日07:10前后的美股期货盘前报价，不是12月24日美股现货收盘，也不能用来推断A股全天方向。", "", ""),
    (r"布伦特原油期货下跌", "这是12月28日早晨电子盘快讯，与12月24日结算价90.80美元/桶属于不同交易时点和可能不同合约，不能直接比较为同一交易日涨跌。", "", ""),
    (r"本周主力资金加码网络安全", "证券时报·数据宝统计区间为12月21日至25日，属于周度主力资金口径，不是12月28日单日净流入，也不等于全部网络安全成分股均获流入。", "https://stcn.com/article/detail/4396731.html", "证券时报·数据宝"),
    (r"A股收评：创业板指", "收评中的‘全市场超4700只个股下跌’是12月25日历史复盘；本报告统一采用已核验的734只上涨、4786只下跌、62只平盘及沪深成交12265亿元，全市场成交额与沪深口径不混用。", "", ""),
    (r"证监会就资本市场改革发展稳定", "这是多部门交流资本市场改革发展稳定工作的政策动向，不能简化为平准基金、降准降息或新增资金已经落地。", "", ""),
    (r"韩国央行", "‘可能暂停加息’是报道分析，不是韩国央行承诺；删除继续加息措辞也不等于紧缩周期已经结束。", "", ""),
    (r"日本工厂产出", "经产省核心数据为2026年11月季调指数环比+0.2%；‘飞机零部件和芯片制造设备支撑’等归因若来自媒体，不应写成经产省官方行业贡献结论。", "https://www.meti.go.jp/english/statistics/tyo/iip/index.html", "日本经产省IIP"),
    (r"ST合力泰", "这是首次收盘低于1元的风险提示；连续20个交易日低于1元才触发相应交易类退市指标，不代表已经退市。", "", ""),
    (r"\*ST发展", "这是终止上市风险提示，不代表已经退市；需以交易所后续决定和公司公告为准。", "", ""),
    (r"甘肃能化", "收购仍需深交所审核及证监会注册，且涉及关联交易，不是已经完成收购或并表。", "", ""),
    (r"爱丽家居", "异常波动、收购增值、亏损及审批风险应同时呈现，不能只按连续涨停理解为基本面已改善。", "", ""),
]


def _editorial_for(title: str, summary: str) -> tuple[str, str, str]:
    text = f"{title} {summary}"
    for pattern, note, url, source in EDITORIAL_RULES:
        if re.search(pattern, text):
            return note, url, source
    return "", "", ""


def _clean_text(value: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", value or ""))
    return re.sub(r"\s+", " ", text).strip()


def _parse_time(value: str) -> datetime | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return None


def _title_and_summary(text: str) -> tuple[str, str]:
    """只拆分原文，不生成新标题或摘要。"""
    text = _clean_text(text)
    match = re.match(r"^【([^】]{4,90})】(.*)$", text)
    if match:
        title = match.group(1).strip()
        summary = match.group(2).strip()
        return title, summary
    parts = re.split(r"(?<=[。！？；])", text, maxsplit=1)
    title = parts[0].strip()
    summary = parts[1].strip() if len(parts) > 1 else ""
    if len(title) > 80:
        title = title[:77] + "…"
        summary = text
    return title, summary


def _load_archive(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return list(data.get("items", []))
        return list(data) if isinstance(data, list) else []
    except Exception:
        return []


def _save_archive(path: Path, target_date: str, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        old = _load_archive(path)
        if old == items:
            return
    payload = {
        "target_date": target_date,
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": "新浪财经7x24",
        "items": items,
    }
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def _fetch_page(page: int, page_size: int = 100) -> list[dict[str, Any]]:
    params = {
        "page": page,
        "page_size": page_size,
        "zhibo_id": 152,
        "tag_id": 0,
        "dire": "f",
        "dpc": 1,
    }
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            resp = requests.get(FEED_URL, params=params, headers=HEADERS, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            feed = data.get("result", {}).get("data", {}).get("feed", {})
            return list(feed.get("list", []) or [])
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            time.sleep(0.6 * (attempt + 1))
    raise RuntimeError(f"新浪快讯第{page}页采集失败: {type(last_error).__name__}")


def _category_for(text: str, tags: list[str], holding_names: list[str]) -> tuple[str, int]:
    scores: dict[str, int] = {}
    for category, words in CATEGORY_RULES:
        score = sum(3 for word in words if word.lower() in text.lower())
        if score:
            scores[category] = score
    holding_hit = any(name and name in text for name in holding_names)
    if holding_hit:
        scores["公司"] = scores.get("公司", 0) + 12
        scores["行业"] = scores.get("行业", 0) + 3
    tag_names = " ".join(tags)
    if "国际" in tag_names:
        scores["宏观"] = scores.get("宏观", 0) + 1
    if "公司" in tag_names:
        scores["公司"] = scores.get("公司", 0) + 2
    if "市场" in tag_names:
        scores["市场"] = scores.get("市场", 0) + 2
    if not scores:
        return "", 0
    category = max(scores, key=lambda key: scores[key])
    return category, scores[category] + (4 if holding_hit else 0)


def _dedupe_key(title: str) -> str:
    value = re.sub(r"[\s【】（）()，,。.：:；;！!？?“”\"'‘’\-—…]", "", title)
    return value[:56]


def select_news(
    raw_items: list[dict[str, Any]],
    *,
    start: datetime,
    end: datetime,
    holding_names: list[str],
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]], dict[str, int]]:
    candidates: list[dict[str, Any]] = []
    seen: set[str] = set()
    stats = {"raw": len(raw_items), "in_window": 0, "selected": 0, "duplicate": 0, "filtered": 0}

    for item in raw_items:
        created = _parse_time(item.get("create_time", ""))
        if not created or not (start <= created <= end):
            continue
        stats["in_window"] += 1
        text = _clean_text(item.get("rich_text", ""))
        if len(text) < 12:
            stats["filtered"] += 1
            continue
        title, summary = _title_and_summary(text)
        if title in BANNED_NEWS:
            stats["filtered"] += 1
            continue
        # ETF 营销稿与泛年度回顾不是新增市场催化；原始快讯仍保留在归档中。
        low_value_patterns = (
            r"ETF.*(?:获资金连续加仓|配置窗口)|(?:获资金连续加仓|配置窗口).*ETF",
            r"ETF两市成交额报",  # 成交额不能证明净申购或资金流入，不单列成资金证据。
            r"金融监管总局发布.*行政复议办法",  # 2027-02-01施行，短期市场相关性低且只有直播首页链接。
            r"2026年A股结构性特征凸显|红利赛道成最大赢家",  # 年度回顾，不是新增隔夜催化。
            r"国际油价暗盘",  # 暗盘合约、场所与流动性不明，不作为盘前基准价。
            r"沪深两市涨停分析",  # 与已核验市场宽度及多口径涨跌停数据重复，避免混算。
            r"机构预计美国未来通胀有所缓和",  # 原文有缺失指标的残句，预测主体与政策路径混杂。
            r"壮大的金融服务。切实推进",  # 央行快讯存在重复残句，不进入核心新闻。
        )
        if any(re.search(pattern, title) for pattern in low_value_patterns) or (
            "壮大的金融服务。切实推进" in summary
        ):
            stats["filtered"] += 1
            continue
        dedupe = _dedupe_key(title)
        if not dedupe or dedupe in seen:
            stats["duplicate"] += 1
            continue
        tags = [str(tag.get("name", "")) for tag in item.get("tag", []) if isinstance(tag, dict)]
        category, relevance = _category_for(text, tags, holding_names)
        holding_hit = any(name and name in text for name in holding_names)
        if not category:
            stats["filtered"] += 1
            continue
        for pattern, bonus in PRIORITY_RULES:
            if re.search(pattern, text):
                relevance += bonus
        if re.match(r"^(?:中信|华泰|招商|银河|小摩|机构)", title) or "券商：" in title:
            # 券商策略是观点而非新增事实，避免长期占满分类配额。
            relevance -= 5
        if PRICE_ONLY_RE.search(text) and not SUBSTANCE_RE.search(text) and not holding_hit:
            stats["filtered"] += 1
            continue
        if relevance < 3 and not holding_hit:
            stats["filtered"] += 1
            continue
        if category == "公司" and re.search(
            r"限售股将上市流通|拟[\d.]+万元受让.*股权", title
        ) and not re.search(r"终止上市|退市风险|异常波动|立案|处罚|重大合同|重组", title):
            # 普通解禁、小额股权受让对全市场缺乏增量信息；风险类公司事件仍保留。
            stats["filtered"] += 1
            continue
        article_url = str(item.get("docurl") or "").strip()
        url = article_url
        if url:
            parsed = urlparse(url)
            if parsed.scheme not in ("http", "https") or not parsed.netloc:
                url = ""
        if not url:
            url = FEED_PAGE
        editorial_note, context_url, context_source = _editorial_for(title, summary)
        event_key = dedupe
        if "HBM4E" in text:
            event_key = "event:sk_hynix_hbm4e"
        elif re.search(r"银企直连|ERP、财务软件", text):
            event_key = "event:bank_direct_attack"
        elif "融资余额" in title and "减少" in title:
            event_key = "event:margin_balance_decline"
        seen.add(dedupe)
        candidates.append({
            "id": str(item.get("id", "")),
            "title": title,
            "summary": summary,
            "source": "新浪财经7x24",
            "published_at": created.strftime("%Y-%m-%d %H:%M:%S"),
            "url": url,
            "has_original_link": bool(article_url),
            "category": category,
            "tags": tags,
            "holding_hit": holding_hit,
            "score": relevance,
            "editorial_note": editorial_note,
            "context_url": context_url,
            "context_source": context_source,
            "event_key": event_key,
        })

    candidates.sort(key=lambda n: (
        1 if n["holding_hit"] else 0,
        n["score"],
        n["published_at"],
    ), reverse=True)
    # 同一事件的快讯标题可能不同；排序后保留信息优先级最高的一条，避免重复占位。
    unique_candidates = []
    event_seen: set[str] = set()
    for item in candidates:
        if item["event_key"] in event_seen:
            stats["duplicate"] += 1
            continue
        event_seen.add(item["event_key"])
        unique_candidates.append(item)
    candidates = unique_candidates

    category_order = ["政策", "宏观", "市场", "行业", "公司", "科技", "金融", "周期"]
    grouped: dict[str, list[dict[str, Any]]] = {name: [] for name in category_order}
    used: set[str] = set()
    for per_category in (3, 6):
        for item in candidates:
            category = item["category"]
            if category not in grouped or item["id"] in used:
                continue
            if len(grouped[category]) >= per_category:
                continue
            if sum(len(v) for v in grouped.values()) >= 28:
                continue
            grouped[category].append(item)
            used.add(item["id"])

    for values in grouped.values():
        values.sort(key=lambda n: n["published_at"], reverse=True)
    selected = [item for name in category_order for item in grouped[name]]
    stats["selected"] = len(selected)
    return grouped, selected, stats


def resolve_news_end(target_dt: datetime, now: datetime | None = None) -> datetime:
    """盘前报告常规截止09:15；当天提前运行时按实际时刻截断，禁止未来新闻穿越。"""
    scheduled_end = target_dt.replace(hour=9, minute=15, second=0, microsecond=0)
    current = (now or datetime.now()).replace(microsecond=0)
    if target_dt.date() == current.date():
        return min(scheduled_end, current)
    return scheduled_end


def collect_news(
    *,
    project_dir: Path,
    target_dt: datetime,
    snapshot_date: str | None,
    holding_names: list[str],
    allow_network: bool,
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]], dict[str, Any]]:
    """返回分类新闻、选中明细和采集元数据。失败不补造新闻。"""
    archive_path = project_dir / "data" / "premarket_news" / f"{target_dt:%Y-%m-%d}.json"
    archived = _load_archive(archive_path)
    errors: list[str] = []
    fetched_pages = 0

    if allow_network:
        monday_offset = 3 if target_dt.weekday() == 0 else 1
        fallback_start = target_dt - timedelta(days=monday_offset)
        try:
            start_hint = datetime.strptime(snapshot_date, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        except (TypeError, ValueError):
            start_hint = fallback_start.replace(hour=15, minute=0, second=0)
        merged = {str(item.get("id")): item for item in archived if item.get("id") is not None}
        for page in range(1, 26):
            try:
                batch = _fetch_page(page)
                fetched_pages += 1
            except Exception as exc:  # noqa: BLE001
                errors.append(str(exc))
                break
            if not batch:
                break
            oldest: datetime | None = None
            for item in batch:
                created = _parse_time(item.get("create_time", ""))
                if created and (oldest is None or created < oldest):
                    oldest = created
                if item.get("id") is not None:
                    merged[str(item["id"])] = item
            if oldest and oldest < start_hint:
                break
            if len(batch) < 20:
                break
        raw_items = list(merged.values())
        if raw_items:
            _save_archive(archive_path, target_dt.strftime("%Y-%m-%d"), raw_items)
    else:
        raw_items = archived

    try:
        start = datetime.strptime(snapshot_date, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
    except (TypeError, ValueError):
        days = 3 if target_dt.weekday() == 0 else 1
        start = (target_dt - timedelta(days=days)).replace(hour=15, minute=0, second=0)
    end = resolve_news_end(target_dt)

    grouped, selected, stats = select_news(
        raw_items, start=start, end=end, holding_names=holding_names
    )
    meta = {
        "source": "新浪财经7x24",
        "archive": str(archive_path.relative_to(project_dir)),
        "window_start": start.strftime("%Y-%m-%d %H:%M:%S"),
        "window_end": end.strftime("%Y-%m-%d %H:%M:%S"),
        "cutoff_guard": "same_day_actual_time_capped_at_09:15" if target_dt.date() == datetime.now().date() else "historical_target_fixed_09:15",
        "fetched_pages": fetched_pages,
        "network_allowed": allow_network,
        "errors": errors,
        **stats,
    }
    return grouped, selected, meta
