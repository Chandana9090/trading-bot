from bot.client import get_client

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):

    side = side.upper()

    try:
        if order_type == "MARKET":
            return client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            return client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )

        return {"error": "Invalid order type"}

    except Exception as e:
        return {"error": str(e)}