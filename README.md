# Binance Futures Trading Bot

## Overview

A Python-based CLI trading bot for Binance Futures Testnet/Demo Trading.

The system allows users to place Market and Limit orders via command line with validation, logging, and error handling.

⚠️ This project is for educational and testnet use only. No real funds are used.

---

## Features

- MARKET and LIMIT orders
- BUY / SELL support
- Input validation
- Logging (logs/trading.log)
- Exception handling
- Modular structure

---

## Tech Stack

- Python 3
- Binance Futures API (Testnet)
- argparse
- python-dotenv
- logging

---

## Project Structure

trading_bot/
├── bot/
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ └── logging_config.py
├── logs/
│ └── trading.log
├── cli.py
├── requirements.txt
├── README.md
└── .env

---

## Installation

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

---

## Configuration

Create a .env file:

BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret

---

## Usage

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000

---

## Example Output

Order ID: 14891023905  
Status: NEW  
Symbol: BTCUSDT  
Side: BUY  
Executed Qty: 0.0000  
Original Qty: 0.0010

---

## System Flow

CLI input → validation → order type selection → Binance API → response → logging → output

---

## Logging

All logs are stored in:
logs/trading.log

Includes:

- Requests
- Responses
- Errors

---

## Assumptions

- Uses Binance Futures Testnet
- Inputs are validated before API calls
- Orders execute only after validation

---

## Safety Note

For learning and internship use only. No real trading involved.
