import requests
import sys
sys.stdout.reconfigure(encoding='utf-8')

proxies = {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}

# 主流币 + 土狗 (Binance可查的) + Alpha监控
WATCHLIST = {
    # 主流币
    ('BTC', 'bsc'): '主流',
    ('ETH', 'bsc'): '主流',
    ('BNB', 'bsc'): '主流',
    ('SOL', 'bsc'): '主流',
    ('XRP', 'bsc'): '主流',
    ('ADA', 'bsc'): '主流',
    ('AVAX', 'bsc'): '主流',
    ('DOT', 'bsc'): '主流',
    ('MATIC', 'bsc'): '主流',
    ('LINK', 'bsc'): '主流',
    # 土狗
    ('DOGE', 'bsc'): '土狗',
    ('SHIB', 'bsc'): '土狗',
    ('PEPE', 'eth'): '土狗',
    ('WIF', 'sol'): '土狗',
    ('BONK', 'sol'): '土狗',
    ('ORDI', 'bsc'): '土狗',
    ('PNUT', 'sol'): '土狗',
    ('ACT', 'sol'): '土狗',
    ('NEIRO', 'eth'): '土狗',
    ('BOME', 'sol'): '土狗',
    ('SUI', 'sol'): '土狗',
    ('SEI', 'sol'): '土狗',
    ('INJ', 'sol'): '土狗',
    ('APT', 'sol'): '土狗',
    ('ARB', 'arb'): '土狗',
    ('OP', 'arb'): '土狗',
    # Alpha 监控 (特殊对待)
    ('0xeCCBb861c0dda7eFd964010085488B69317e4444', 'alpha'): 'Alpha',
    ('0x000008d2175f9aeaddb2430c26f8a6f73c5a0000', 'alpha'): 'Alpha',
}

# Alpha 代币特殊处理 - 需要通过 DEX 获取价格
ALPHA_TOKENS = {
    '0xeCCBb861c0dda7eFd964010085488B69317e4444': {
        'name': '龙虾',
        'symbol': '龙虾',
        'chain': 'bsc',
    },
    '0x000008d2175f9aeaddb2430c26f8a6f73c5a0000': {
        'name': 'Unitas',
        'symbol': 'UP',
        'chain': 'bsc',
    }
}

# 分级报警
THRESHOLDS = {
    '主流': 5,   # 主流币 5% 就报警
    '土狗': 15,  # 土狗 15% 才报
    'Alpha': 10, # Alpha 币 10% 报警
}

print("=" * 60)
print("🛰️ 24hclub 全市场雷达")
print("=" * 60)

alerts = []

for (coin, chain), ctype in WATCHLIST.items():
    try:
        data = None
        display_coin = coin
        
        # Alpha 代币 - 从 DEX 获取
        if chain == 'alpha' and coin in ALPHA_TOKENS:
            alpha_info = ALPHA_TOKENS[coin]
            display_coin = alpha_info['symbol']  # 使用中文名显示
            
            try:
                url = f"https://api.dexscreener.com/latest/dex/tokens/{coin}"
                r = requests.get(url, proxies=proxies, timeout=10)
                if r.status_code == 200:
                    result = r.json()
                    pairs = result.get('pairs', [])
                    if pairs:
                        p = pairs[0]
                        price_usd = p.get('priceUsd', '0').replace('$', '').replace(',', '')
                        change_24h = p.get('priceChange', {}).get('h24', 0)
                        vol_24h = p.get('volume', {}).get('h24', 0)
                        
                        data = {
                            'lastPrice': price_usd,
                            'priceChangePercent': change_24h,
                            'quoteVolume': vol_24h
                        }
            except Exception as e:
                print(f"❌ {display_coin}: {str(e)[:30]}")
                continue
        
        # 主流/土狗 - 从 Binance 获取
        else:
            symbols_to_try = [f"{coin}USDT", f"{coin}USDC"]
            
            for symbol in symbols_to_try:
                try:
                    url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
                    r = requests.get(url, proxies=proxies, timeout=5)
                    if r.status_code == 200:
                        data = r.json()
                        break
                except:
                    continue
        
        if not data:
            print(f"❌ {display_coin}: 无数据")
            continue
        
        price = float(data['lastPrice'])
        change = float(data['priceChangePercent'])
        volume = float(data.get('quoteVolume', 0))
        
        threshold = THRESHOLDS.get(ctype, 10)
        
        # 格式化价格
        if price < 0.000001:
            price_str = f"${price:.10f}"
        elif price < 0.0001:
            price_str = f"${price:.8f}"
        elif price < 0.01:
            price_str = f"${price:.6f}"
        elif price < 1:
            price_str = f"${price:.4f}"
        else:
            price_str = f"${price:,.2f}"
        
        # 状态标识
        if abs(change) >= threshold:
            flag = "🚨"
            alerts.append(f"{flag} {display_coin} ({ctype}) {change:+.2f}%")
        elif change > 0:
            flag = "🟢"
        else:
            flag = "🔵"
        
        alert_mark = " ⚠️" if abs(change) >= threshold else ""
        print(f"{flag} {display_coin:6} {price_str:>18} {change:>+7.2f}% ({ctype}){alert_mark}")
        
    except Exception as e:
        print(f"❌ {coin}: {str(e)[:30]}")

print("=" * 60)

if alerts:
    print("\n🚨 发现异动!")
    for a in alerts:
        print(a)
    print("\n⚠️ 达到报警阈值!")
else:
    print("✅ 无异常")
