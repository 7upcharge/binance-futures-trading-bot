"""
Order building and execution layer.

Translates validated user inputs into Binance-compatible API parameters
and delegates execution to the client layer.
"""

import logging
from .validators import validate_order_inputs

logger = logging.getLogger(__name__)


def build_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
) -> dict:
    """
    Build a Binance-compatible order parameter dictionary.

    Args:
        symbol: Trading pair (e.g., "BTCUSDT").
        side: "BUY" or "SELL".
        order_type: "MARKET" or "LIMIT".
        quantity: Amount to trade.
        price: Price for LIMIT orders.

    Returns:
        dict: Parameters ready to pass to client.place_order().
    """
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good 'Til Canceled

    logger.info(f"📝 Order params built: {params}")
    return params


def place_order(
    client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
) -> dict:
    """
    Validate inputs, build order parameters, and execute via the client.

    This is the main entry point for placing orders. It orchestrates:
    1. Input validation (fail fast with clear errors)
    2. Parameter building (translate to Binance format)
    3. Order execution (delegate to client layer)

    Args:
        client: BinanceFuturesClient instance.
        symbol: Trading pair (e.g., "BTCUSDT").
        side: "BUY" or "SELL".
        order_type: "MARKET" or "LIMIT".
        quantity: Amount to trade.
        price: Price for LIMIT orders (optional for MARKET).

    Returns:
        dict: Full API response from Binance.

    Raises:
        ValueError: If input validation fails.
        BinanceAPIException: If the Binance API rejects the order.
    """
    # Step 1: Validate all inputs
    validate_order_inputs(symbol, side, order_type, quantity, price)

    # Step 2: Build Binance-compatible params
    params = build_order_params(symbol, side, order_type, quantity, price)

    # Step 3: Execute via client
    logger.info(f"🚀 Placing {order_type.upper()} {side.upper()} order for "
                f"{quantity} {symbol.upper()}...")
    response = client.place_order(**params)

    logger.info(f"✅ Order placed successfully — ID: {response.get('orderId')}")
    return response
