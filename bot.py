import logging
import argparse
from binance.client import Client
from binance.exceptions import BinanceAPIException

# Configure logging
logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self.base_url = 'https://testnet.binancefuture.com' if testnet else 'https://fapi.binance.com'
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = self.base_url
        logging.info('Initialized BasicBot with testnet=%s', testnet)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            if order_type == 'MARKET':
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='MARKET',
                    quantity=quantity
                )
            elif order_type == 'LIMIT':
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='LIMIT',
                    timeInForce='GTC',
                    quantity=quantity,
                    price=price
                )
            else:
                raise ValueError('Unsupported order type')
            logging.info('Order placed: %s', order)
            return order
        except BinanceAPIException as e:
            logging.error('Binance API Exception: %s', e)
            print(f'Error: {e}')
        except Exception as e:
            logging.error('Exception: %s', e)
            print(f'Error: {e}')
        return None

def main():
    parser = argparse.ArgumentParser(description='Binance Futures Trading Bot')
    parser.add_argument('--api_key', required=True, help='Binance API Key')
    parser.add_argument('--api_secret', required=True, help='Binance API Secret')
    parser.add_argument('--symbol', required=True, help='Trading symbol, e.g., BTCUSDT')
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'], help='Order side')
    parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT'], help='Order type')
    parser.add_argument('--quantity', required=True, type=float, help='Order quantity')
    parser.add_argument('--price', type=float, help='Order price (required for LIMIT)')
    parser.add_argument('--testnet', action='store_true', help='Use Binance Futures Testnet')
    args = parser.parse_args()

    if args.type == 'LIMIT' and not args.price:
        parser.error('--price is required for LIMIT orders')

    bot = BasicBot(args.api_key, args.api_secret, testnet=args.testnet)
    order = bot.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )
    if order:
        print('Order placed successfully:')
        print(order)
    else:
        print('Order failed. Check bot.log for details.')

if __name__ == '__main__':
    main()
