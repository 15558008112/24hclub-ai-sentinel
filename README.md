# 24hclub-ai-sentinel

An AI-powered cryptocurrency surveillance and trading assistant that monitors market anomalies, performs token audits, and provides automated alerts.

## Features

### Core Functions
- **Smart Token Audit** - Check token contract safety, detect honeypots, taxes, blacklists
- **Market Monitoring** - Real-time price tracking with AI analysis
- **Smart Money Tracking** - Follow smart money movements and whale activities  
- **Trend Tracking** - Popular tokens ranking and sector rotation
- **Whale Holdings** - Analyze top holder distribution
- **Risk Control** - Position monitoring, stop-loss alerts, risk scoring
- **Automated Trading** - AI decision making with buy/sell signals (requires API key)
- **Auto Alert** - Automatic posting to Binance Square on anomaly detection
- **Daily Reports** - Automated market summary reports
- **Copy Trading** - Mirror Smart Money signals

### Architecture

```
┌─────────────────────────────────────────┐
│  Cold Track (Python Radar)              │
│  - Zero Token cost                      │
│  - 7×24 monitoring                     │
│  - 60s auto-refresh                    │
└──────────────────┬──────────────────────┘
                   │ anomaly detected
                   ▼
┌─────────────────────────────────────────┐
│  Hot Track (OpenClaw Agent)            │
│  - MiniMax LLM                         │
│  - Binance Skills                      │
│  - Smart Decision                      │
└─────────────────────────────────────────┘
```

## Installation

```bash
# Via npm
npx clawhub install 24hclub-ai-sentinel

# Or clone directly
git clone https://github.com/your-repo/24hclub-ai-sentinel.git
```

## Configuration

### Required
- OpenClaw agent
- MiniMax API key

### Optional
- Binance Square API Key (for auto-posting)
- Binance Trading API Key (for automated trading)

## Commands

| Command | Description |
|---------|-------------|
| `查 [代币] 安全吗` | Token safety audit |
| `监控 [币种]` | Market monitoring with AI analysis |
| `谁在买 [币种]` | Smart money signals |
| `现在热门什么` | Trending tokens |
| `查 [地址] 持仓` | Holder analysis |
| `检查持仓风险` | Risk control check |
| `发预警到 Square` | Post alert to Square |
| `生成今日报告` | Daily market report |

## File Structure

```
24hclub-ai-sentinel/
├── SKILL.md              # Skill definition
├── README.md             # This file
├── scripts/
│   ├── radar-full.py    # Main monitoring script
│   ├── risk-control.py  # Risk management
│   ├── daily-report.py  # Daily reports
│   └── auto-trade.py    # Auto trading decisions
└── web/
    ├── index.html       # Demo page
    └── ...
```

## Tech Stack

- **Agent**: OpenClaw
- **Model**: MiniMax
- **Data**: Binance API, DEX Screener
- **Skills**: binance-web3, square-post, etc.

## Usage

### Start Monitoring
```bash
python scripts/radar-full.py
```

### Check Token
```
User: "查 PEPE 安全吗"
Bot: Returns audit report with risk level, taxes, contract status
```

### Market Monitor
```
User: "监控 BTC"
Bot: Returns price, 24h change, volume, AI analysis
```

## License

MIT

## Author

24hclub - "在这片黑暗森林里，我不保证你发财，但我能保证你不会被当成猪宰。"
