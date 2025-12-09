from aiogram.types import CallbackQuery, Message, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.context import FSMContext
import states
from aiogram.types import Message
import keyboards
import data
dp = Dispatcher()

async def handle_order(message: Message, state: FSMContext, product_name: str, product_key: str, price: int):
    await message.delete()
    await state.set_state(states.Narxlarni_saqla.son)
    await state.update_data({product_key: 1})
    data1 = await state.get_data()
    buyurtma = data1[product_key]
    matn = f"""
🥟 <b>{product_name}</b>\n
Narxi: {price} so'm\n
Soni: {buyurtma} ta\n
<b>Jami:</b> {buyurtma} × {price} = {buyurtma * price} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi=product_key.split('_')[-1])
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')

async def somsa_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Somsa", "buyurtma_somsa", 5000)

async def shashlik_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Gʻijduvon Shashlik", "buyurtma_shashlik", 5000)

async def jiz_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Jiz", "buyurtma_jiz", 5000)

async def tushonka_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Tushonka", "buyurtma_tushonka", 5000)

async def tovuq_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Tovuq", "buyurtma_tovuq", 5000)

async def ichimliklar_zayavka(message: Message, state: FSMContext):
    await handle_order(message, state, "Ichimliklar", "buyurtma_ichimliklar", 5000)


async def plus_edit(callback_data: CallbackQuery, state: FSMContext):
    data_v = callback_data.data.split('-')
    product_key = f'buyurtma_{data_v[-1]}'
    data1 = await state.get_data()
    buyurtma = data1[product_key] + 1
    await update_order(callback_data, state, product_key, buyurtma)

async def minus_edit(callback_data: CallbackQuery, state: FSMContext):
    data_v = callback_data.data.split('-')
    product_key = f'buyurtma_{data_v[-1]}'
    data1 = await state.get_data()
    buyurtma = data1[product_key] - 1
    if buyurtma < 1:
        buyurtma = 1
    await update_order(callback_data, state, product_key, buyurtma)

async def update_order(callback_data: CallbackQuery, state: FSMContext, product_key: str, buyurtma: int):
    await state.update_data({product_key: buyurtma})
    product_name = product_key.split('_')[1].capitalize()
    price = 5000  # Assume price is static
    matn = f"""
🥟 <b>{product_name}</b>\n
Narxi: {price} so'm\n
Soni: {buyurtma} ta\n
<b>Jami:</b> {buyurtma} × {price} = {buyurtma * price} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi=product_key.split('_')[-1])
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')










