from products import PRODUCTS
# ==============================
# handlers.py
# Bari Gift Bot
# ==============================

from menus import (
    MAIN_MENU,
    BACK_BUTTON,
    PLAYSTATION_REGION_MENU,
    PS_USA_MENU,
    PS_TURKEY_MENU,
    FORTNITE_MENU,
    ROBLOX_MENU,
    SPOTIFY_MENU,
    APPLE_REGION_MENU,
    APPLE_TR_MENU,
    APPLE_CH_MENU,
    XBOX_REGION_MENU,
    XBOX_US_MENU,
    XBOX_TR_MENU,
    MICROSOFT_REGION_MENU,
    MICROSOFT_US_MENU,
    MICROSOFT_TR_MENU,
)


# ==============================
# ساخت پیام پرداخت
# ==============================

def get_product_text(product_name, amount, price):
    text = (
    f"{product_name}\n\n"
    f"🎁 مبلغ گیفت کارت: {amount}\n"
    f"💰 مبلغ قابل پرداخت: {price}\n\n"
    "💳 لطفاً مبلغ فوق را به شماره کارت زیر کارت‌به‌کارت کنید.\n\n"
    "💳 شماره کارت:\n"
    "6219-8619-5020-3421\n\n"
    "👤 به نام: پورمحمدی\n\n"
    "📸 پس از پرداخت، تصویر رسید را به آیدی زیر ارسال کنید.\n\n"
    "👤 @Barmaan_P"
)

    return text


# ==============================
# منوی بازگشت
# ==============================

def get_back_menu():
    return BACK_BUTTON


# ==============================
# پیام /start
# ==============================

def handle_start():

    return {
        "text":
        "👋 به فروشگاه Bari Gift Bot خوش آمدید.\n\n"
        "لطفاً یکی از محصولات زیر را انتخاب کنید.",
        "reply_markup": MAIN_MENU
    }
# ==============================
# پردازش Callback
# ==============================

def handle_callback(callback_data):

    if callback_data == "back_main":
        return handle_start()

    # ==========================
    # پلی‌استیشن
    # ==========================

    if callback_data == "playstation":
        return {
            "text": "🎮 لطفاً ریجن پلی‌استیشن را انتخاب کنید.",
            "reply_markup": PLAYSTATION_REGION_MENU
        }

    if callback_data == "ps_usa":
        return {
            "text": "🇺🇸 لطفاً مبلغ موردنظر را انتخاب کنید.",
            "reply_markup": PS_USA_MENU
        }

    if callback_data == "ps_turkey":
        return {
            "text": "🇹🇷 لطفاً مبلغ موردنظر را انتخاب کنید.",
            "reply_markup": PS_TURKEY_MENU
        }
    if callback_data == "fortnite":
       return {
        "text": "🎫 لطفاً مبلغ گیفت کارت فورتنایت را انتخاب کنید.",
        "reply_markup": FORTNITE_MENU
    }
    
    if callback_data == "roblox":
        return {
        "text": "💳 لطفاً مبلغ گیفت کارت را انتخاب کنید.",
        "reply_markup": ROBLOX_MENU
    }
    if callback_data == "spotify":
       return {
        "text": 
        "🎵 گیفت کارت اسپاتیفای\n\n"
        "❌ فعلاً موجود نیست.\n"
        "به محض شارژ شدن موجودی، دوباره فعال خواهد شد.",
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "rb_10":
        return {
            "text": get_product_text(
            "💳 گیفت کارت روبلاکس",
            "10$",
            "3,350,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_15":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "15$",
                "5,000,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_20":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "20$",
                "6,500,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_25":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "25$",
                "8,000,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_30":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "30$",
                "9,800,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_40":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "40$",
                "13,000,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_50":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "50$",
                "16,250,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_60":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "60$",
                "19,700,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_70":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "70$",
                "22,800,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_80":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "80$",
                "26,000,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_90":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "90$",
                "29,500,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_100":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "100$",
                "32,470,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "rb_200":
            return {
                "text": get_product_text(
                "💳 گیفت کارت روبلاکس",
                "200$",
                "65,100,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_15":
                return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "15$",
                "4,900,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_25":
            return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "25$",
                "8,150,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_30":
        return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "15$",
                "9,800,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_50":
        return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "50$",
                "16,300,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_75":
        return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "75$",
                "24,500,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_100":
        return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "100$",
                "32,600,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "fn_150":
        return {
            "text": get_product_text(
                "🎫 گیفت کارت فورتنایت",
                "150$",
                "48,900,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "itunes":
        return {
            "text": "🍎 لطفاً ریجن گیفت کارت اپل را انتخاب کنید.",
            "reply_markup": APPLE_REGION_MENU
        }
    if callback_data == "apple_us":
        return {
            "text":
            "🍎 گیفت کارت اپل آمریکا\n\n"
            "❌ فعلاً موجود نمی‌باشد.\n"
            "به‌زودی دوباره موجود خواهد شد.",
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "apple_tr":
        return {
        "text": "🇹🇷 لطفاً مبلغ گیفت کارت اپل ترکیه را انتخاب کنید.",
        "reply_markup": APPLE_TR_MENU
    }

    if callback_data == "apple_fr":
        return {
        "text": "🇫🇷 لطفاً مبلغ گیفت کارت اپل فرانسه را انتخاب کنید.",
        "reply_markup": APPLE_FR_MENU
    }
        
    if callback_data == "apple_tr":
        return {
        "text": "🇹🇷 لطفاً مبلغ گیفت کارت اپل ترکیه را انتخاب کنید.",
            "reply_markup": APPLE_TR_MENU
        }

    if callback_data == "apple_tr_25":
        return {
            "text": get_product_text(
                "🍎 گیفت کارت اپل 🇹🇷",
                "25₺",
                "173,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }

    if callback_data == "apple_tr_50":
        return {
            "text": get_product_text(
                "🍎 گیفت کارت اپل 🇹🇷",
                "50₺",
                "350,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }

    if callback_data == "apple_tr_100":
        return {
            "text": get_product_text(
                "🍎 گیفت کارت اپل 🇹🇷",
                "100₺",
                "700,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
    if callback_data == "apple_ch":
        return {
        "text": "🇨🇭 لطفاً مبلغ گیفت کارت اپل را انتخاب کنید.",
        "reply_markup": APPLE_CH_MENU
    }
    if callback_data == "apple_ch_10":
        return {
            "text": get_product_text(
                "🍎 گیفت کارت اپل 🇨🇭",
                "10 CHF",
                "1,266,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }

    if callback_data == "apple_ch_20":
        return {
            "text": get_product_text(
                "🍎 گیفت کارت اپل 🇨🇭",
                "20 CHF",
                "1,608,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }
             

    if callback_data == "apple_ca":
        return {
            "text": "🍎 گیفت کارت اپل کانادا\n\n❌ فعلاً موجود نمی‌باشد.\nبه‌زودی دوباره موجود خواهد شد.",
            "reply_markup": BACK_BUTTON
        }

    if callback_data == "apple_se":
        return {
            "text": "🍎 گیفت کارت اپل سوئد\n\n❌ فعلاً موجود نمی‌باشد.\nبه‌زودی دوباره موجود خواهد شد.",
            "reply_markup": BACK_BUTTON
        }
    # ==========================
    # مبلغ‌های آمریکا
    # ==========================

    if callback_data == "ps_usa_10":
        return {
        "text": get_product_text(
            "🎮 گیفت کارت پلی‌استیشن 🇺🇸",
            "10$",
            "3,350,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
    }
        

    if callback_data == "ps_usa_25":
        return {
        "text": get_product_text(
            "🎮 گیفت کارت پلی‌استیشن 🇺🇸",
            "25$",
            "8,500,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
    }
        

    if callback_data == "ps_usa_50":
        return {
        "text": get_product_text(
            "🎮 گیفت کارت پلی‌استیشن 🇺🇸",
            "50$",
            "16,250,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
    }
        

    if callback_data == "ps_usa_100":
        return {
        "text": get_product_text(
            "🎮 گیفت کارت پلی‌استیشن 🇺🇸",
            "100$",
            "32,299,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
    }

    # ==========================
    # مبلغ‌های ترکیه
    # ==========================

    if callback_data == "ps_tr_250":
        return {
        "text": get_product_text(
            "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
            "250₺",
            "1,700,000 تومان"
        ),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ps_tr_500":
            return {
            "text": get_product_text(
                "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                "500₺",
                "3,300,000 تومان"
            ),
            "reply_markup": BACK_BUTTON
        }

    if callback_data == "ps_tr_750":
                return {
                "text": get_product_text(
                    "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                    "750₺",
                    "5,100,000 تومان"
                ),
                "reply_markup": BACK_BUTTON
            }
    if callback_data == "ps_tr_1000":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "1000₺",
                        "6,900,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_1500":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "1500₺",
                        "10,200,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_2000":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "2000₺",
                        "13,600,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_2500":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "2500₺",
                        "17,000,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_3000":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "3000₺",
                        "20,400,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_4000":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "4000₺",
                        "27,200,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "ps_tr_5000":
                    return {
                    "text": get_product_text(
                        "🎮 گیفت کارت پلی‌استیشن 🇹🇷",
                        "5000₺",
                        "34,000,000 تومان"
                    ),
                    "reply_markup": BACK_BUTTON
                }
    if callback_data == "xbox":
        return {
        "text": "🎮 لطفاً ریجن گیفت کارت Xbox را انتخاب کنید.",
        "reply_markup": XBOX_REGION_MENU
    }

    if callback_data == "xbox_us":
        return {
        "text": """🇺🇸 گیفت کارت Xbox آمریکا

💳 لطفاً مبلغ موردنظر را انتخاب کنید.""",
        "reply_markup": XBOX_US_MENU
    }

    if callback_data == "xbox_tr":
        return {
        "text": """🇹🇷 گیفت کارت Xbox ترکیه

💳 لطفاً مبلغ موردنظر را انتخاب کنید.""",
        "reply_markup": XBOX_TR_MENU
    }
    if callback_data == "xbox_us_10":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇺🇸", "10$", "3,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_us_25":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇺🇸", "25$", "7,600,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_us_50":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇺🇸", "50$", "15,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_us_100":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇺🇸", "100$", "30,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_tr_100":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇹🇷", "100₺", "1,300,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_tr_250":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇹🇷", "250₺", "2,700,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_tr_500":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇹🇷", "500₺", "6,600,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "xbox_tr_1000":
        return {
        "text": get_product_text("🟢 گیفت کارت Xbox 🇹🇷", "1000₺", "13,200,000 تومان"),
        "reply_markup": BACK_BUTTON
    }
    if callback_data == "microsoft":
        return {
        "text": "💻 لطفاً ریجن گیفت کارت Microsoft را انتخاب کنید.",
        "reply_markup": MICROSOFT_REGION_MENU
    }

    if callback_data == "ms_us":
        return {
        "text": "🇺🇸 لطفاً مبلغ گیفت کارت Microsoft را انتخاب کنید.",
        "reply_markup": MICROSOFT_US_MENU
    }

    if callback_data == "ms_tr":
        return {
        "text": "🇹🇷 لطفاً مبلغ گیفت کارت Microsoft را انتخاب کنید.",
        "reply_markup": MICROSOFT_TR_MENU
    }
    # ==========================
# Microsoft USA
# ==========================

    if callback_data == "ms_us_5":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "5$", "1,600,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_10":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "10$", "3,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_15":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "15$", "4,500,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_20":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "20$", "6,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_25":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "25$", "7,600,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_50":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "50$", "15,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

    if callback_data == "ms_us_100":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇺🇸", "100$", "30,500,000 تومان"),
        "reply_markup": BACK_BUTTON
    }

# ==========================
# Microsoft Turkey
# ==========================

    if callback_data == "ms_tr_3000":
        return {
        "text": get_product_text("💻 گیفت کارت Microsoft 🇹🇷", "3000₺", "2,000,000 تومان"),
        "reply_markup": BACK_BUTTON
    }
    # ==========================
    # سایر محصولات
    # ==========================

    return {
        "text": "❌ محصول پیدا نشد.",
        "reply_markup": MAIN_MENU
    }
    # ==============================
# دریافت پیام
# ==============================

def handle_message(message):

    text = message.get("text", "").strip()

    # دستور شروع
    if text == "/start":
        return handle_start()

    # راهنما
    if text == "/help":
        return {
            "text":
            "📚 راهنمای ربات\n\n"
            "از دکمه‌های شیشه‌ای برای انتخاب محصول استفاده کنید.",
            "reply_markup": MAIN_MENU
        }

    # سایر پیام‌ها
    return {
        "text":
        "❗ لطفاً از دکمه‌های ربات استفاده کنید.",
        "reply_markup": MAIN_MENU
    }


# ==============================
# پردازش Callback کامل
# ==============================

def process_callback(callback):

    callback_id = callback["id"]

    message = callback["message"]

    chat_id = message["chat"]["id"]

    message_id = message["message_id"]

    callback_data = callback["data"]

    response = handle_callback(callback_data)

    return {
        "callback_id": callback_id,
        "chat_id": chat_id,
        "message_id": message_id,
        "text": response["text"],
        "reply_markup": response["reply_markup"]
    }
    return {
    "text": """🇺🇸 گیفت کارت Xbox آمریکا

⚠️ لطفاً قبل از خرید موارد زیر را با دقت مطالعه کنید.

• ریجن اکانت Microsoft باید آمریکا باشد.
• گیفت کارت فقط روی اکانت آمریکا قابل استفاده است.

💳 لطفاً مبلغ موردنظر را انتخاب کنید.""",
    "reply_markup": XBOX_US_MENU
}
    return {
    "text": """🇹🇷 گیفت کارت Xbox ترکیه

⚠️ لطفاً قبل از خرید موارد زیر را با دقت مطالعه کنید.

• ریجن اکانت Microsoft باید ترکیه باشد.
• سرور و ریجن اکانت هر دو باید ترکیه باشند.
• برای خرید آیتم داخل Xbox نیازی به IP واقعی ترکیه نیست.

💳 لطفاً مبلغ موردنظر را انتخاب کنید.""",
    "reply_markup": XBOX_TR_MENU
}
# ==============================
# پردازش Message کامل
# ==============================

def process_message(message):

    chat_id = message["chat"]["id"]

    response = handle_message(message)

    return {
        "chat_id": chat_id,
        "text": response["text"],
        "reply_markup": response["reply_markup"]
    }
def process_update(update):

    if "message" in update:
        return {
            "type": "message",
            "data": process_message(update["message"])
        }

    if "callback_query" in update:
        return {
            "type": "callback",
            "data": process_callback(update["callback_query"])
        }

    return None
__all__ = [
    "process_update",
    "process_message",
    "process_callback",
    "handle_start",
    "handle_message",
    "handle_callback"
]