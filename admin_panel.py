from aiogram import Bot
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
import data
from aiogram.fsm.context import FSMContext
import states
from aiogram.methods.set_message_reaction import SetMessageReaction
from datetime import datetime
import asyncio
import keyboards
import main

async def add_admin(message:Message, state:FSMContext):
    tugma = InlineKeyboardBuilder()
    tugma.button(text='◀️ Orqaga', callback_data='orqaaa')
    tugma = tugma.as_markup()
    if str(message.from_user.id) in main.adminlar:
        
        await message.answer(text='ID : kiriting!', reply_markup=tugma)
        await state.set_state(states.add_Ad.ID_add)
    else:
        await message.answer(text='❌')

async def bekor_qilish(callback_data:CallbackQuery, state:FSMContext):
    await state.clear()
    await callback_data.message.answer(text='bekor qilindi', reply_markup=keyboards.admin_uch)

async def add(message:Message, state:FSMContext, bot:Bot):
    id = message.text
    if id.isdigit():
        main.adminlar.append(str(id))
        await message.answer(text=f'ID:<a href="tg://user?id={id}">{id}</a> admin ✅', parse_mode='HTML')
        await bot.send_message(chat_id=int(id), text="<b>Lavozimingiz oshirildi daraja</b> : <i>Admin</i>", parse_mode='HTML')
    else:
        await message.answer(text='❌')







inline_admin_menu = InlineKeyboardBuilder()

inline_admin_menu.button(text='🍽 Somsa', callback_data='somsa-@')
inline_admin_menu.button(text='🍢 Shashlik Gʻijduvon', callback_data='shashlik-@')
inline_admin_menu.button(text='🔥 Jiz', callback_data='jiz-@')
inline_admin_menu.button(text='🥫 Tushonka', callback_data='tushonka-@')
inline_admin_menu.button(text='🍗 Tovuq', callback_data='tovuq-@')
inline_admin_menu.button(text='🥯 Non', callback_data='non-@')
inline_admin_menu.button(text='Pepsi 1L', callback_data='pepsi-@')
inline_admin_menu.button(text='Pepsi 1,5L', callback_data='pepsi1-@')
inline_admin_menu.button(text='Coca Cola 1L', callback_data='cola-@')
inline_admin_menu.button(text='Coca Cola 1,5L', callback_data='cola1-@')
inline_admin_menu.button(text='Fanta 1L', callback_data='fanta-@')
inline_admin_menu.button(text='Fanta 1,5L', callback_data='fanta1-@')
inline_admin_menu.button(text='Sok', callback_data='sok-@')
inline_admin_menu.button(text='Piyva', callback_data='piyva-@')
inline_admin_menu.button(text='Aroq 0,5', callback_data='aroq-@')
inline_admin_menu.button(text='Aroq 0,7', callback_data='aroq7-@')
inline_admin_menu.button(text='Narxlar', callback_data='narxlar')
inline_admin_menu.button(text='Operator', callback_data='operator')
inline_admin_menu.adjust(2)
inline_admin_menu = inline_admin_menu.as_markup()

async def admin_uc(message:Message):
    tek = message.from_user.id
    if str(tek) in main.adminlar:
        await message.answer(text='Kerakli bo\'limni tanlang\n🅐🅓🅜🅘🅝 admin qo\'shish uchun\nNarxlar Narxlarni o\'zgartirish', reply_markup=keyboards.admin_uch)
    else:
        await message.answer(text='siz admin emassiz ❌')
        
async def admin_menu(message:Message):
    tek = message.from_user.id
    if str(tek) in main.adminlar:
        await message.answer(text='Admin panel\n\nkerakli bo\'limni tanlang', reply_markup=inline_admin_menu)
    else:
        await message.answer('Siz admin emassiz ❌')

async def inline_admin_menu_await(callback_data:CallbackQuery):
    await callback_data.message.delete()
    await callback_data.message.answer(text='Admin panel\n\nkerakli bo\'limni tanlang', reply_markup=inline_admin_menu)


async def admin_edit(callback_data:CallbackQuery, state:FSMContext):
    data_v = callback_data.data.split('-')
    await callback_data.message.delete()
    tugma = InlineKeyboardBuilder()
    tugma.button(text='📝 Narx', callback_data=f'narx-{data_v[0]}')
    tugma.button(text='📋 Info', callback_data=f'bio-{data_v[0]}')
    tugma.button(text='✏️ Soni', callback_data=f'soni-{data_v[0]}')
    tugma.button(text='◀️ Orqaga', callback_data=f'orqaa-{data_v[0]}')
    tugma.adjust(3)
    tugma = tugma.as_markup()
    await state.set_state(states.Admin_panel_narx.narx)
    await callback_data.message.answer('Malumotlarni taxrirlash:', reply_markup=tugma)


async def narx_edit(callback_data:CallbackQuery, state:FSMContext):
    data_v = callback_data.data.split('-')
    await state.update_data(data_v = data_v[-1])
    print(data_v)
    if data_v[-1]=='somsa':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.delete()
        await callback_data.message.answer(text='SOMSA NARXINI KIRGIZING:')
    elif data_v[-1]=='shashlik':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='SHASHLIK NARXINI KIRGIZING:')
    elif data_v[-1]=='jiz':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='JIZ NARXNI KIRGIZING:')
    elif data_v[-1]=='tushonka':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='TUSHONKA NARXINI KIRGIZING:')
    elif data_v[-1]=='tovuq':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='TOVUQ NARXINI KIRGIZING:')
    elif data_v[-1]=='non':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='NON NARXINI KIRGIZING:')
    elif data_v[-1]=='pepsi':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='PEPSI 1L NARXINI KIRGIZING:')
    elif data_v[-1]=='pepsi1':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='PEPSI 1,5L NARXINI KIRGIZING:')
    elif data_v[-1]=='cola':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='COCA COLA 1L NARXINI KIRGIZING:')
    elif data_v[-1]=='cola1':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='COCA COLA 1,5L NARXINI KIRGIZING:')
    elif data_v[-1]=='fanta':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='FANTA 1L NARXINI KIRGIZING:')
    elif data_v[-1]=='sok':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='SOK NARXINI KIRGIZING:')
    elif data_v[-1]=='fanta1':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='FANTA 1,5L NARXINI KIRGIZING:')
    elif data_v[-1]=='piyva':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='PIYVA NARXINI KIRGIZING:')
    elif data_v[-1]=='suvlar':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='SUVLAR NARXINI KIRGIZING:')
    elif data_v[-1]=='aroq':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='AROQ 0.5 NARXINI KIRGIZING:')
    elif data_v[-1]=='aroq7':
        await state.set_state(states.Narxlarni_saqla.son)
        await callback_data.message.answer(text='AROQ 0.7 NARXINI KIRGIZING:')


async def narx_save(message:Message, state:FSMContext):
    tugma = InlineKeyboardBuilder()
    tugma.button(text='🏡 Bosh menu', callback_data='bosh_menu_admin')
    tugma = tugma.as_markup()
    data1 = await state.get_data()
    if data1.get('data_v', None) == 'somsa':
        if message.text.isdigit():
            data.narx_data['somsa']=message.text
            await message.answer(text=f"qabul qilindi somsa narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'shashlik':
        if message.text.isdigit():
            data.narx_data['shashlik']=message.text
            await message.answer(text=f"qabul qilindi shashlik narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'jiz':
        if message.text.isdigit():
            data.narx_data['jiz']=message.text
            await message.answer(text=f"qabul qilindi jiz narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'tushonka':
        if message.text.isdigit():
            data.narx_data['tushonka']=message.text
            await message.answer(text=f"qabul qilindi tushonka narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')   
    if data1.get('data_v', None) == 'tovuq':
        if message.text.isdigit():
            data.narx_data['tovuq']=message.text
            await message.answer(text=f"qabul qilindi tovuq narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'non':
        if message.text.isdigit():
            data.narx_data['non']=message.text
            await message.answer(text=f"qabul qilindi non narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')    
    if data1.get('data_v', None) == 'pepsi':
        if message.text.isdigit():
            data.narx_data['pepsi']=message.text
            await message.answer(text=f"qabul qilindi Pepsi 1L narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'pepsi1':
        if message.text.isdigit():
            data.narx_data['pepsi1']=message.text
            await message.answer(text=f"qabul qilindi Pepsi 1.5L narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'cola':
        if message.text.isdigit():
            data.narx_data['cola']=message.text
            await message.answer(text=f"qabul qilindi Coca Cola 1L narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'cola1':
        if message.text.isdigit():
            data.narx_data['cola1']=message.text
            await message.answer(text=f"qabul qilindi Coca Cola 1,5L narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'fanta':
        if message.text.isdigit():
            data.narx_data['fanta']=message.text
            await message.answer(text=f"qabul qilindi suvlar narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'fanta1':
        if message.text.isdigit():
            data.narx_data['fanta1']=message.text
            await message.answer(text=f"qabul qilindi Fanta 1.5l narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'sok':
        if message.text.isdigit():
            data.narx_data['sok']=message.text
            await message.answer(text=f"qabul qilindi suvlar narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')

    if data1.get('data_v', None) == 'piyva':
        if message.text.isdigit():
            data.narx_data['piyva']=message.text
            await message.answer(text=f"qabul qilindi suvlar narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'aroq':
        if message.text.isdigit():
            data.narx_data['aroq']=message.text
            await message.answer(text=f"qabul qilindi aroq 0.5 narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
    if data1.get('data_v', None) == 'aroq7':
        if message.text.isdigit():
            data.narx_data['aroq7']=message.text
            await message.answer(text=f"qabul qilindi aroq 0.7 narxi {message.text} so'm", reply_markup=tugma)
            await state.clear()
        else:
            await message.answer(text='iltimos faqat raqamlardan foydalaning!')
                  

async def qolgan_soni_edit(callback_data:CallbackQuery):
    await callback_data.message.answer(text='bazada qancha mavjud')


async def narx_nazorati(callback_data: CallbackQuery):
    replacements = {
        "pepsi1": "Pepsi 1,5L",
        "pepsi": "Pepsi 1L",
        "fanta1": "Fanta 1,5L",
        "fanta": "Fanta 1L",
        "cola1": "Cola 1,5L",   
        "cola": "Cola 1L",   
        "aroq7": "Aroq 0,7L",
        "aroq": "Aroq 0,5L"
    }
    matn = "<b>Narxlar:</b>\n"
    for item, price in data.narx_data.items():
        item_name = replacements.get(item, item).capitalize()
        matn += f"  • <b>{item_name}</b>: <i>{price}</i> <b>so'm</b>\n"
    await callback_data.message.answer(text=matn, parse_mode='HTML')


async def admin_buyurtmalar(callback_data:CallbackQuery):
    for i in data.users.keys():
        buyurtma = data.users[f'{i}']['buyurtmalar']
    await callback_data.message.answer(text='')


async def yetkazilgan_buyurtma(message: Message, bot:Bot):
    car = "🚗"
    road = ["▁", "▂", "▃", "▄", "▅", "▆", "▇", "█"]
    msg = await message.answer(f"{car} {road[0] * 8}")
    for i in range(8):
        road_segment = road[i] * (8 - i)
        await asyncio.sleep(0.3)
        await msg.edit_text(text=f"{car} {road_segment}")


async def gtv(message: Message, state: FSMContext, bot: Bot):
    order_id = message.text.strip()  
    
    if order_id.isdigit():
        found = False  
        
        for user_id, user_data in data.users.items():
            buyurtmalar = user_data.get('buyurtmalar', {})

            if order_id in buyurtmalar:
                found = True
                
                await message.answer(f"Buyurtma {order_id} yetkazildi va o'chirildi.")
                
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
            await message.answer(f"Buyurtma {order_id} hech qaysi foydalanuvchida topilmadi yoki allaqachon o'chirilgan.")
            
    else:
        await message.answer(text='❌ Xato\nBuyurtma ID-si kiritilsin')



async def operator_edit(callback_data:CallbackQuery, state:FSMContext):
    await state.set_state(states.Operator_data.data)
    await callback_data.message.answer(text='Operator malumotlarini kirgizing!')


async def operator_save(message:Message, state:FSMContext):
    data1 = message.text
    data.narx_data['operator']=data1

    await message.answer(text='Operator qabul qilindi')
    await state.clear()


