from aiogram.types import CallbackQuery, Message, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.context import FSMContext
import states
from aiogram.types import Message
import keyboards
import data
import main
import random
from datetime import datetime
import math
dp = Dispatcher()


async def somsa_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_somsa=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_somsa', 0)
    narxi = int(data.narx_data.get('somsa', 0)) 
    jami = buyurtma * narxi
    matn = f"""
🍽 <b>Somsa</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='somsa')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')



async def non_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_non=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_non', 0)  
    narxi = int(data.narx_data.get('non', 0))
    jami = buyurtma * narxi
    matn = f"""
🥯 <b>Non</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='non')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def minus_edit(callback_data: CallbackQuery, state: FSMContext):
    data_v = callback_data.data.split('-')
    drink_type = data_v[-1]  
    size = data_v[1]  
    data1 = await state.get_data()
    buyurtma_key = f'buyurtma_{drink_type}'
    buyurtma = data1.get(buyurtma_key, 0) - 1
    if buyurtma>0:
        print(size, 'size')
        narx_data = data.narx_data
        tugma = keyboards.tugma(buyurtma=buyurtma, turi=drink_type, size=size)
        print(drink_type, 'drink typpe')
        if drink_type == 'pepsi':
            if size == '1l':
                narxi = int(narx_data.get('pepsi', 0))
                matn = f"""
🥤 <b>Pepsi 1L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            else:
                narxi = int(narx_data.get('pepsi1', 0))
                matn = f"""
🥤 <b>Pepsi 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_pepsi=buyurtma)

        elif drink_type == 'cola':
            if size=='1l':
                narxi = int(narx_data.get('cola', 0))
                matn = f"""
🥤 <b>Coca Cola</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
        """
                await state.update_data(buyurtma_cola=buyurtma)
            else:
                narxi = int(narx_data.get('cola1', 0))
                matn = f"""
🥤 <b>cola 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_cola=buyurtma)

        elif drink_type == 'fanta':
            if size=='1l':

                narxi = int(narx_data.get('fanta', 0))
                matn = f"""
🥤 <b>Fanta 1L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
        """
                await state.update_data(buyurtma_fanta=buyurtma)
            else:
                narxi = int(narx_data.get('fanta1', 0))
                matn = f"""
🥤 <b>Fanta 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_fanta=buyurtma)

        elif drink_type == 'somsa':
            narxi = int(narx_data.get('somsa', 0))
            matn = f"""
🍽 <b>Somsa</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_somsa=buyurtma)

        elif drink_type == 'non':
            narxi = int(narx_data.get('non', 0))
            matn = f"""
🥯 <b>Non</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_non=buyurtma)

        elif drink_type == 'shashlik':
            narxi = int(narx_data.get('shashlik', 0))
            matn = f"""
🍢 <b>Shashlik</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_shashlik=buyurtma)

        elif drink_type == 'jiz':
            narxi = int(narx_data.get('jiz', 0))
            matn = f"""
🍖 <b>Jiz</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_jiz=buyurtma)

        elif drink_type == 'tushonka':
            narxi = int(narx_data.get('tushonka', 0))
            matn = f"""
🥩 <b>Tushonka</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_tushonka=buyurtma)

        elif drink_type == 'tovuq':
            narxi = int(narx_data.get('tovuq', 0))
            matn = f"""
🍗 <b>Tovuq</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_tovuq=buyurtma)

        elif drink_type == 'sok':
            narxi = int(narx_data.get('sok', 0))
            matn = f"""
🍹 <b>Sok</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_sok=buyurtma)

        elif drink_type == 'piyva':
            narxi = int(narx_data.get('piyva', 0))
            matn = f"""
🍻 <b>Piyva</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_piyva=buyurtma)

        elif drink_type == 'aroq':
            if size=='1l':
                narxi = int(narx_data.get('aroq', 0))
                matn = f"""
🥂 <b>Aroq 0,5</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
        """
                await state.update_data(buyurtma_aroq=buyurtma)
            else:
                narxi = int(narx_data.get('aroq7', 0))
                matn = f"""
🥂 <b>Aroq 0,7</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
        """
                await state.update_data(buyurtma_aroq=buyurtma)
        await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')
    else:
        await callback_data.answer(text='eng kam buyurtma 1ta ❗')

async def plus_edit(callback_data: CallbackQuery, state: FSMContext):
    data_v = callback_data.data.split('-')
    drink_type = data_v[-1]  
    size = data_v[1]  
    data1 = await state.get_data()
    buyurtma_key = f'buyurtma_{drink_type}'
    buyurtma = data1.get(buyurtma_key, 0) + 1
    print(size, 'size')
    narx_data = data.narx_data
    tugma = keyboards.tugma(buyurtma=buyurtma, turi=drink_type, size=size)
    print(drink_type, 'drink typpe')
    if drink_type == 'pepsi':
        if size == '1l':
            narxi = int(narx_data.get('pepsi', 0))
            matn = f"""
🥤 <b>Pepsi 1L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        else:
            narxi = int(narx_data.get('pepsi1', 0))
            matn = f"""
🥤 <b>Pepsi 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_pepsi=buyurtma)

    elif drink_type == 'cola':
        if size=='1l':
            narxi = int(narx_data.get('cola', 0))
            matn = f"""
🥤 <b>Coca Cola</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_cola=buyurtma)
        else:
            narxi = int(narx_data.get('cola1', 0))
            matn = f"""
🥤 <b>cola 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_cola=buyurtma)

    elif drink_type == 'fanta':
        if size=='1l':

            narxi = int(narx_data.get('fanta', 0))
            matn = f"""
🥤 <b>Fanta 1L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_fanta=buyurtma)
        else:
            narxi = int(narx_data.get('fanta1', 0))
            matn = f"""
🥤 <b>Fanta 1,5L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_fanta=buyurtma)

    elif drink_type == 'somsa':
        narxi = int(narx_data.get('somsa', 0))
        matn = f"""
🍽 <b>Somsa</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_somsa=buyurtma)

    elif drink_type == 'non':
        narxi = int(narx_data.get('non', 0))
        matn = f"""
🥯 <b>Non</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_non=buyurtma)

    elif drink_type == 'shashlik':
        narxi = int(narx_data.get('shashlik', 0))
        matn = f"""
🍢 <b>Shashlik</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_shashlik=buyurtma)

    elif drink_type == 'jiz':
        narxi = int(narx_data.get('jiz', 0))
        matn = f"""
🍖 <b>Jiz</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_jiz=buyurtma)

    elif drink_type == 'tushonka':
        narxi = int(narx_data.get('tushonka', 0))
        matn = f"""
🥩 <b>Tushonka</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_tushonka=buyurtma)

    elif drink_type == 'tovuq':
        narxi = int(narx_data.get('tovuq', 0))
        matn = f"""
🍗 <b>Tovuq</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_tovuq=buyurtma)

    elif drink_type == 'sok':
        narxi = int(narx_data.get('sok', 0))
        matn = f"""
🍹 <b>Sok</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_sok=buyurtma)

    elif drink_type == 'piyva':
        narxi = int(narx_data.get('piyva', 0))
        matn = f"""
🍻 <b>Piyva</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
        await state.update_data(buyurtma_piyva=buyurtma)

    elif drink_type == 'aroq':
        if size=='1l':
            narxi = int(narx_data.get('aroq', 0))
            matn = f"""
🥂 <b>Aroq 0,5</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_aroq=buyurtma)
        else:
            narxi = int(narx_data.get('aroq7', 0))
            matn = f"""
🥂 <b>Aroq 0,7</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
    """
            await state.update_data(buyurtma_aroq=buyurtma)
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')


async def save_savatcha(callback_data: CallbackQuery, state: FSMContext):
    await callback_data.message.delete()

    data_v = callback_data.data.split('-')
    print(data_v, 'data malumotlari')
    item_name = data_v[-1]
    data1 = await state.get_data()
    if item_name in ['fanta', 'pepsi', 'cola']:
        if data_v[-2]=='1l':
            item_name_narx = item_name
        elif data_v[-2]=='1_5l':
            item_name_narx = f"{item_name}1"
    else:
        item_name_narx=item_name


    buyurtma = data1.get(f'buyurtma_{item_name}', 0)
    narxi = int(data.narx_data.get(item_name_narx, 0))  
    umumiy_narx = buyurtma * narxi
    savatcha_data = data1.get('savatcha', {})
    savatcha_data[f'buyurtma_{item_name}'] = {
        'tavsif': f"""🛒 <b>1. {item_name.capitalize()}</b>\n   <i>{buyurtma} ta</i> x {narxi} so'm = <b>{umumiy_narx} so'm</b>""",
        'narxi': narxi,
        'umumiy_narx': umumiy_narx,
        'quantity': buyurtma
    }

    await state.update_data(savatcha=savatcha_data)
    await callback_data.message.answer("✅ Savatga muvaffaqiyatli qo'shildi! \nYana qanday taom tanlamoqchisiz?")

async def savatcha(message: Message, state: FSMContext):
    data1 = await state.get_data()
    savatcha_data = data1.get('savatcha', {})
    items = []
    umumiy_summa = 0

    if not savatcha_data:
        print("Savatcha bo'sh yoki ma'lumotlar noto'g'ri.")
    
    for key, value in savatcha_data.items():
        item_name = key.split('_')[1].capitalize()  
        quantity = value.get('quantity', 0)  
        narxi = value.get('narxi', 0)  
        summa = value.get('umumiy_narx', 0)

        if not quantity or not narxi or not summa:
            print(f"Ma'lumot noto'g'ri yoki bo'sh: {key}, {value}")

        umumiy_summa += summa
        items.append(f"<b>{item_name}</b>\n   {quantity} ta x {narxi} so'm = <b>{summa} so'm</b>")

    if items:
        savat = "\n\n".join(items)
        matn = "🛒 <b>Sizning savatchangizdagi mahsulotlar:</b>\n\n" + savat
        matn += f"\n\n<b>Umumiy summa:</b> {umumiy_summa} so'm"
        data.users[str(message.from_user.id)]['savatcha'] = savat  
    else:
        matn = "🛒 Savatchangiz bo'sh."

    await message.answer(text=matn, parse_mode='HTML', reply_markup=keyboards.savatcha)


async def clear_savatcha(message: Message, state: FSMContext):
    await state.clear()  
    data.users[str(message.from_user.id)]['savatcha'] = {}  
    await message.answer("🛒 Savatchangiz muvaffaqiyatli tozalandi!", parse_mode='HTML', reply_markup=keyboards.mahsulotlar)

async def savatcha_gtv(message: Message, state: FSMContext):
    await state.clear()  
    data.users[str(message.from_user.id)]['savatcha'] = {}  
    await message.answer("Buyurtmalarim bo'lmidan buyurtmangizni tekshirishingiz mumkin", parse_mode='HTML', reply_markup=keyboards.main_menu)


async def buyurtma_berish(message: Message, state: FSMContext):
    await state.set_state(states.Save_buyurtma.nomer)  
    await message.answer(text='Buyurtma berish uchun nomeringizni qoldiring..!', reply_markup=keyboards.nomer)


async def get_location(message: Message, state: FSMContext):
    await state.set_state(states.Save_buyurtma.loc)  
    nomer = message.contact.phone_number  
    await state.update_data(nomer=nomer)   
    await message.answer(text=f'Nomeringiz qabul qilindi: {nomer}')
    await message.answer(text='Buyurtmani yetkazishimiz uchun joylashuvingizni yuboring\n\ntugmadan foydlaning', reply_markup=keyboards.location)


async def send_to_channel(bot: Bot, channel_id: str, text: str, key:int):
    tugma = InlineKeyboardBuilder()
    tugma.button(text=f"Qabul qilish", callback_data=f"{key}-🟠")
    tugma.button(text=f"Jo'natilmoqda", callback_data=f"{key}-🟡")
    tugma.button(text=f"Yetkazildi", callback_data=f"{key}-✅")
    tugma.button(text=f"❌", callback_data=f"{key}-❌")
    tugma.adjust(3)
    tugma = tugma.as_markup()
    try:
        await bot.send_message(chat_id=channel_id, text=text, parse_mode='HTML', reply_markup=tugma)
        print("Xabar kanalga muvaffaqiyatli yuborildi.")
    except Exception as e:
        print(f"Xatolik yuz berdi: {str(e)}")

async def get_kanal(callback_data:CallbackQuery):
    await callback_data.answer(text='test ✅')



async def tasdiqla(message: Message, bot: Bot, state: FSMContext):
    user_data = await state.get_data()
    random_order_id = str(random.randint(100000, 999999))  
    user_id = str(message.from_user.id)
    current_cart = user_data.get('savatcha', {})  
    if not current_cart:
        await message.answer("Savatchangiz bo'sh. Buyurtma berish uchun avval savatchaga mahsulot qo'shing.")
        return
    
    user_info = data.users.get(user_id, {})
    user_name = user_info.get('name', 'Noma\'lum')
    user_phone = user_info.get('nomer', 'Noma\'lum')

    user_location = message.location
    latitude = user_location.latitude
    longitude = user_location.longitude
    print(longitude, 'long')
    print(latitude, 'latit')
    
    nearest_location, distance = data.eng_yaqin_joyni_topish(latitude, longitude, data.bazadagi_joylar)
    masofa = float(f"{distance:.2f}")
    if masofa<21000:
        yax_km = math.ceil(masofa / 1000)
        price = 8000
        if yax_km > 3:
            farq = yax_km - 3  
            qoshimcha_narx = farq * 1500  
            jami_narx = price + qoshimcha_narx
            buyurtmachi_matn = f"Buyurtma narxi {jami_narx} so'm"
        else:
            buyurtmachi_matn = f"Buyurtma narxi {price} so'm"

        if user_id not in data.users:
            data.users[user_id] = {'buyurtmalar': {}}

        data.users[user_id]['buyurtmalar'][random_order_id] = {
            'order_id': random_order_id,
            'details': current_cart
        }

        matn = (
            f"🛒 <b>Buyurtma ID:</b> {random_order_id}\n"
            f"👤 <b>Buyurtmachi:</b> {user_name}\n"
            f"📞 <b>Telefon:</b> {user_phone}\n\n"
            "📋 <b>Buyurtma tafsilotlari:</b>\n\n"
        )
        umumiy = 0
        for item_key, item_info in current_cart.items():
            ovqat_nomi = item_key.split('_')[1].capitalize()  
            narxi = item_info.get('narxi', 'Noma\'lum')
            miqdori = item_info.get('quantity', 'Noma\'lum')
            jami = int(narxi) * int(miqdori)
            umumiy +=jami
            matn += (
                f"🍽 <b>{ovqat_nomi}</b>\n"
                f"💰 Narxi: {narxi} so'm\n"
                f"🔢 Soni: {miqdori} ta\n"
                f"📊 <b>Jami:</b> {miqdori} × {narxi} = {jami} so'm\n"
                f"---------------------------\n"
            )
        matnku = f"\n Masofa: {masofa} metr"
        matn+=f"{matnku}\n{buyurtmachi_matn}"
        channel_id = "-1003403172947"  
        
        await send_to_channel(bot, channel_id, matn, key=random_order_id)
        await bot.copy_message(chat_id=channel_id, from_chat_id=message.chat.id, message_id=message.message_id)
        await message.answer(text=f'Buyurtmangiz tez orada yetkaziladi..\n\n{buyurtmachi_matn}, uzoqlik {matnku}')
        await savatcha_gtv(message, state)
    else:
        await message.answer(text=f'{masofa} bizda bu uzoqlikda dastavka hizmatimiz mavjud emas ❌')
  

async def shashlik_zayavka(message:Message, state:FSMContext):
    await message.delete()
    await state.update_data(buyurtma_shashlik=1)
    data1 = await state.get_data()
    buyurtma = data1['buyurtma_shashlik']
    narxi = int(data.narx_data['shashlik'])
    print(narxi, 'shashlik narxi')
    matn = f"""
🍢 <b>Shashlik</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
📊 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='shashlik')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def jiz_zayavka(message:Message, state:FSMContext):
    await message.delete()
    await state.update_data(buyurtma_jiz=1)
    data1 = await state.get_data()
    buyurtma = data1['buyurtma_jiz']
    narxi = int(data.narx_data['jiz'])
    matn = f"""
🍖 <b>Jiz</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
📊 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='jiz')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def tushonka_zayavka(message:Message, state:FSMContext):
    await message.delete()
    await state.update_data(buyurtma_tushonka=1)
    data1 = await state.get_data()
    buyurtma = data1['buyurtma_tushonka']
    narxi = int(data.narx_data['tushonka'])
    matn = f"""
🥩 <b>Tushonka</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='tushonka')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def Tovuq_zayavka(message:Message, state:FSMContext):
    await message.delete()
    await state.update_data(buyurtma_tovuq=1)
    data1 = await state.get_data()
    buyurtma = data1['buyurtma_tovuq']
    narxi = int(data.narx_data['tovuq'])
    matn = f"""
🍗 <b>Tovuq</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {buyurtma * narxi} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='tovuq')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def Ichimliklar_zayavka(message:Message, state:FSMContext):
    await message.answer(text='nima olmoqchisiz', reply_markup=keyboards.ichimliklar, parse_mode='HTML')


async def buyurtmalarim(message: Message):
    user_id = str(message.from_user.id)
    buyurtmalar = data.users[user_id].get('buyurtmalar', {})

    if not buyurtmalar:
        await message.answer(text="Siz hali hech qanday buyurtma bermagansiz.")
        return

    matn = "Sizning buyurtmalaringiz:\n\n"
    
    for order_id, order_info in buyurtmalar.items():
        if isinstance(order_info, dict):  
            items_details = order_info.get('details', {})
            
            matn += f"￣￣￣￣￣￣￣￣￣￣￣￣\n\n📦 <b>Buyurtma ID:</b> {order_id}\n"
            
            for item_key, item_info in items_details.items():
                tavsif = item_info.get('tavsif', 'Noma\'lum')
                narxi = item_info.get('narxi', 'Noma\'lum')
                miqdori = item_info.get('quantity', 'Noma\'lum')

                matn += (
                    f"🍽 <b>Ovqat:</b> {item_key.split('_')[1].capitalize()}\n"  
                    f"💰 <b>Narxi:</b> {narxi} so'm\n"
                    f"🔢 <b>Miqdori:</b> {miqdori} ta\n"
                    f"🛒 <b>Jami narxi:</b> {float(narxi)*float(miqdori)} so'm\n"
                    f"- - - - - - - - - - - -\n"
                )
        else:
            matn += f"📦 <b>Buyurtma ID:</b> {order_id}\n"
            matn += f"{order_info}\n"
            matn += "⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆\n"

    await message.answer(text=matn, parse_mode='HTML')




async def gtv(callback_data: CallbackQuery, state: FSMContext, bot: Bot):
    order_id = callback_data.data.split('-')[0]
    
    if order_id.isdigit():
        found = False  
        
        for user_id, user_data in data.users.items():
            buyurtmalar = user_data.get('buyurtmalar', {})

            if order_id in buyurtmalar:
                found = True
                
                await callback_data.answer(f"Buyurtma {order_id} yetkazildi va o'chirildi.", show_alert=True)
                
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                matn = (
                    f"✅ <b>Buyurtmangiz topshirildi!</b>\n\n"
                    f"Biz bilan bo'lganingiz uchun rahmat! 😊\n\n"
                    f"📦 <b>Buyurtma ID:</b> {order_id}\n\n"
                    f"🕒 Buyurtma yetkazildi: {current_time}\n\n"
                    f"Agar sizga xizmatimiz yoqqan bo'lsa, yana buyurtma berishingiz mumkin! "
                    f"Biz har doim sizga xizmat qilishdan mamnunmiz.\n\n"
                    f"🔄 <b>Yangi buyurtma berish uchun /start ni bosing.</b>"
                )

                await bot.send_message(chat_id=user_id, text=matn, parse_mode='HTML')
                del buyurtmalar[order_id]
                data.users[user_id]['buyurtmalar'] = buyurtmalar
                
                break  
        
        await state.clear()
        if not found:
            await callback_data.answer(f"Buyurtma {order_id} hech qaysi foydalanuvchida topilmadi yoki allaqachon o'chirilgan.", show_alert=True)
            
    else:
        await callback_data.answer(text='❌ Xato\nBuyurtma ID-si kiritilsin')


async def qabul_qilindi(callback_data: CallbackQuery, state: FSMContext, bot: Bot):
    order_id = callback_data.data.split('-')[0]
    
    if order_id.isdigit():
        found = False  
        
        for user_id, user_data in data.users.items():
            buyurtmalar = user_data.get('buyurtmalar', {})

            if order_id in buyurtmalar:
                found = True
                
                await callback_data.answer(f"Buyurtma {order_id} qabul qilinganligi haqida habar jo'natildi ✅", show_alert=True)
                
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                matn = (
    f"✅ <b>Buyurtmangiz qabul qilindi va tayyorlanmoqda!</b>\n\n"
    f"Biz bilan bo'lganingiz uchun rahmat! 😊\n\n"
    f"📦 <b>Buyurtma ID:</b> {order_id}\n\n"
    f"🕒 Buyurtma tayyorlanmoqda: {current_time}\n\n"
    f"Tez orada buyurtmangiz jo'natiladi. Biz har doim sizga xizmat qilishdan mamnunmiz.\n\n"
)

                await bot.send_message(chat_id=user_id, text=matn, parse_mode='HTML')

                
                break  
        
        await state.clear()
        if not found:
            await callback_data.answer(f"Buyurtma {order_id} hech qaysi foydalanuvchida topilmadi yoki allaqachon o'chirilgan.", show_alert=True)
            
    else:
        await callback_data.answer(text='❌ Xato\nBuyurtma ID-si kiritilsin', show_alert=True)


async def jonatilmoqda(callback_data: CallbackQuery, state: FSMContext, bot: Bot):
    order_id = callback_data.data.split('-')[0]
    
    if order_id.isdigit():
        found = False  
        
        for user_id, user_data in data.users.items():
            buyurtmalar = user_data.get('buyurtmalar', {})

            if order_id in buyurtmalar:
                found = True
                  
                await callback_data.answer(f"Buyurtma {order_id} Yo'lga chiqarilganligi haqida habar jo'natildi", show_alert=True)
                
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                matn =  (
    f"🚚 <b>Buyurtmangiz jo'natilmoqda!</b>\n\n"
    f"Biz bilan bo'lganingiz uchun rahmat! 😊\n\n"
    f"📦 <b>Buyurtma ID:</b> {order_id}\n\n"
    f"🕒 Buyurtma jo'natilgan vaqti: {current_time}\n\n"
    f"Buyurtmangiz yaqin orada yetib boradi. Biz har doim sizga xizmat qilishdan mamnunmiz.\n\n"
)
                await bot.send_message(chat_id=user_id, text=matn, parse_mode='HTML')
                
                break  
        
        await state.clear()
        if not found:
            await callback_data.answer(f"Buyurtma {order_id} hech qaysi foydalanuvchida topilmadi yoki allaqachon o'chirilgan.", show_alert=True)
            
    else:
        await callback_data.answer(text='❌ Xato\nBuyurtma ID-si kiritilsin', show_alert=True)



async def bekor_qilish(callback_data: CallbackQuery, state: FSMContext, bot: Bot):
    order_id = callback_data.data.split('-')[0]
    
    if order_id.isdigit():
        found = False  
        
        for user_id, user_data in data.users.items():
            buyurtmalar = user_data.get('buyurtmalar', {})

            if order_id in buyurtmalar:
                found = True
                
                await callback_data.answer(f"Buyurtma {order_id} yetkazildi va o'chirildi.", show_alert=True)
                
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                matn = matn_bekor_qilindi = (
    f"❌ <b>Uzr so'raymiz, buyurtmangiz bekor qilindi.</b>\n\n"
    f"📦 <b>Buyurtma ID:</b> {order_id}\n\n"
    f"Bu bekor qilinishning sababi:\n"
    f"🔹 Buyurtma tugagan yoki\n"
    f"🔹 Texnik muammo.\n\n"
    f"📞 Agar savollaringiz bo'lsa, operator bilan bog'laning."
)


                await bot.send_message(chat_id=user_id, text=matn, parse_mode='HTML')
                del buyurtmalar[order_id]
                data.users[user_id]['buyurtmalar'] = buyurtmalar
                
                break  
        
        await state.clear()
        if not found:
            await callback_data.answer(f"Buyurtma {order_id} hech qaysi foydalanuvchida topilmadi yoki allaqachon o'chirilgan.", show_alert=True)
            
    else:
        await callback_data.answer(text='❌ Xato\nBuyurtma ID-si kiritilsin')

#ichimliklar bo'limi uchun
#ichimliklar bo'limi uchun
#ichimliklar bo'limi uchun 


async def pepsi_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_pepsi=1)
    
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_pepsi', 0)
    narx_data = data.narx_data # narx_data ni state'dan olamiz
    narxi = int(narx_data.get('pepsi', 0))

    jami = buyurtma * narxi

    matn = f"""
🥤 <b>Pepsi</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='pepsi', size='1l')  # default size 1l qilib qo'yamiz
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')

async def pepsi_zayavka_l(callback_data: CallbackQuery, state: FSMContext):
    await state.update_data(buyurtma_pepsi=1)
    data_v = callback_data.data.split('-')
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_pepsi', 0)
    narx_data = data.narx_data 
    
    if data_v[0] == '1l':
        narxi = int(narx_data.get('pepsi', 0))

        jami = buyurtma * narxi

        matn = f"""
🥤 <b>Pepsi 1 L </b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='pepsi', size=data_v[0])
    else:
        narxi = int(narx_data.get('pepsi1', 0))

        jami = buyurtma * narxi

        matn = f"""
🥤 <b>Pepsi 1,5 l</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='pepsi', size=data_v[0])
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')




async def cola_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_cola=1)
    
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_cola', 0)
    narx_data = data.narx_data 
    narxi = int(narx_data.get('cola', 0))

    jami = buyurtma * narxi

    matn = f"""
🥤 <b>Coca Cola 1 L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='cola', size='1l')  
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')

async def cola_zayavka_l(callback_data: CallbackQuery, state: FSMContext):
    await state.update_data(buyurtma_cola=1)
    data_v = callback_data.data.split('-')
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_cola', 0)
    narx_data = data.narx_data 
    
    if data_v[0] == '1l':
        narxi = int(narx_data.get('cola', 0))
        jami = buyurtma * narxi

        matn = f"""
🥤 <b>Coca Cola 1 L </b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='cola', size=data_v[0])
    else:
        narxi = int(narx_data.get('cola1', 0))
        jami = buyurtma * narxi
        matn = f"""
🥤 <b>Coca Cola 1,5 l</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='cola', size=data_v[0])
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')


async def fanta_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_fanta=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_fanta', 0)
    narx_data = data.narx_data 
    narxi = int(narx_data.get('fanta', 0))
    jami = buyurtma * narxi
    matn = f"""
🥤 <b>Fanta 1L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='fanta', size='1l')  
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')

async def fanta_zayavka_l(callback_data: CallbackQuery, state: FSMContext):
    await state.update_data(buyurtma_fanta=1)
    data_v = callback_data.data.split('-')
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_fanta', 0)
    narx_data = data.narx_data 
    
    if data_v[0] == '1l':
        narxi = int(narx_data.get('fanta', 0))
        jami = buyurtma * narxi
        matn = f"""
🥤 <b>Fanta 1 L </b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='fanta', size=data_v[0])
    else:
        narxi = int(narx_data.get('fanta1', 0))

        jami = buyurtma * narxi

        matn = f"""
🥤 <b>Fanta 1,5 L</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='fanta', size=data_v[0])
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')


async def sok_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_sok=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_sok', 0)  
    narxi = int(data.narx_data.get('sok', 0))
    jami = buyurtma * narxi

    matn = f"""
🍹 <b>Sok</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='sok')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')


async def piyva_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_piyva=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_piyva', 0)  
    narxi = int(data.narx_data.get('piyva', 0))
    jami = buyurtma * narxi
    matn = f"""
🍻 <b>Piyva</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='piyva')
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')



async def aroq_zayavka(message: Message, state: FSMContext):
    await message.delete()  
    await state.update_data(buyurtma_aroq=1)
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_aroq', 0)
    narx_data = data.narx_data 
    narxi = int(narx_data.get('aroq', 0))
    jami = buyurtma * narxi
    matn = f"""
🥂 <b>Aroq 0,5</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
    tugma = keyboards.tugma(buyurtma, turi='aroq', size='1l')  
    await message.answer(text=matn, reply_markup=tugma, parse_mode='HTML')

async def aroq_zayavka_l(callback_data: CallbackQuery, state: FSMContext):
    await state.update_data(buyurtma_aroq=1)
    data_v = callback_data.data.split('-')
    data1 = await state.get_data()
    buyurtma = data1.get('buyurtma_aroq', 0)
    narx_data = data.narx_data 
    
    if data_v[0] == '1l':
        narxi = int(narx_data.get('aroq', 0))
        jami = buyurtma * narxi
        matn = f"""
🥂 <b>Aroq 0,5</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='aroq', size=data_v[0])
    else:
        narxi = int(narx_data.get('aroq7', 0))

        jami = buyurtma * narxi

        matn = f"""
🥂 <b>Aroq 0,7</b>\n
💰 Narxi: {narxi} so'm\n
🔢 Soni: {buyurtma} ta\n
💎 <b>Jami:</b> {buyurtma} × {narxi} = {jami} so'm
"""
        tugma = keyboards.tugma(buyurtma, turi='aroq', size=data_v[0])
    await callback_data.message.edit_text(text=matn, reply_markup=tugma, parse_mode='HTML')



