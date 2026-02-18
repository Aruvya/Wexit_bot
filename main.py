import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

from departure import calculate_departure


TOKEN = "8332191487:AAE9sTa1zYiuOX5rQSGRHRvrNX3L7o7FS7A"

bot = Bot(token=TOKEN)
dp = Dispatcher()

users = {}


@dp.message(Command("start"))
async def start(message: Message):

    user_id = message.from_user.id
    users[user_id] = {}

    await message.answer(
        "Привет! Я Wexit 🚗\n\n"
        "Я помогаю определить лучшее время выезда, чтобы избежать пробок.\n\n"
        "Я могу:\n"
        "• рассчитать оптимальное время выезда\n"
        "• учитывать час пик\n"
        "• помочь с маршрутом Дом → Работа\n\n"
        "Для начала настройки напиши адрес ДОМА:"
    )


@dp.message(Command("go"))
async def go(message: Message):

    user_id = message.from_user.id

    if user_id not in users or "home" not in users[user_id] or "work" not in users[user_id]:
        await message.answer(
            "Сначала настройте Дом и Работу через команду /start"
        )
        return

    home = users[user_id]["home"]
    work = users[user_id]["work"]

    departure, arrival, travel_minutes = calculate_departure()

    await message.answer(
        f"Маршрут: {home} → {work}\n\n"
        f"Время поездки: {travel_minutes} минут\n"
        f"Лучшее время выезда: {departure.strftime('%H:%M')}\n"
        f"Ожидаемое прибытие: {arrival.strftime('%H:%M')}"
    )


@dp.message()
async def handle_message(message: Message):

    user_id = message.from_user.id
    text = message.text

    if user_id not in users:
        users[user_id] = {}

    if "home" not in users[user_id]:
        users[user_id]["home"] = text

        await message.answer(
            "Адрес ДОМА сохранён ✅\n\n"
            "Теперь напишите адрес РАБОТЫ:"
        )
        return

    if "work" not in users[user_id]:
        users[user_id]["work"] = text

        await message.answer(
            "Адрес РАБОТЫ сохранён ✅\n\n"
            "Теперь вы можете:\n"
            "• написать /go для расчета Дом → Работа\n"
            "• или написать любой адрес для другого маршрута"
        )
        return

    destination = text

    departure, arrival, travel_minutes = calculate_departure()

    await message.answer(
        f"Маршрут: текущее местоположение → {destination}\n\n"
        f"Время поездки: {travel_minutes} минут\n"
        f"Лучшее время выезда: {departure.strftime('%H:%M')}\n"
        f"Ожидаемое прибытие: {arrival.strftime('%H:%M')}"
    )


async def main():
    print("Wexit запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())