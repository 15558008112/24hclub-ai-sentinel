import sys, requests, json
sys.stdout.reconfigure(encoding='utf-8')
proxies = {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}

print("=" * 60)
print("24hclub AI Sentinel - 智能风控系统")
print("=" * 60)

# 1. 检查持仓 (模拟)
print("\n【1. 检查用户持仓】")
print("  模拟持仓数据:")
positions = [
    {"symbol": "BTC", "amount": 0.5, "entry": 70000, "current": 73930},
    {"symbol": "ETH", "amount": 10, "entry": 2200, "current": 2320},
    {"symbol": "PEPE", "amount": 1000000000, "entry": 0.000004, "current": 0.00000367},
]

for p in positions:
    pnl_pct = (p["current"] - p["entry"]) / p["entry"] * 100
    pnl_usd = (p["current"] - p["entry"]) * p["amount"]
    flag = "🟢" if pnl_pct > 0 else "🔴"
    print(f"  {p['symbol']}: 数量 {p['amount']} | 成本 ${p['entry']} | 现价 ${p['current']} | {flag} {pnl_pct:+.2f}%")

# 2. 风控检查
print("\n【2. 风控检查】")

alerts = []

for p in positions:
    pnl_pct = (p["current"] - p["entry"]) / p["entry"] * 100
    
    # 检查止损
    if pnl_pct < -10:
        alerts.append(f"⚠️ {p['symbol']} 触发止损线 -10%!")
    elif pnl_pct < -5:
        alerts.append(f"🔔 {p['symbol']} 接近止损线 -5%")
    
    # 检查止盈
    if pnl_pct > 30:
        alerts.append(f"🎯 {p['symbol']} 止盈 +30%")

# 3. 风险评分
print("\n【3. 账户风险评分】")
total_pnl = sum((p["current"] - p["entry"]) * p["amount"] for p in positions)
avg_pnl = sum((p["current"] - p["entry"]) / p["entry"] * 100 for p in positions) / len(positions)

if avg_pnl > 10:
    risk_score = 85
    risk_level = "积极"
elif avg_pnl > 0:
    risk_score = 70
    risk_level = "稳健"
else:
    risk_score = 45
    risk_level = "保守"

print(f"  总盈亏: ${total_pnl:,.2f}")
print(f"  平均收益率: {avg_pnl:+.2f}%")
print(f"  风险评分: {risk_score}/100 ({risk_level})")

# 4. 建议
print("\n【4. AI 风控建议】")
if alerts:
    print("  🚨 风险提醒:")
    for a in alerts:
        print(f"    {a}")
else:
    print("  ✅ 暂无风险提醒")

if avg_pnl < -5:
    print("  建议: 适当减仓，控制风险")
elif avg_pnl > 20:
    print("  建议: 可考虑部分止盈，落袋为安")
else:
    print("  建议: 继续持有，保持关注")

print("\n" + "=" * 60)
