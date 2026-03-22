from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
import database as db
import keyboards as kb
from config import TARIFFS, CHANNEL_INVITE_LINK

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    if db.is_user_subscribed(message.from_user.id):
        await message.answer(
            f"У тебя уже есть доступ к каналу 👌\n\nВот ссылка:\n{CHANNEL_INVITE_LINK}",
            disable_web_page_preview=True
        )
        return

    await message.answer(
        "Привет 👋\nЗдесь ты можешь получить доступ в приватный канал 🔐\nВыбери подходящий тариф ниже",
        reply_markup=kb.main_keyboard()
    )

@router.callback_query(F.data == "buy_access")
async def process_buy_access(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выбери тариф:",
        reply_markup=kb.tariffs_keyboard()
    )
    await callback.answer()

@router.callback_query(F.data.startswith("tariff_"))
async def process_tariff(callback: CallbackQuery):
    tariff_id = callback.data.replace("tariff_", "")
    tariff = TARIFFS.get(tariff_id)
    
    if not tariff:
        await callback.answer("Ошибка: Тариф не найден", show_alert=True)
        return

    await callback.message.edit_text(
        f"Ты выбрал: {tariff['label']}\n\nДля получения доступа нажми кнопку “Оплатить” 👇",
        reply_markup=kb.payment_keyboard()
    )
    await callback.answer()

@router.callback_query(F.data == "pay_success")
async def process_pay_success(callback: CallbackQuery):
    db.add_user(callback.from_user.id)
    await callback.message.edit_text(
        f"✅ Оплата прошла успешно!\n\nВот твой доступ в приватный канал:\n{CHANNEL_INVITE_LINK}\n\nПриятного просмотра 😏",
        disable_web_page_preview=True
    )
    await callback.answer()

@router.callback_query(F.data == "ask_question")
async def process_ask_question(callback: CallbackQuery):
    await callback.message.answer("Напиши сюда свой вопрос, и тебе ответят 🙂")
    await callback.answer()

@router.message(F.text & ~F.text.startswith("/"))
async def handle_text(message: Message):
    # Если пользователь просто пишет сообщение (симуляция вопроса)
    await message.answer("Спасибо за вопрос! Наш менеджер скоро ответит вам.")
