from aiogram import Bot
from aiogram.types import Message, ReplyKeyboardRemove
import keyboards
import data
from aiogram.fsm.context import FSMContext
import states
import keyboards




async def start_xabari(message:Message, bot:Bot, state:FSMContext):
    if data.get_user(str(message.from_user.id)):
        matn = f"""Assalomu alaykum! 👋

Bizning botga xush kelibsiz!

Bu bot orqali siz turli xil buyurtmalarni oson va qulay tarzda amalga oshirishingiz mumkin. Biz sizning ehtiyojlaringizga mos keladigan xizmatlarni taklif etamiz va ularni tezda yetkazib beramiz.

💡 Sizga kerak bo'lgan narsani tanlang va buyurtma bering, biz esa uni sizga yetkazamiz!

👉 Buyurtma berish uchun quyidagi bo'limlardan birini tanlang:"""
        await message.answer(text=matn, reply_markup=keyboards.main_menu)
    else:
        await message.delete()
        await message.answer(text=f'Assalomu alaykum {message.from_user.first_name}\nBotdan to\'liq foydalanish uchun ismingizni kiriting \n\nNamuna: Familya Isim', reply_markup=ReplyKeyboardRemove())
        await state.set_state(states.sign_up.name)

async def get_nomer(message:Message, bot:Bot, state:FSMContext):
    if len(message.text.split())==2:
        await state.update_data(name=message.text)
        await message.reply(text=f'Ismingiz qabul qilindi {message.text}')
        await message.answer(text='Nomeringizni qoldiring! \n\nTugmadan foydalaning : 📞 nomer ulashish', reply_markup=keyboards.nomer)
        await state.set_state(states.sign_up.nomer)
    else:
        await message.answer(text=f"Isim familya to'liq va to'g'ri bo'lishi shart\n\nNamuna: Yog'mirov Aloxiddin")
        await state.set_state(states.sign_up.name)


async def info_answer(message: Message, state: FSMContext):
    data1 = await state.get_data()
    data.users[str(message.from_user.id)] = {'name':data1.get('name'), 'nomer':str(message.contact.phone_number), 'buyurtmalar':{}, 'savatcha':{'narxi':'none','nomi':'none'}}
  
    phone = f"{message.contact.phone_number}"
    matn = f"""Assalomu alaykum! 👋

Bizning botga xush kelibsiz!

Bu bot orqali siz turli xil buyurtmalarni oson va qulay tarzda amalga oshirishingiz mumkin. Biz sizning ehtiyojlaringizga mos keladigan xizmatlarni taklif etamiz va ularni tezda yetkazib beramiz.

💡 Sizga kerak bo'lgan narsani tanlang va buyurtma bering, biz esa uni sizga yetkazamiz!

👉 Buyurtma berish uchun quyidagi bo'limlardan birini tanlang:"""
    user_info = (
        f"📋 <b>Sizning ma'lumotlaringiz</b> 📋\n\n"
        f"👤 <b>Ismingiz: </b>{data1.get('name')}\n"
        f"📞 <b>Nomeringiz: </b>{phone}\n"
        f"💬 <b>Username: </b>@{message.from_user.username}"
    )

    await message.answer(text=user_info, parse_mode="HTML")
    await message.answer(text=matn, reply_markup=keyboards.main_menu)
    await state.clear()


async def orqaga_qaytish(message:Message):
    await message.answer(text='Bosh menu \n\nbuyurtmalarim bo\'lmidan buyurtmalarni kuzatish mumkin', reply_markup=keyboards.main_menu)


async def buyurtma_berish(message:Message):
    await message.answer(text='Nima olmoqchisiz ', reply_markup=keyboards.mahsulotlar)


async def operator(message:Message):
    await message.answer(text=f"{data.narx_data.get('operator')}", parse_mode='HTML')





