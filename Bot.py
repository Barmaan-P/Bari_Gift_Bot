# ==============================
# Bot.py
# Bari Gift Bot
# ==============================

import time
import requests

from config import (
    GET_UPDATES,
    SEND_MESSAGE,
    EDIT_MESSAGE,
    ANSWER_CALLBACK,
    POLLING_DELAY,
)

from handlers import process_update


offset = 0


# ==============================
# ارسال پیام
# ==============================

def send_message(chat_id, text, reply_markup=None):

    data = {
        "chat_id": chat_id,
        "text": text
    }

    if reply_markup:
        data["reply_markup"] = reply_markup

    requests.post(SEND_MESSAGE, json=data)


# ==============================
# ویرایش پیام
# ==============================

def edit_message(chat_id, message_id, text, reply_markup=None):

    data = {
        "chat_id": chat_id,
        "message_id": message_id,
        "text": text
    }

    if reply_markup:
        data["reply_markup"] = reply_markup

    requests.post(EDIT_MESSAGE, json=data)


# ==============================
# پاسخ Callback
# ==============================

def answer_callback(callback_id):

    requests.post(
        ANSWER_CALLBACK,
        json={
            "callback_query_id": callback_id
        }
    )
    # ==============================
# دریافت آپدیت‌ها
# ==============================

def get_updates():

    global offset

    response = requests.get(
        GET_UPDATES,
        params={
            "offset": offset,
            "timeout": 30
        }
    )

    if response.status_code != 200:
        return []

    data = response.json()

    if not data.get("ok"):
        return []

    return data.get("result", [])


# ==============================
# پردازش آپدیت‌ها
# ==============================

def process_updates():

    global offset

    updates = get_updates()

    for update in updates:

        offset = update["update_id"] + 1

        result = process_update(update)

        if result is None:
            continue

        if result["type"] == "message":

            data = result["data"]

            send_message(
                chat_id=data["chat_id"],
                text=data["text"],
                reply_markup=data["reply_markup"]
            )

        elif result["type"] == "callback":

            data = result["data"]

            edit_message(
                chat_id=data["chat_id"],
                message_id=data["message_id"],
                text=data["text"],
                reply_markup=data["reply_markup"]
            )

            answer_callback(data["callback_id"])
            # ==============================
# اجرای ربات
# ==============================

def main():

    print("===================================")
    print("Bari Gift Bot Started...")
    print("===================================")

    while True:

        try:
            process_updates()

        except Exception as e:
            print(f"Error: {e}")

        time.sleep(POLLING_DELAY)


# ==============================
# شروع برنامه
# ==============================

if __name__ == "__main__":
    main()