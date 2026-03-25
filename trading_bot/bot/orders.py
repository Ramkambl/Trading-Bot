import logging

class OrderService:
    def __init__(self, client):
        self.client = client
        self.logger = logging.getLogger()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            self.logger.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            self.logger.info(f"Order response: {order}")

            return order

        except Exception as e:
            self.logger.error(f"Error placing order: {str(e)}")
            raise