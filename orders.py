import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """
    Function to place orders on Binance Futures Testnet
    """
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()
    
    try:
        logging.info(f"Placing Order: {order_type} {side} | Symbol: {symbol} | Qty: {quantity}")
        
        # MARKET Order Logic
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        # LIMIT Order Logic
        elif order_type == "LIMIT":
            if not price:
                raise ValueError("Price is required for LIMIT orders.")
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"  # Good Till Cancelled
            )
        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        logging.info(f"Order Successful! Order ID: {response.get('orderId')}")
        return response

    except BinanceAPIException as e:
        logging.error(f"Binance API Error: Code {e.status_code} | Message: {e.message}")
        return {"error": True, "message": f"API Error: {e.message}"}
    except BinanceOrderException as e:
        logging.error(f"Binance Order Error: {str(e)}")
        return {"error": True, "message": f"Order Error: {str(e)}"}
    except Exception as e:
        logging.error(f"Unexpected Error: {str(e)}")
        return {"error": True, "message": str(e)}
