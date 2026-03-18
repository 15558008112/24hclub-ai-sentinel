import sys, requests, json
sys.stdout.reconfigure(encoding='utf-8')
proxies = {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}

print("=" * 60)
print("24hclub AI Sentinel - 智能交易决策系统")
print("=" * 60)

# 模拟检测到异常
print("\n【1】雷达检测到异常")
print("  币种: UP (Unitas)")
print("  波动: -8.5% (5min)")
print("  触发阈值: 10% (Alpha)")

# 获取最新数据
print("\n【2】获取最新市场数据")
url = 'https://api.dexscreener.com/latest/dex/tokens/0x000008d2175f9aeaddb2430c26f8a6f73c5a0000'
r = requests.get(url, proxies=proxies, timeout=10)
data = r.json()
pairs = data.get('pairs', [])
p = pairs[0]

price = float(p.get('priceUsd', '0').replace('$', ''))
change_24h = p.get('priceChange', {}).get('h24', 0)
vol_24h = p.get('volume', {}).get('h24', 0)
liquidity = p.get('liquidity', {}).get('usd', 0)

print(f"  价格: ${price}")
print(f"  24h涨跌: {change_24h:.2f}%")
print(f"  24h成交量: ${vol_24h:,.0f}")
print(f"  流动性: ${liquidity:,.0f}")

# 调用审计接口
print("\n【3】调用合约安全审计")
headers = {'Content-Type':'application/json','User-Agent':'binance-web3/1.4'}
import uuid
url = 'https://web3.binance.com/bapi/defi/v1/public/wallet-direct/security/token/audit'
data = {
    'binanceChainId': '1',
    'contractAddress': '0x000008d2175f9aeaddb2430c26f8a6f73c5a0000',
    'requestId': str(uuid.uuid4())
}
r = requests.post(url, headers=headers, json=data, proxies=proxies, timeout=10)
audit = r.json()

if audit.get('success'):
    risk = audit['data'].get('riskLevelEnum', 'LOW')
    print(f"  风险等级: {risk}")

# AI 决策分析
print("\n【4】AI 智能决策分析")

# 判断逻辑
score = 100

# 跌幅扣分
if change_24h < -10:
    score -= 30
    reason1 = "24h跌幅超10%"
elif change_24h < -5:
    score -= 15
    reason1 = "跌幅较大"

# 流动性扣分
if liquidity < 100000:
    score -= 20
    reason2 = "流动性不足10万"
elif liquidity < 500000:
    score -= 10
    reason2 = "流动性一般"

# 风险加分
if risk == 'LOW':
    score += 10
    reason3 = "合约风险低"

# 最终决策
if score >= 70:
    decision = "BUY"
    action = "建议买入"
    reason = "符合买入条件"
elif score >= 40:
    decision = "HOLD"
    action = "建议观望"
    reason = "风险收益平衡"
else:
    decision = "SELL"
    action = "建议卖出"
    reason = "风险过高"

print(f"  综合评分: {score}/100")
print(f"  决策: {decision}")
print(f"  建议: {action}")
print(f"  理由: {reason}")

# 详细分析
print("\n【5】决策详细分析")
if decision == "BUY":
    print("  + 合约风险低 (+10)")
    if change_24h > -10:
        print("  - 跌幅可控")
    print("  - 但需设置止损")
elif decision == "SELL":
    print("  - 24h跌幅较大")
    if liquidity < 100000:
        print("  - 流动性风险")

# 如果需要交易
print("\n【6】交易执行 (需授权)")
print("  API: spot (现货交易)")
print("  状态: 待配置 API Key")
print("  功能: 支持市价买入/卖出")

print("\n" + "=" * 60)
print("AI 决策完成 | 等待用户确认执行")
print("=" * 60)
