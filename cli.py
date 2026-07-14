import argparse

# Create Argument Parser
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

# Trading Symbol
parser.add_argument(
    "--symbol",
    type=str,
    required=True,
    help="Trading Symbol (Example: BTCUSDT)"
)

# Order Side
parser.add_argument(
    "--side",
    type=str,
    required=True,
    help="BUY or SELL"
)

# Order Type
parser.add_argument(
    "--type",
    type=str,
    required=True,
    help="MARKET or LIMIT"
)

# Quantity
parser.add_argument(
    "--quantity",
    type=float,
    required=True,
    help="Order Quantity"
)

# Price (Only for LIMIT Order)
parser.add_argument(
    "--price",
    type=float,
    help="Price for LIMIT Order"
)

# Read Arguments
args = parser.parse_args()