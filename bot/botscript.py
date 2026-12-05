import os
import random
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import Command, CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup

load_dotenv()
token = os.getenv("token")
bot = Bot(token=token)
dp = Dispatcher()


class NumberStates(StatesGroup):
    waiting_count = State()


#1
#
# actions_kb = ReplyKeyboardMarkup(
#     keyboard=[
#         [
#             KeyboardButton(text="привет"),
#             KeyboardButton(text="пока"),
#             KeyboardButton(text="как дела?"),
#         ]
#     ],
#     resize_keyboard=True,
# )
#
#
# @dp.message(CommandStart())
# async def start_cmd(message: Message):
#     await message.answer("выберите действие", reply_markup=actions_kb)
#
#
# @dp.message(F.text == "привет")
# async def hello_btn(message: Message):
#     await message.answer("привет :D")
#
#
# @dp.message(F.text == "пока")
# async def bye_btn(message: Message):
#     await message.answer("пока :(")
#
#
# @dp.message(F.text == "как дела?")
# async def how_are_you_btn(message: Message):
#     await message.answer("нормально")


#2
colors_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="красный"),
            KeyboardButton(text="зелёный"),
            KeyboardButton(text="синий"),
        ]
    ],
    resize_keyboard=True,
)


@dp.message(CommandStart())
async def colors_cmd(message: Message):
    await message.answer("выбери цвет:", reply_markup=colors_kb)

@dp.message(F.text.in_({"красный", "зелёный", "синий"}))
async def color_btn(message: Message):
    await message.answer(f"вы выбрали {message.text}")

#3
@dp.message(Command("numbers"))
async def numbers_cmd(message: Message, state: FSMContext):
    await state.set_state(NumberStates.waiting_count)
    await message.answer("напиши сколько нужно кнопок(например 4)")

@dp.message(NumberStates.waiting_count)
async def get_count(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Напиши просто число, например 4")
        return

    count = int(message.text)
    if count <= 0 or count > 30:
        await message.answer("Число должно быть от 1 до 30")
        return

    builder = ReplyKeyboardBuilder()
    for _ in range(count):
        num = random.randint(1, 100)
        builder.add(KeyboardButton(text=str(num)))
    builder.adjust(2)

    await state.clear()
    await message.answer("Держи кнопки:", reply_markup=builder.as_markup(resize_keyboard=True))

@dp.message(F.text.isdigit())
async def number_btn(message: Message):
    await message.answer(f"вы выбрали число {message.text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())