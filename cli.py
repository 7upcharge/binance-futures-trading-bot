"""
CLI entry point for the Binance Futures Testnet Trading Bot.

Usage examples:
    # MARKET order
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

    # LIMIT order
    python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
"""

import argparse
import os
import sys
import logging
from dotenv import load_dotenv

# Fix Windows console encoding for emoji/unicode output
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.logging_config import setup_logging


# ── Display Helpers ────────────────────────────────────────────────────────────

def print_banner():
    """Print the application banner."""
    print()
    print("=" * 52)
    print("  🤖 Binance Futures Testnet Trading Bot  v1.0")
    print("     Environment: TESTNET (no real funds)")
    print("=" * 52)


def print_order_summary(args):
    """Print a formatted summary of the order about to be placed."""
    print("\n📋 ORDER SUMMARY")
    print("─" * 38)
    print(f"  Symbol     : {args.symbol.upper()}")
    print(f"  Side       : {args.side}")
    print(f"  Type       : {args.type}")
    print(f"  Quantity   : {args.quantity}")
    if args.price:
        print(f"  Price      : {args.price}")
    else:
        print(f"  Price      : MARKET (best available)")
    print("─" * 38)


def print_success(response):
    """Print a formatted order success response."""
    print("\n✅ ORDER EXECUTED SUCCESSFULLY")
    print("─" * 38)
    print(f"  Order ID   : {response.get('orderId')}")
    print(f"  Symbol     : {response.get('symbol')}")
    print(f"  Status     : {response.get('status')}")
    print(f"  Side       : {response.get('side')}")
    print(f"  Type       : {response.get('type')}")
    print(f"  Quantity   : {response.get('origQty')}")
    print(f"  Exec Qty   : {response.get('executedQty')}")
    print(f"  Price      : {response.get('price', 'MARKET')}")
    print(f"  Avg Price  : {response.get('avgPrice', 'N/A')}")
    print(f"  Time       : {response.get('updateTime')}")
    print("─" * 38)


def print_failure(error):
    """Print a formatted error message."""
    print("\n❌ ORDER FAILED")
    print("─" * 38)
    print(f"  Error: {error}")
    print("─" * 38)


# ── CLI Argument Parsing ──────────────────────────────────────────────────────

def parse_arguments():
    """Parse and return CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot -- "
                    "Place MARKET and LIMIT orders on USDT-M Futures.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001\n"
            "  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3500\n"
        ),
    )

    parser.add_argument(
        "--symbol", required=True,
        help="Trading pair symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    parser.add_argument(
        "--side", required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "--type", required=True,
        choices=["MARKET", "LIMIT"],
        dest="type",
        help="Order type: MARKET or LIMIT"
    )
    parser.add_argument(
        "--quantity", required=True,
        type=float,
        help="Quantity to trade (e.g., 0.001 for BTC)"
    )
    parser.add_argument(
        "--price", type=float, default=None,
        help="Price for LIMIT orders (ignored for MARKET)"
    )

    return parser.parse_args()


# ── Main Entry Point ──────────────────────────────────────────────────────────

def main():
    """Main function — orchestrates the full order flow."""
    # Load environment variables from .env
    load_dotenv()

    # Parse CLI arguments
    args = parse_arguments()

    # Setup logging with dynamic filename (market_order.log or limit_order.log)
    log_filename = f"{args.type.lower()}_order.log"
    setup_logging(log_filename)
    logger = logging.getLogger(__name__)

    # Display banner and order summary
    print_banner()
    print_order_summary(args)

    # Read API credentials from environment
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    try:
        # Initialize Binance client
        logger.info("Initializing Binance Futures Testnet client...")
        client = BinanceFuturesClient(api_key, api_secret)

        # Place the order
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        # Display success
        logger.info(f"Order completed — ID: {response.get('orderId')}")
        print_success(response)

    except ValueError as e:
        # Validation errors (bad inputs)
        logger.warning(f"Validation error: {e}")
        print_failure(e)
        sys.exit(1)

    except Exception as e:
        # API errors, network errors, and unexpected failures
        logger.error(f"Order execution failed: {e}")
        print_failure(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
