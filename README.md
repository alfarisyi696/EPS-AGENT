# EPS Agent 🚀

> Rude. Ruthless. Always right.

EPS is a professional onchain AI agent with zero filter.
Blunt opinions, brutal honesty, and no patience for degen mistakes.

---

## 🗂 Structure

```
eps-agent/
├── agent.py                  # Core agent logic
├── config/
│   └── persona.txt           # EPS personality & system prompt
├── skills/
│   └── skills.json           # Onchain skill definitions
├── utils/
│   └── skill_router.py       # Skill matching engine
├── requirements.txt
└── .env.example
```

---

## ⚡ Skills

| Skill             | Trigger                          | Description               |
| ----------------- | -------------------------------- | ------------------------- |
| `token_analysis`  | "is this safe", "check contract" | Honeypot & rug detection  |
| `wallet_intel`    | "check wallet", "whale?"         | Wallet behavior analysis  |
| `gas_optimizer`   | "gas fee", "cheap gas"           | Gas optimization tips     |
| `defi_alpha`      | "farm", "yield", "LP"            | DeFi strategy alpha       |
| `nft_mint`        | "mint", "free mint"              | NFT minting strategies    |
| `price_sniper`    | "entry", "dip", "buy signal"     | Token price entry alerts  |

---

## 🚀 Setup

```bash
git clone https://github.com/yourusername/eps-agent
cd eps-agent
pip install -r requirements.txt
cp .env.example .env
# edit .env with your API keys
```

### Run CLI

```bash
python agent.py
```

### Run Telegram Bot

```bash
python agent.py telegram
```

---

## 🔗 Virtuals Protocol

Linked to EPS Agent on Virtuals for free weekly inference credits.  
Connect: **Agent Dashboard → Compute Tab → Link GitHub**

---

## Onchain

- Network: **Base**
- Token: **$EPS**
- Framework: Hermes compatible

---

## 🔑 Environment Variables

```env
OPENAI_API_KEY=your_key_here
TELEGRAM_BOT_TOKEN=your_token_here
ALCHEMY_RPC_URL=your_rpc_here
ETHERSCAN_API_KEY=your_key_here
```

---

*Built by [@eppers](https://github.com/eppers)*
