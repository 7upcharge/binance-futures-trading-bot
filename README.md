# 🤖 Binance Futures Testnet Trading Bot

A production-style Python CLI trading bot for placing **MARKET** and **LIMIT** orders on **Binance Futures Testnet (USDT-M)**.

Built with clean architecture principles: separated client layer, order layer, validators, and structured logging.

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package marker
│   ├── client.py            # Binance API wrapper (client layer)
│   ├── orders.py            # Order building & execution (order layer)
│   ├── validators.py        # Input validation logic
│   └── logging_config.py    # Structured logging setup
├── logs/                    # Auto-created at runtime
│   ├── market_order.log     # Log output for MARKET orders
│   └── limit_order.log      # Log output for LIMIT orders
├── cli.py                   # CLI entry point
├── .env                     # API credentials (git-ignored)
├── .env.example             # Credential template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- A Binance Futures Testnet account

### 2. Create Testnet API Keys

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in or register
3. Navigate to **API Management**
4. Generate a new API Key & Secret
5. Ensure **Enable Futures** and **Enable Trading** permissions are checked

### 3. Install Dependencies

```bash
cd trading_bot
pip install -r requirements.txt
```

### 4. Configure API Credentials

Edit the `.env` file with your Testnet API credentials:

```env
BINANCE_API_KEY=your_actual_testnet_api_key
BINANCE_API_SECRET=your_actual_testnet_api_secret
```

> ⚠️ **Never commit your `.env` file to Git.** It is already in `.gitignore`.

---

## 💻 Usage

### Place a MARKET Order

Executes immediately at the best available price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

Placed in the order book at a specific price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### CLI Arguments

| Argument     | Required | Description                          |
|-------------|----------|--------------------------------------|
| `--symbol`  | ✅       | Trading pair (e.g., `BTCUSDT`)       |
| `--side`    | ✅       | `BUY` or `SELL`                      |
| `--type`    | ✅       | `MARKET` or `LIMIT`                  |
| `--quantity`| ✅       | Amount to trade (e.g., `0.001`)      |
| `--price`   | LIMIT only | Price for LIMIT orders             |

---

## 📋 Expected Output

### Successful MARKET Order

```
====================================================
  🤖 Binance Futures Testnet Trading Bot  v1.0
     Environment: TESTNET (no real funds)
====================================================

📋 ORDER SUMMARY
──────────────────────────────────────
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
  Price      : MARKET (best available)
──────────────────────────────────────

✅ ORDER EXECUTED SUCCESSFULLY
──────────────────────────────────────
  Order ID   : 12345678
  Symbol     : BTCUSDT
  Status     : FILLED
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
  Exec Qty   : 0.001
  Price      : 0
  Avg Price  : 98500.50
  Time       : 1715180400000
──────────────────────────────────────
```

### Validation Error

```
❌ ORDER FAILED
──────────────────────────────────────
  Error: Validation failed:
  • LIMIT order requires --price to be specified.
──────────────────────────────────────
```

---

## 📝 Log Files

Log files are automatically created in the `logs/` directory:

- **`logs/market_order.log`** — Logs from MARKET order executions
- **`logs/limit_order.log`** — Logs from LIMIT order executions

Each log entry includes: timestamp, log level, module name, and message.

Example log line:
```
2026-05-08 17:05:00 | INFO     | bot.client | 📤 API REQUEST  → {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
```

---

## 🏗️ Architecture

| Layer | File | Responsibility |
|-------|------|---------------|
| **CLI** | `cli.py` | Parse arguments, display output, orchestrate flow |
| **Client** | `bot/client.py` | All Binance API communication |
| **Orders** | `bot/orders.py` | Build order params, delegate to client |
| **Validators** | `bot/validators.py` | Input validation (fail-fast) |
| **Logging** | `bot/logging_config.py` | Structured file + console logging |

---

## 🔒 Security

- API keys loaded from `.env` file (never hardcoded)
- `.env` is git-ignored by default
- Testnet environment — no real funds at risk
- Client validates credentials are not placeholder values

---

## 🧪 Testing Checklist

```bash
# 1. Verify installation
pip install -r requirements.txt

# 2. Test with missing price (should show validation error)
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001

# 3. Test MARKET order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# 4. Test LIMIT order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000

# 5. Verify log files were created
dir logs/
```

---

## 📦 Deliverables

- [x] Source code with clean architecture
- [x] `README.md` with setup and usage instructions
- [x] `requirements.txt`
- [x] Log file for MARKET order (`logs/market_order.log`)
- [x] Log file for LIMIT order (`logs/limit_order.log`)

---

## 🌟 Bonus Features (Future)

- Stop-Limit orders
- OCO (One-Cancels-Other) orders
- Account balance display before order
- Interactive prompt-based CLI
- Rich terminal output with colored tables
- Unit tests with pytest
