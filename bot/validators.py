"""
Input validation for trading bot CLI parameters.

Validates all user inputs before any API call is made.
Collects all errors and reports them together for a better UX.
"""

import re
import logging

logger = logging.getLogger(__name__)

# ── Constants ──────────────────────────────────────────────────────────────────
VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}
SYMBOL_PATTERN = re.compile(r"^[A-Z]{2,10}USDT$")


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
) -> None:
    """
    Validate all order inputs before sending to the API.

    Collects ALL validation errors and raises them together so the user
    can fix everything in one pass instead of fixing errors one at a time.

    Args:
        symbol: Trading pair (e.g., "BTCUSDT").
        side: Order side ("BUY" or "SELL").
        order_type: Order type ("MARKET" or "LIMIT").
        quantity: Amount to trade (must be positive).
        price: Price for LIMIT orders (required and must be positive).

    Raises:
        ValueError: If any validation fails, with all errors combined.
    """
    errors = []

    # ── Symbol Validation ──────────────────────────────────────────────────
    if not symbol:
        errors.append("Symbol is required (e.g., BTCUSDT).")
    elif not SYMBOL_PATTERN.match(symbol.upper()):
        errors.append(
            f"Invalid symbol '{symbol}'. "
            f"Expected uppercase pair ending in USDT (e.g., BTCUSDT, ETHUSDT)."
        )

    # ── Side Validation ────────────────────────────────────────────────────
    if not side:
        errors.append("Side is required (BUY or SELL).")
    elif side.upper() not in VALID_SIDES:
        errors.append(
            f"Invalid side '{side}'. Must be one of: {', '.join(VALID_SIDES)}."
        )

    # ── Order Type Validation ──────────────────────────────────────────────
    if not order_type:
        errors.append("Order type is required (MARKET or LIMIT).")
    elif order_type.upper() not in VALID_ORDER_TYPES:
        errors.append(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(VALID_ORDER_TYPES)}."
        )

    # ── Quantity Validation ────────────────────────────────────────────────
    if quantity is None:
        errors.append("Quantity is required.")
    elif not isinstance(quantity, (int, float)):
        errors.append(f"Quantity must be a number. Got: {type(quantity).__name__}.")
    elif quantity <= 0:
        errors.append(f"Quantity must be positive. Got: {quantity}.")

    # ── Price Validation (LIMIT-specific) ──────────────────────────────────
    if order_type and order_type.upper() == "LIMIT":
        if price is None:
            errors.append("LIMIT order requires --price to be specified.")
        elif not isinstance(price, (int, float)):
            errors.append(f"Price must be a number. Got: {type(price).__name__}.")
        elif price <= 0:
            errors.append(f"Price must be positive for LIMIT orders. Got: {price}.")

    if order_type and order_type.upper() == "MARKET" and price is not None:
        errors.append(
            "MARKET orders should not include --price. "
            "The order will execute at the current market price."
        )

    # ── Report Errors ──────────────────────────────────────────────────────
    if errors:
        combined = "\n  • ".join(errors)
        msg = f"Validation failed:\n  • {combined}"
        logger.warning(msg)
        raise ValueError(msg)

    logger.info(
        f"✅ Validation passed: symbol={symbol.upper()}, side={side.upper()}, "
        f"type={order_type.upper()}, qty={quantity}"
        + (f", price={price}" if price else "")
    )
