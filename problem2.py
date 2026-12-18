def analyze_orders(orders: list) -> dict:
    total_orders = len(orders) if orders is not [] else 0
    try:
        paid_sum = sum(
            map(lambda x: x["price"], filter(lambda y: y["status"] == "paid", orders))
        )
    except:
        paid_sum = 0
    try:
        cancelled_count = len(
            list(filter(lambda x: x["status"] == "cancelled", orders))
        )
    except:
        cancelled_count = 0
    result = dict(
        {
            "total_orders": total_orders,
            "paid_sum": paid_sum,
            "cancelled_count": cancelled_count,
        }
    )
    return result
orders = [
    {"order_id": 1, "price": 120000, "status": "paid"},
    {"order_id": 2, "price": 50000, "status": "cancelled"},
    {"order_id": 3, "price": 80000, "status": "paid"}
]

print(analyze_orders(orders))
