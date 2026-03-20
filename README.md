# Trading Bot (Binance Futures Testnet)

## Setup

pip install -r requirements.txt

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Notes

- Uses Binance Futures Testnet
- VPN may be required due to regional restrictions
## Note
Due to Binance testnet access restrictions, order execution is mocked for demonstration purposes.