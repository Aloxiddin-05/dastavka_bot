from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, BotCommand
from aiogram.filters import CommandStart, Command
from asyncio import run
import func
import callback_data
import states
import admin_panel

adminlar = ['6209960731', '6684989916']

admin_id = '6684989916'
TOKEN = '8390801563:AAFjb6W1Co5Rvc4TCOGIQo76WCPkXo4tE-c'
dp = Dispatcher()


async def start_bot_answer(bot: Bot):
    await bot.send_message(chat_id=admin_id, text='Bot ishga tushirildi')


async def stop_bot_answer(bot: Bot):
    await bot.send_message(chat_id=admin_id, text='Bot to\'xtatildi')


async def start():
    dp.startup.register(start_bot_answer)
    dp.message.register(func.start_xabari, CommandStart())
    dp.message.register(func.get_nomer,states.sign_up.name )
    dp.message.register(func.info_answer,states.sign_up.nomer )
    dp.message.register(admin_panel.admin_uc, Command('admin'))
    dp.callback_query.register(admin_panel.inline_admin_menu_await, F.data=='bosh_menu_admin')
    dp.message.register(admin_panel.yetkazilgan_buyurtma, Command('tayyor'))
    dp.callback_query.register(admin_panel.operator_edit, F.data=='operator')
    dp.message.register(admin_panel.operator_save, states.Operator_data.data)
    dp.message.register(admin_panel.gtv, states.buyurtma_gtv.id)
    dp.message.register(admin_panel.add_admin, F.text=='Admin ➕')
    dp.message.register(admin_panel.add, states.add_Ad.ID_add)
    dp.message.register(admin_panel.admin_menu, F.text=='Narxlar 📝')
    dp.callback_query.register(admin_panel.bekor_qilish, F.data=='orqaaa')
    dp.callback_query.register(admin_panel.admin_edit, F.data[-1]=='@')
    dp.callback_query.register(callback_data.qabul_qilindi, F.data[-1]=='🟠')
    dp.callback_query.register(callback_data.jonatilmoqda, F.data[-1]=='🟡')
    dp.callback_query.register(callback_data.gtv, F.data[-1]=='✅')
    dp.callback_query.register(callback_data.bekor_qilish, F.data[-1]=='❌')
    dp.callback_query.register(admin_panel.narx_nazorati, F.data=='narxlar')
    dp.callback_query.register(admin_panel.narx_edit, F.data.split('-')[0]=='narx')
    dp.message.register(admin_panel.narx_save, states.Narxlarni_saqla.son)
    dp.callback_query.register(admin_panel.inline_admin_menu_await, F.data.split('-')[0]=='orqaa')
    dp.message.register(func.buyurtma_berish, F.text=='🛵 Buyurtma berish')
    dp.message.register(func.buyurtma_berish, F.text=='◀️ Orqaga')
    dp.message.register(func.orqaga_qaytish, F.text=='🏡 Bosh menu')
    dp.message.register(func.operator, F.text=='📞 Operator')
    dp.message.register(callback_data.somsa_zayavka, F.text=='🍽 Somsa')
    dp.message.register(callback_data.non_zayavka, F.text=='🥯 Non')
    dp.message.register(callback_data.shashlik_zayavka, F.text=='🍢 Shashlik Gʻijduvon')
    dp.message.register(callback_data.jiz_zayavka, F.text=='🔥 Jiz')
    dp.message.register(callback_data.Tovuq_zayavka, F.text=='🍗 Tovuq')
    dp.message.register(callback_data.tushonka_zayavka, F.text=='🥫 Tushonka')
    dp.message.register(callback_data.Ichimliklar_zayavka, F.text=='🥤 Ichimliklar')
    #ichimliklar
    dp.message.register(callback_data.pepsi_zayavka, F.text=='Pepsi')
    dp.message.register(callback_data.cola_zayavka, F.text=='Coca Cola')
    dp.message.register(callback_data.fanta_zayavka, F.text=='Fanta')
    dp.message.register(callback_data.sok_zayavka, F.text=='Sok')
    dp.message.register(callback_data.piyva_zayavka, F.text=='Piyva')
    dp.message.register(callback_data.aroq_zayavka, F.text=='Aroq')

    dp.message.register(callback_data.savatcha, F.text=='🛒 Savat')
    dp.message.register(callback_data.clear_savatcha, F.text=='Tozalash ❌')
    dp.callback_query.register(callback_data.pepsi_zayavka_l, F.data.split('-')[-2]=='pepsi')
    dp.callback_query.register(callback_data.cola_zayavka_l, F.data.split('-')[-2]=='cola')
    dp.callback_query.register(callback_data.fanta_zayavka_l, F.data.split('-')[-2]=='fanta')
    dp.callback_query.register(callback_data.aroq_zayavka_l, F.data.split('-')[-2]=='aroq')
    dp.callback_query.register(callback_data.plus_edit, F.data.split('-')[0]=='plus')
    dp.callback_query.register(callback_data.minus_edit, F.data.split('-')[0]=='minus')
    dp.callback_query.register(callback_data.save_savatcha, F.data.split('-')[0]=='save')
    dp.message.register(callback_data.buyurtma_berish, F.text=='Buyurtma berish ✅')
    dp.message.register(callback_data.buyurtmalarim, F.text=='🛒 Buyurtmalarim')
    dp.message.register(callback_data.get_location, states.Save_buyurtma.nomer)
    dp.message.register(callback_data.tasdiqla, states.Save_buyurtma.loc)
    dp.shutdown.register(stop_bot_answer)

    bot = Bot(TOKEN)

    await bot.set_my_commands([
        BotCommand(command='/start', description='Botni ishga tushirish'),
        BotCommand(command='/help', description='Yordam'),
        BotCommand(command='/admin', description='Faqat adminlar uchun')
    ])

    await dp.start_polling(bot)


if __name__ == '__main__':
    run(start())
