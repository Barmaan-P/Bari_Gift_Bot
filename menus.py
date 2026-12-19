# ==============================
# menus.py
# ==============================

# ==============================
# منوی اصلی
# ==============================

MAIN_MENU = {
    "inline_keyboard": [
        [{"text": "🎮 گیفت کارت پلی‌استیشن", "callback_data": "playstation"}],
        [{"text": "🎫 گیفت کارت فورتنایت", "callback_data": "fortnite"}],
        [{"text": "💳 گیفت کارت روبلاکس", "callback_data": "roblox"}],
        [{"text": "🍎 گیفت کارت اپل", "callback_data": "itunes"}],
        [{"text": "💻 گیفت کارت مایکروسافت", "callback_data": "microsoft"}],
        [{"text": "🟢 گیفت کارت ایکس‌باکس", "callback_data": "xbox"}],
        [{"text": "🎵 گیفت کارت اسپاتیفای", "callback_data": "spotify"}]
    ]
}
# ==============================
# دکمه بازگشت
# ==============================

BACK_BUTTON = {
    "inline_keyboard": [
        [
            {
                "text": "🔙 بازگشت",
                "callback_data": "back_main"
            }
        ]
    ]
}


# ==============================
# منوی انتخاب ریجن پلی‌استیشن
# ==============================

PLAYSTATION_REGION_MENU = {
    "inline_keyboard": [
        [
            {
                "text": "🇺🇸 آمریکا",
                "callback_data": "ps_usa"
            }
        ],
        [
            {
                "text": "🇹🇷 ترکیه",
                "callback_data": "ps_turkey"
            }
        ],
        [
            {
                "text": "🔙 بازگشت",
                "callback_data": "back_main"
            }
        ]
    ]
}
# ==============================
# مبلغ‌های پلی‌استیشن آمریکا
# ==============================

PS_USA_MENU = {
    "inline_keyboard": [
        [
            {
                "text": "10$",
                "callback_data": "ps_usa_10"
            }
        ],
        [
            {
                "text": "25$",
                "callback_data": "ps_usa_25"
            }
        ],
        [
            {
                "text": "50$",
                "callback_data": "ps_usa_50"
            }
        ],
        [
            {
                "text": "100$",
                "callback_data": "ps_usa_100"
            }
        ],
        [
            {
                "text": "🔙 بازگشت",
                "callback_data": "playstation"
            }
        ]
    ]
}
# ==============================
# مبلغ‌های پلی‌استیشن ترکیه
# ==============================

PS_TURKEY_MENU = {
    "inline_keyboard": [
        [{"text": "100₺", "callback_data": "ps_tr_100"}],
        [{"text": "250₺", "callback_data": "ps_tr_250"}],
        [{"text": "500₺", "callback_data": "ps_tr_500"}],
        [{"text": "750₺", "callback_data": "ps_tr_750"}],
        [{"text": "1000₺", "callback_data": "ps_tr_1000"}],
        [{"text": "1500₺", "callback_data": "ps_tr_1500"}],
        [{"text": "2000₺", "callback_data": "ps_tr_2000"}],
        [{"text": "2500₺", "callback_data": "ps_tr_2500"}],
        [{"text": "3000₺", "callback_data": "ps_tr_3000"}],
        [{"text": "4000₺", "callback_data": "ps_tr_4000"}],
        [{"text": "4500₺", "callback_data": "ps_tr_4500"}],
        [{"text": "5000₺", "callback_data": "ps_tr_5000"}],
        [{"text": "🔙 بازگشت", "callback_data": "playstation"}]
    ]
}
FORTNITE_MENU = {
    "inline_keyboard": [
        [{"text": "15$", "callback_data": "fn_15"}],
        [{"text": "25$", "callback_data": "fn_25"}],
        [{"text": "30$", "callback_data": "fn_30"}],
        [{"text": "50$", "callback_data": "fn_50"}],
        [{"text": "75$", "callback_data": "fn_75"}],
        [{"text": "100$", "callback_data": "fn_100"}],
        [{"text": "150$", "callback_data": "fn_150"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}
ROBLOX_MENU = {
    "inline_keyboard": [
        [{"text": "10$", "callback_data": "rb_10"}],
        [{"text": "15$", "callback_data": "rb_15"}],
        [{"text": "20$", "callback_data": "rb_20"}],
        [{"text": "25$", "callback_data": "rb_25"}],
        [{"text": "30$", "callback_data": "rb_30"}],
        [{"text": "40$", "callback_data": "rb_40"}],
        [{"text": "50$", "callback_data": "rb_50"}],
        [{"text": "60$", "callback_data": "rb_60"}],
        [{"text": "70$", "callback_data": "rb_70"}],
        [{"text": "80$", "callback_data": "rb_80"}],
        [{"text": "90$", "callback_data": "rb_90"}],
        [{"text": "100$", "callback_data": "rb_100"}],
        [{"text": "200$", "callback_data": "rb_200"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}
SPOTIFY_MENU = {
    "inline_keyboard": [
        [{"text": "1 ماهه", "callback_data": "sp_1"}],
        [{"text": "3 ماهه", "callback_data": "sp_3"}],
        [{"text": "6 ماهه", "callback_data": "sp_6"}],
        [{"text": "12 ماهه", "callback_data": "sp_12"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}
APPLE_REGION_MENU = {
    "inline_keyboard": [
        [{"text": "🇺🇸 آمریکا", "callback_data": "apple_us"}],
        [{"text": "🇹🇷 ترکیه", "callback_data": "apple_tr"}],
        [{"text": "🇨🇦 کانادا", "callback_data": "apple_ca"}],
        [{"text": "🇫🇷 فرانسه", "callback_data": "apple_fr"}],
        [{"text": "🇸🇪 سوئد", "callback_data": "apple_se"}],
        [{"text": "🇨🇭 سوئیس", "callback_data": "apple_ch"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}
APPLE_TR_MENU = {
    "inline_keyboard": [
        [{"text": "25₺", "callback_data": "apple_tr_25"}],
        [{"text": "50₺", "callback_data": "apple_tr_50"}],
        [{"text": "100₺", "callback_data": "apple_tr_100"}],
        [{"text": "250₺", "callback_data": "apple_tr_250"}],
        [{"text": "500₺", "callback_data": "apple_tr_500"}],
        [{"text": "1000₺", "callback_data": "apple_tr_1000"}],
        [{"text": "2000₺", "callback_data": "apple_tr_2000"}],
        [{"text": "🔙 بازگشت", "callback_data": "itunes"}]
    ]
}
APPLE_CH_MENU = {
    "inline_keyboard": [
        [{"text": "10 CHF", "callback_data": "apple_ch_10"}],
        [{"text": "20 CHF", "callback_data": "apple_ch_20"}],
        [{"text": "🔙 بازگشت", "callback_data": "itunes"}]
    ]
}
# ==============================
# Xbox Region Menu
# ==============================

XBOX_REGION_MENU = {
    "inline_keyboard": [
        [{"text": "🇺🇸 آمریکا", "callback_data": "xbox_us"}],
        [{"text": "🇹🇷 ترکیه", "callback_data": "xbox_tr"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}

# ==============================
# Xbox USA Menu
# ==============================

XBOX_US_MENU = {
    "inline_keyboard": [
        [{"text": "10$", "callback_data": "xbox_us_10"}],
        [{"text": "25$", "callback_data": "xbox_us_25"}],
        [{"text": "50$", "callback_data": "xbox_us_50"}],
        [{"text": "100$", "callback_data": "xbox_us_100"}],
        [{"text": "🔙 بازگشت", "callback_data": "xbox"}]
    ]
}

# ==============================
# Xbox Turkey Menu
# ==============================

XBOX_TR_MENU = {
    "inline_keyboard": [
        [{"text": "100₺", "callback_data": "xbox_tr_100"}],
        [{"text": "250₺", "callback_data": "xbox_tr_250"}],
        [{"text": "500₺", "callback_data": "xbox_tr_500"}],
        [{"text": "1000₺", "callback_data": "xbox_tr_1000"}],
        [{"text": "🔙 بازگشت", "callback_data": "xbox"}]
    ]
}
MICROSOFT_REGION_MENU = {
    "inline_keyboard": [
        [{"text": "🇺🇸 آمریکا", "callback_data": "ms_us"}],
        [{"text": "🇹🇷 ترکیه", "callback_data": "ms_tr"}],
        [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
    ]
}
MICROSOFT_US_MENU = {
    "inline_keyboard": [
        [{"text": "5$", "callback_data": "ms_us_5"}],
        [{"text": "10$", "callback_data": "ms_us_10"}],
        [{"text": "15$", "callback_data": "ms_us_15"}],
        [{"text": "20$", "callback_data": "ms_us_20"}],
        [{"text": "25$", "callback_data": "ms_us_25"}],
        [{"text": "50$", "callback_data": "ms_us_50"}],
        [{"text": "100$", "callback_data": "ms_us_100"}],
        [{"text": "🔙 بازگشت", "callback_data": "microsoft"}]
    ]
}
MICROSOFT_TR_MENU = {
    "inline_keyboard": [
        [{"text": "3000₺", "callback_data": "ms_tr_3000"}],
        [{"text": "🔙 بازگشت", "callback_data": "microsoft"}]
    ]
}