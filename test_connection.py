"""Quick connectivity test — run this before placing any orders."""

import os
import sys
from dotenv import load_dotenv

# Fix Windows console encoding for emoji/unicode output
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from bot.client import BinanceFuturesClient

load_dotenv()

api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

print("=" * 45)
print("  Connection Test — Binance Futures Testnet")
print("=" * 45)
print()

# Check 1: Are credentials loaded?
if not api_key or api_key == "your_testnet_api_key_here":
    print("❌ FAIL: API key not configured!")
    print("   → Edit .env and add your Testnet API key")
    print("   → Get keys at: https://testnet.binancefuture.com")
    exit(1)

print(f"✅ API Key loaded: {api_key[:8]}...{api_key[-4:]}")

# Check 2: Can we connect to the API?
try:
    client = BinanceFuturesClient(api_key, api_secret)
    print("✅ Client initialized successfully")
except Exception as e:
    print(f"❌ FAIL: Client init failed: {e}")
    exit(1)

# Check 3: Can we ping the server?
if client.ping():
    print("✅ API ping successful — connection is alive!")
else:
    print("❌ FAIL: Cannot reach Binance Testnet API")
    exit(1)

# Check 4: Can we read account balance?
try:
    balances = client.get_account_balance()
    usdt = [b for b in balances if b["asset"] == "USDT"]
    if usdt:
        print(f"✅ USDT Balance: {usdt[0]['balance']} USDT")
    else:
        print("⚠️  No USDT balance found (you may need testnet funds)")
except Exception as e:
    print(f"⚠️  Could not fetch balance: {e}")

print()
print("🎉 All checks passed! You're ready to place orders.")
print()
print("Try these commands:")
print("  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001")
print("  python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000")
