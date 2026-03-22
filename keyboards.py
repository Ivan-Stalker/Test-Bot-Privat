from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup
from config import TARIFFS

def main_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="🔓 Получить доступ", callback_data="buy_access")
    return builder.as_markup()

def tariffs_keyboard():
    builder = InlineKeyboardBuilder()
    for key, val in TARIFFS.items():
        builder.button(text=val["label"], callback_data=f"tariff_{key}")
    builder.adjust(1)
    return builder.as_markup()

def payment_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="💳 Оплатить", callback_data="pay_success")
    builder.button(text="⬅️ Назад", callback_data="buy_access")
    builder.adjust(1)
    return builder.as_markup()

def question_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="❓ Задать вопрос", callback_data="ask_question")
    return builder.as_markup()
