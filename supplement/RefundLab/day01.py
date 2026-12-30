"""第一晚。只处理已付款的订单，金额单位是美分。"""
orders = [
    {"id": 1, "amount_cents": 1200, "status": "paid"},
    {"id": 2, "amount_cents": 500, "status": "cancelled"},
    {"id": 3, "amount_cents": 800, "status": "paid"},
    {"id": 4, "amount_cents": 300, "status": "paid"},
]


def paid_total(rows):
    total = 0
    for row in rows:
        # 先运行，再修正。哪一行订单不应该进入总额？
        total += row["amount_cents"]
    return total


if __name__ == "__main__":
    print("Paid total (cents) =", paid_total(orders))
