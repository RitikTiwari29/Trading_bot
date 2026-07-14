from cli import args
from client.binance_client import BinanceClient


def main():

    try:

        # Validate Side
        side = args.side.upper()

        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL.")

        # Validate Order Type
        order_type = args.type.upper()

        if order_type not in ["MARKET", "LIMIT"]:
            raise ValueError("Order type must be MARKET or LIMIT.")

        # Validate Quantity
        if args.quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        # LIMIT order requires price
        if order_type == "LIMIT":

            if args.price is None:
                raise ValueError("Price is required for LIMIT order.")

            if args.price <= 0:
                raise ValueError("Price must be greater than 0.")

        # Print Order Summary
        print("\n========== Order Request ==========")
        print(f"Symbol    : {args.symbol.upper()}")
        print(f"Side      : {side}")
        print(f"Type      : {order_type}")
        print(f"Quantity  : {args.quantity}")

        if order_type == "LIMIT":
            print(f"Price     : {args.price}")

        print("===================================")

        # Create Binance Client
        client = BinanceClient()

        # Place Order
        response = client.place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price
        )

        # Check API Error
        if "code" in response:
            print("\nOrder Failed")
            print("----------------------------")
            print("Error Code :", response["code"])
            print("Message    :", response["msg"])
            return

        # Success Response
        print("\nOrder Placed Successfully")
        print("----------------------------")
        print("Order ID      :", response.get("orderId"))
        print("Status        :", response.get("status"))
        print("Executed Qty  :", response.get("executedQty"))
        print("Average Price :", response.get("avgPrice", "N/A"))

    except Exception as e:

        print("\nSomething went wrong!")
        print(e)


if __name__ == "__main__":
    main()