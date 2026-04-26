import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN", "8752007021:AAHX2vO3P-7ImE5qfeHSg6MlWgorGqLATZQ")
OWNER_ID = int(os.getenv("OWNER_ID", "6930148555"))
PHOTO_PATH = "../photo_2026-04-25_12-26-44.jpg"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())


class ContactState(StatesGroup):
    waiting_message = State()


def main_menu_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="✉️ Написать", callback_data="contact")
    kb.button(text="💻 Услуги", callback_data="services")
    kb.button(text="⚡ Work Team", callback_data="workteam")
    kb.button(text="👤 Профиль", callback_data="profile")
    kb.adjust(2)
    return kb.as_markup()


def back_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="🏠 Меню", callback_data="menu")
    kb.adjust(1)
    return kb.as_markup()


def contact_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="❌ Отмена", callback_data="menu")
    kb.adjust(1)
    return kb.as_markup()


WELCOME_TEXT = (
    "✦ <b>СТЕЛЛАР</b> ✦\n\n"
    "👋 Привет! Я бот для связи со Стелларом\n\n"
    "🔹 ОСИНТЕР\n"
    "🔹 Создатель <b>Work Team</b>\n"
    "🔹 Пишу TG ботов и сайты\n\n"
    "Выбери что тебя интересует 👇"
)


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    photo = FSInputFile(PHOTO_PATH)
    await message.answer_photo(
        photo=photo,
        caption=WELCOME_TEXT,
        parse_mode="HTML",
        reply_markup=main_menu_kb()
    )


@dp.callback_query(F.data == "menu")
async def go_menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    photo = FSInputFile(PHOTO_PATH)
    await call.message.answer_photo(
        photo=photo,
        caption=WELCOME_TEXT,
        parse_mode="HTML",
        reply_markup=main_menu_kb()
    )
    await call.answer()


@dp.callback_query(F.data == "contact")
async def contact(call: CallbackQuery, state: FSMContext):
    await state.set_state(ContactState.waiting_message)
    await call.message.answer(
        "✉️ <b>Написать Стеллару</b>\n\n"
        "Напиши своё сообщение — я передам его напрямую 👇",
        parse_mode="HTML",
        reply_markup=contact_kb()
    )
    await call.answer()


@dp.message(ContactState.waiting_message)
async def forward_message(message: Message, state: FSMContext):
    user = message.from_user
    username = f"@{user.username}" if user.username else "нет юзернейма"
    await bot.send_message(
        OWNER_ID,
        f"📩 <b>Новое сообщение</b>\n\n"
        f"👤 {user.full_name} ({username})\n"
        f"🆔 <code>{user.id}</code>\n\n"
        f"💬 {message.text}",
        parse_mode="HTML"
    )
    await state.clear()
    photo = FSInputFile(PHOTO_PATH)
    await message.answer_photo(
        photo=photo,
        caption="✅ <b>Сообщение отправлено!</b>\n\nСтеллар ответит тебе лично 🔥",
        parse_mode="HTML",
        reply_markup=main_menu_kb()
    )


@dp.callback_query(F.data == "services")
async def services(call: CallbackQuery):
    await call.message.answer(
        "💻 <b>Услуги</b>\n\n"
        "🤖 TG боты любой сложности\n"
        "🌐 Сайты на любых языках\n"
        "🔍 ОСИНТ — поиск информации\n"
        "⚙️ Скрипты и автоматизация\n\n"
        "По вопросам — нажми <b>Написать</b> 👇",
        parse_mode="HTML",
        reply_markup=back_kb()
    )
    await call.answer()


@dp.callback_query(F.data == "workteam")
async def workteam(call: CallbackQuery):
    kb = InlineKeyboardBuilder()
    kb.button(text="⚡ Вступить в Work Team", url="https://t.me/+l6QzG8aX9WxmMTQx")
    kb.button(text="🏠 Меню", callback_data="menu")
    kb.adjust(1)
    await call.message.answer(
        "⚡ <b>Work Team</b>\n\n"
        "Команда разработчиков — набор открыт для всех!\n"
        "Заходи, будем делать крутые проекты вместе 🔥",
        parse_mode="HTML",
        reply_markup=kb.as_markup()
    )
    await call.answer()


@dp.callback_query(F.data == "profile")
async def profile(call: CallbackQuery):
    kb = InlineKeyboardBuilder()
    kb.button(text="📲 Написать в TG", url="https://t.me/StellarXVII")
    kb.button(text="🏠 Меню", callback_data="menu")
    kb.adjust(1)
    photo = FSInputFile(PHOTO_PATH)
    await call.message.answer_photo(
        photo=photo,
        caption=(
            "👤 <b>Стеллар</b> | @StellarXVII\n\n"
            "🔹 ОСИНТЕР\n"
            "🔹 Создатель Work Team\n"
            "🔹 Пишу TG ботов и сайты на любых языках\n"
            "🔹 Набор в команду открыт для всех"
        ),
        parse_mode="HTML",
        reply_markup=kb.as_markup()
    )
    await call.answer()


async def main():
    print("✦ StellarContactBot запущен ✦")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
