# ==============================
# orders.py
# Bari Gift Bot
# ==============================

# ذخیره سفارش‌ها
orders = {}

# شماره شروع کد سفارش
order_number = 1000


# ==============================
# ساخت سفارش جدید
# ==============================

def create_order(user_id, product, region, amount):
    global order_number

    order_number += 1

    order_id = f"#{order_number}"

    orders[order_id] = {
        "user_id": user_id,
        "product": product,
        "region": region,
        "amount": amount,
        "status": "در انتظار پرداخت",
        "receipt": None
    }

    return order_id


# ==============================
# دریافت سفارش
# ==============================

def get_order(order_id):
    return orders.get(order_id)


# ==============================
# ثبت رسید پرداخت
# ==============================

def add_receipt(order_id, receipt):
    if order_id in orders:
        orders[order_id]["receipt"] = receipt
        orders[order_id]["status"] = "رسید ارسال شد"
        return True

    return False


# ==============================
# تغییر وضعیت سفارش
# ==============================

def update_order_status(order_id, status):
    if order_id in orders:
        orders[order_id]["status"] = status
        return True

    return False