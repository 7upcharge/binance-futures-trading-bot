"""
Binance Futures Testnet API client wrapper.

This module encapsulates all direct communication with the Binance API,
providing a clean interface for the rest of the application.
"""

import logging

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger(__name__)

TESTNET_BASE_URL = "https://testnet.binancefuture.com"


class BinanceFuturesClient:
    """Wrapper around python-binance for Futures Testnet (USDT-M)."""

    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize the Binance Futures Testnet client.

        Args:
            api_key: Testnet API key from https://testnet.binancefuture.com
            api_secret: Testnet API secret

        Raises:
            ValueError: If api_key or api_secret is missing/empty.
        """
        if not api_key or api_key == "your_testnet_api_key_here":
            raise ValueError(
                "Valid API key is required. "
                "Update your .env file with Testnet credentials from "
                "https://testnet.binancefuture.com"
            )
        if not api_secret or api_secret == "your_testnet_api_secret_here":
            raise ValueError(
                "Valid API secret is required. "
                "Update your .env file with Testnet credentials."
            )

        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("✅ Binance Futures Testnet client initialized successfully.")

    def ping(self) -> bool:
        """
        Test connectivity to the Binance Futures Testnet API.

        Returns:
            True if connection is successful, False otherwise.
        """
        try:
            self.client.futures_ping()
            logger.info("API ping successful — connection is alive.")
            return True
        except BinanceAPIException as e:
            logger.error(f"API ping failed [{e.code}]: {e.message}")
            return False
        except Exception as e:
            logger.error(f"API ping failed with unexpected error: {e}")
            return False

    def place_order(self, **params) -> dict:
        """
        Send an order to Binance Futures Testnet.

        Args:
            **params: Order parameters (symbol, side, type, quantity, etc.)

        Returns:
            dict: Full API response from Binance.

        Raises:
            BinanceAPIException: If the API rejects the order.
            BinanceRequestException: If there is a network/connection error.
            Exception: For any other unexpected errors.
        """
        logger.info(f"📤 API REQUEST  → {params}")

        try:
            response = self.client.futures_create_order(**params)
            logger.info(f"📥 API RESPONSE ← orderId={response.get('orderId')}, "
                        f"status={response.get('status')}, "
                        f"symbol={response.get('symbol')}")
            logger.debug(f"Full response: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(
                f"❌ Binance API Error [{e.code}]: {e.message} | "
                f"Request params: {params}"
            )
            raise

        except BinanceRequestException as e:
            logger.error(f"❌ Binance Request/Network Error: {e}")
            raise

        except Exception as e:
            logger.exception(f"❌ Unexpected error during order placement: {e}")
            raise

    def get_account_balance(self) -> list:
        """
        Fetch futures account balance (useful for pre-order checks).

        Returns:
            list: Account balance information.
        """
        try:
            balances = self.client.futures_account_balance()
            usdt_balance = [b for b in balances if b["asset"] == "USDT"]
            if usdt_balance:
                logger.info(f"💰 USDT Balance: {usdt_balance[0]['balance']}")
            return balances
        except Exception as e:
            logger.error(f"Failed to fetch account balance: {e}")
            return []
