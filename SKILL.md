---
name: 24hclub-ai-sentinel
description: |
  全天候币圈防割与智能狙击系统 - 基于 OpenClaw + MiniMax + Binance Skills 构建
  Provides AI-powered cryptocurrency surveillance, token auditing, risk control, and automated alerts.
metadata:
  author: 24hclub
  version: "1.0"
  tags: [crypto, trading, ai, binance, security, monitor]
---

# 24hclub AI Sentinel

## Overview

| Feature | Description |
|---------|-------------|
| Token Audit | Check contract safety, detect honeypots |
| Market Monitor | Real-time prices + AI analysis |
| Smart Money | Track whale movements |
| Risk Control | Position monitoring, alerts |
| Auto Alert | Post to Binance Square |

## Commands

### 智能验毒
```
查 [代币] 安全吗
```
Example: `查 PEPE 安全吗`

Returns: risk level, buy/sell tax, contract verification status

### 市场监控
```
监控 [币种]
```
Example: `监控 BTC`

Returns: price, 24h change, volume, AI analysis, support/resistance

### Smart Money
```
谁在买 [币种]
```
Example: `谁在买 BTC`

Returns: buy/sell signals, trigger price, expected return

### 趋势追踪
```
现在热门什么
```
Returns: trending tokens, volume ranking

### 智能风控
```
检查持仓风险
```
Returns: position P&L, stop-loss alerts, risk score

### 自动预警
```
发预警到 Square
```
Posts alert to Binance Square automatically

### 定时报告
```
生成今日报告
```
Returns: daily market summary, AI insights

## Configuration

### Required
- OpenClaw agent
- MiniMax API key

### Optional
- Binance Square API Key (for square-post)
- Binance Trading API Key (for auto-trade)

## Architecture

```
Cold Track (Python) → Anomaly → Hot Track (OpenClaw + MiniMax)
     ↓                              ↓
  7×24 Monitoring            AI Decision Making
     ↓                              ↓
  60s refresh               Binance Skills
```

## Examples

### Example 1: Token Audit
```
User: 查 PEPE 安全吗
Bot: 
  代币: PEPE
  风险等级: LOW (0/5)
  买入税: 0%
  卖出税: 0%
  合约验证: ✅ 已验证
  结论: 合约安全，可正常交易
```

### Example 2: Market Monitor
```
User: 监控 BTC
Bot:
  价格: $74,000
  24h涨跌: +0.5%
  成交量: $20亿
  AI观点: BTC温和上涨，市场情绪偏多
  支撑: $73K | 压力: $76K
```

### Example 3: Auto Alert
```
User: 发预警到 Square
Bot: [自动生成预警内容并发布]
  帖子链接: https://www.binance.com/square/post/xxx
```

## Notes

1. Token audit requires Binance Web3 API
2. Square posting requires API key configuration
3. Trading requires Binance API key with trading permissions
4. Monitoring runs in background, updates every 60 seconds

## Risk Disclaimer

This tool is for educational purposes only. 
Cryptocurrency trading involves substantial risk.
Always do your own research before making investment decisions.
