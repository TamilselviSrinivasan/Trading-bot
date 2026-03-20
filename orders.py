import logging
import random

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type}")

        # 🔥 FAKE RESPONSE (for assignment demo)
        order = {
            "orderId": random.randint(100000, 999999),
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": price if price else "market_price"
        }

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(str(e))
        raise