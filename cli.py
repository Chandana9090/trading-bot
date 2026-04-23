import argparse
import logging

from bot.orders import place_order
from bot.validators import validate_input
import bot.logging_config

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float, default=None)

args = parser.parse_args()

def main():
    try:
        print("\n📌 Order Request")
        print(f"{args.symbol} | {args.side} | {args.type} | {args.quantity}")

        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        print("🚀 Placing order...")

        order = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        if "error" in order:
            print("❌ Failed:", order["error"])
            logging.error(order)
        else:
            print("✅ SUCCESS")
            print(order)
            logging.info(order)

    except Exception as e:
        print("⚠️ Error:", str(e))
        logging.error(str(e))

if __name__ == "__main__":
    main()