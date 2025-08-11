# Simplified Binance Futures Trading Bot

## Setup Instructions

1. **Register and activate a Binance Testnet account**
   - Go to [Binance Futures Testnet](https://testnet.binancefuture.com) and create an account.
   - Generate API credentials (API Key and Secret).

2. **Clone or download this project**

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the bot**
   ```bash
   python bot.py --api_key <YOUR_API_KEY> --api_secret <YOUR_API_SECRET> --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --testnet
   ```
   - For LIMIT orders, add `--price <PRICE>`
   - Example:
     ```bash
     python bot.py --api_key <YOUR_API_KEY> --api_secret <YOUR_API_SECRET> --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000 --testnet
     ```

5. **Check logs**
   - All API requests, responses, and errors are logged in `bot.log`.

## Features
- Place market and limit orders on Binance Futures Testnet (USDT-M)
- Support both buy and sell order sides
- Uses official Binance API (python-binance)
- Command-line interface for input and validation
- Outputs order details and execution status
- Implements logging and error handling

## Bonus (Optional)
- Add support for advanced order types (e.g., Stop-Limit, OCO)
- Enhance CLI or build a lightweight frontend

## Submission
Send your resume and completed assignment (GitHub, portfolio, blog, etc.) along with the log files to:
- saami@bajarangs.com
- nagasai@bajarangs.com
- chetan@bajarangs.com
- CC: sonika@primetrade.ai

Subject: `Junior Python Developer – Crypto Trading Bot`
