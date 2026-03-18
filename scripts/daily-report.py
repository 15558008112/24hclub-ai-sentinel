import sys, requests, json, datetime
sys.stdout.reconfigure(encoding='utf-8')
proxies = {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}

print("=" * 60)
print("24hclub AI Sentinel - 每日定时报告")
print("=" * 60)
print(f"生成时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# 1. 主流币数据
print("\n【📊 主流币日报】")

coins = ['BTC', 'ETH', 'BNB', 'SOL', 'XRP', 'ADA']
report = {}

for c in coins:
    try:
        r = requests.get(f'https://api.binance.com/api/v3/ticker/24hr?symbol={c}USDT', proxies=proxies, timeout=5)
        d = r.json()
        price = float(d['lastPrice'])
        change = float(d['priceChangePercent'])
        high = float(d['highPrice'])
        low = float(d['lowPrice'])
        vol = float(d['quoteVolume'])
        
        report[c] = {'price': price, 'change': change, 'high': high, 'low': low, 'vol': vol}
        
        if price > 100:
            price_str = f"${price:,.2f}"
        else:
            price_str = f"${price:.2f}"
        
        flag = "🟢" if change > 0 else "🔴"
        print(f"  {c}: {flag} {price_str} ({change:+.2f}%) | 高 ${high:,.0f} | 低 ${low:,.0f}")
        
    except Exception as e:
        print(f"  {c}: 获取失败")

# 2. 土狗数据
print("\n【🐕 土狗日报】")

memes = ['PEPE', 'WIF', 'BONK', 'DOGE', 'SHIB']

for c in memes:
    try:
        r = requests.get(f'https://api.binance.com/api/v3/ticker/24hr?symbol={c}USDT', proxies=proxies, timeout=5)
        d = r.json()
        price = float(d['lastPrice'])
        change = float(d['priceChangePercent'])
        vol = float(d['quoteVolume'])
        
        if price < 0.01:
            price_str = f"${price:.8f}"
        else:
            price_str = f"${price:.6f}"
        
        flag = "🟢" if change > 0 else "🔴"
        print(f"  {c}: {flag} {price_str} ({change:+.2f}%) | Vol ${vol/1e6:.1f}M")
        
    except Exception as e:
        print(f"  {c}: 获取失败")

# 3. 今日总结
print("\n【📝 AI 日报总结】")

if 'BTC' in report:
    btc = report['BTC']
    if btc['change'] > 2:
        summary = f"BTC 今日大涨 {btc['change']:.2f}%，市场情绪偏热，注意追高风险"
    elif btc['change'] > 0:
        summary = f"BTC 今日上涨 {btc['change']:.2f}%，整体趋势向上，可考虑分批布局"
    elif btc['change'] > -2:
        summary = f"BTC 今日小幅回调 {btc['change']:.2f}%，属于正常波动，回调可能是机会"
    else:
        summary = f"BTC 今日下跌 {btc['change']:.2f}%，注意风险，等待企稳"
    
    print(f"  {summary}")

# 计算今日最强/最弱
all_changes = [(c, report[c]['change']) for c in report]
all_changes.sort(key=lambda x: x[1], reverse=True)

if all_changes:
    best = all_changes[0]
    worst = all_changes[-1]
    print(f"  今日最强: {best[0]} ({best[1]:+.2f}%)")
    print(f"  今日最弱: {worst[0]} ({worst[1]:+.2f}%)")

# 4. 明日展望
print("\n【🔮 明日展望】")

if 'BTC' in report:
    btc = report['BTC']
    btc_range = btc['high'] - btc['low']
    btc_range_pct = btc_range / btc['price'] * 100
    
    print(f"  波动率: {btc_range_pct:.1f}%")
    
    if btc['change'] > 0 and btc_range_pct < 3:
        print("  建议: 低波动上涨，可考虑区间操作")
    elif btc['change'] < 0:
        print("  建议: 偏弱运行，观望为主")
    else:
        print("  建议: 震荡整理，灵活应对")

print("\n" + "=" * 60)
print("报告生成完毕 | 24hclub AI Sentinel")
print("=" * 60)
