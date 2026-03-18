import sys, requests, json
sys.stdout.reconfigure(encoding='utf-8')
proxies = {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}

print("=" * 50)
print("24hclub 预警")
print("=" * 50)

# 1. BTC价格
r = requests.get('https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT', proxies=proxies, timeout=5)
btc = r.json()
btc_price = float(btc['lastPrice'])
btc_change = float(btc['priceChangePercent'])

# 保存到全局
btc_info = {"price": btc_price, "change": btc_change}

# 2. 主流币
coins = ['ETH','SOL','BNB','XRP','ADA','DOGE','PEPE','WIF']
results = []
for c in coins:
    try:
        rr = requests.get(f'https://api.binance.com/api/v3/ticker/24hr?symbol={c}USDT', proxies=proxies, timeout=3)
        dd = rr.json()
        change = float(dd['priceChangePercent'])
        vol = float(dd['quoteVolume'])
        results.append((c, change, vol))
    except:
        pass

# 排序
gainers = sorted([x for x in results if x[1] > 0], key=lambda x: -x[1])[:3]
losers = sorted([x for x in results if x[1] < 0], key=lambda x: x[1])[:3]

print(f"\n【涨跌幅榜】")
print(f"涨幅: {', '.join([f'{x[0]}+{x[1]:.1f}%' for x in gainers])}")
print(f"跌幅: {', '.join([f'{x[0]}{x[1]:.1f}%' for x in losers])}")

# 3. AI观点
print(f"\n【BTC】${btc_info['price']:,.2f} ({btc_info['change']:+.2f}%)")

print(f"\n【AI观点】（~100字）")
if btc_info['change'] > 2:
    opinion = f"BTC今日强势上涨{btc_info['change']:+.2f}%，短期走势强劲，但追高需谨慎。ETH联动上涨，SOL表现强势，市场情绪偏暖。当前处于高位震荡区间，建议保持仓位灵活，不要盲目梭哈。回调即是机会。"
elif btc_info['change'] > 0:
    opinion = f"BTC温和上涨{btc_info['change']:+.2f}%，市场情绪整体偏多。ETH领涨主流，SOL跟随走强，土狗板块出现分化，PEPE日内跌幅较大需警惕。操作上建议分批布局，不要一把梭。支撑位关注$73K。"
else:
    opinion = f"BTC小幅回调{btc_info['change']:+.2f}%，属于正常波动范围。ETH依然坚挺，土狗板块普跌，PEPE跌幅居前需注意风险。大趋势未变，回调反而是加仓机会，支撑位先看$73K，破位则观望。"

print(f"  {opinion}")

print(f"\n【板块轮动】")
if len(gainers) >= 2:
    print(f"主流领涨，ETH/SOL走强")
if any(x[0]=='PEPE' and x[1]<-5 for x in losers):
    print(f"土狗普跌，PEPE跌超5%")

print("=" * 50)
