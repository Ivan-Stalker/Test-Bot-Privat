import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_INVITE_LINK = os.getenv("CHANNEL_INVITE_LINK", "https://t.me/example_channel")

# Тарифы
TARIFFS = {
    "month_1": {"label": "💎 1 месяц — 990 ₽", "price": 990, "duration": "1 месяц"},
    "month_3": {"label": "💎 3 месяца — 2490 ₽", "price": 2490, "duration": "3 месяца"},
    "forever": {"label": "💎 Навсегда — 4990 ₽", "price": 4990, "duration": "Навсегда"},
}
