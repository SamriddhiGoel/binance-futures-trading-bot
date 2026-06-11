import argparse

from bot.validators import validate_order
from bot.orders import (
    place_market_order,
    place_limit_order
)

parser = argparse.ArgumentParser(
    description="Binance Futures Trading Bot"
)

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    validate_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    if args.type == "MARKET":

        response = place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:

        response = place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nORDER RESPONSE\n")

    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Symbol:", response.get("symbol"))
    print("Side:", response.get("side"))
    print("Executed Qty:", response.get("executedQty"))
    print("Original Qty:", response.get("origQty"))

    avg_price = response.get("avgPrice")

    if avg_price:
        print("Average Price:", avg_price)

except Exception as e:

    print("\nERROR\n")
    print(e)