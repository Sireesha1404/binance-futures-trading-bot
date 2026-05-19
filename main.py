import click
from client import BinanceTestnetClient
from orders import place_futures_order

# Replace with your actual Binance Testnet API credentials
API_KEY = "YOUR_BINANCE_TESTNET_API_KEY"
API_SECRET = "YOUR_BINANCE_TESTNET_SECRET_KEY"

@click.command()
@click.option('--symbol', prompt='Enter Symbol (e.g., BTCUSDT)', help='Trading pair.')
@click.option('--side', prompt='Enter Side (BUY/SELL)', type=click.Choice(['BUY', 'SELL', 'buy', 'sell']), help='Buy or Sell.')
@click.option('--type', 'order_type', prompt='Enter Order Type (MARKET/LIMIT)', type=click.Choice(['MARKET', 'LIMIT', 'market', 'limit']), help='Market or Limit.')
@click.option('--qty', prompt='Enter Quantity', type=float, help='Number of units to trade.')
@click.option('--price', default=None, required=False, type=float, help='Price (Required for LIMIT orders only).')
def main(symbol, side, order_type, qty, price):
    """Simplified Trading Bot CLI for Internshala Assignment"""
    
    # Input validation for Limit Orders
    if order_type.upper() == "LIMIT" and price is None:
        price = click.prompt("Price is required for LIMIT orders. Please enter Price", type=float)

    try:
        # Initialize client
        bot_client = BinanceTestnetClient(API_KEY, API_SECRET)
        futures_client = bot_client.get_futures_client()
        
        # Execute order
        result = place_futures_order(futures_client, symbol, side, order_type, qty, price)
        
        if isinstance(result, dict) and result.get("error"):
            click.echo(f"\n❌ Order Failed! Reason: {result.get('message')}")
        else:
            click.echo(f"\n✅ Order Placed Successfully!")
            click.echo(f"Symbol: {result.get('symbol')} | Order ID: {result.get('orderId')} | Status: {result.get('status')}")
            
    except Exception as e:
        click.echo(f"Application error: {str(e)}")

if __name__ == '__main__':
    main()