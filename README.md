# Trading Bot (Binance Futures Testnet)

## Features
 Market Order Support
 Limit Order Support
 BUY/SELL functionality
 CLI-based input
 Logging system

## Setup
pip install -r requirements.txt

## Run Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

## Assumptions
 Uses Binance Futures Testnet only
 API keys stored in .env file
 