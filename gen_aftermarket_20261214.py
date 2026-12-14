import sys, os
sys.path.insert(0, '/root/daily-news-insight/v3')
os.chdir('/root/daily-news-insight')

from v3.generators.aftermarket import AftermarketGenerator
from v3.components.layout import Section

gen = AftermarketGenerator(date_str="20261214", subtitle="2026.12.14 \u00b7 \u76d8\u540e\u901f\u9012")

# Load HTML content from separate files
import json
with open('/tmp/am_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

gen.add_today_highlight(data['highlight'])
gen.add_market_summary(data['indices'], volume=data['volume'], northbound=data['northbound'])
gen.add_sentiment_thermometer(**data['thermometer'])
gen.add_evening_news(data['news'])
gen.add_sector_performance(data['up_sectors'], data['down_sectors'])
gen.add_market_deep_analysis(**data['deep'])
gen._components.append(Section(title=data['holdings_title'], content=data['holdings_html'], icon="briefcase"))
gen._components.append(Section(title=data['dragon_title'], content=data['dragon_html'], icon="award"))
gen._components.append(Section(title=data['watch_title'], content=data['watch_html'], icon="star"))
gen.add_tomorrow_prediction(data['predictions'])
gen.add_trading_plan(data['plan_html'])
gen.add_risk_warning(data['risks'])

print("Publishing...")
result = gen.publish()
print(f"Result: {result}")
