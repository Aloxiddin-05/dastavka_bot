from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

admin_uch = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Admin ➕'),
            KeyboardButton(text='Narxlar 📝')
        ],
        [
            KeyboardButton(text='🏡 Bosh menu')
        ]
    ]
    , resize_keyboard=True
)


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='🛵 Buyurtma berish')
        ],
        [
            KeyboardButton(text='🛒 Buyurtmalarim'),
            KeyboardButton(text='📞 Operator')
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)

mahsulotlar = ReplyKeyboardMarkup(
    keyboard=[
        
        [
            KeyboardButton(text='🍽 Somsa'),
            KeyboardButton(text='🍢 Shashlik Gʻijduvon')
        ],
        [
            KeyboardButton(text='🔥 Jiz'),
            KeyboardButton(text='🥫 Tushonka')
        ],
        [
            KeyboardButton(text='🍗 Tovuq'),
            KeyboardButton(text='🥤 Ichimliklar')
        ],
        [
            KeyboardButton(text='🥯 Non'),
            KeyboardButton(text='🛒 Savat')
        ],
        [
            KeyboardButton(text='🏡 Bosh menu'),
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)

savatcha = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Buyurtma berish ✅'),
            KeyboardButton(text='Tozalash ❌')
        ],
        [
            KeyboardButton(text='◀️ Orqaga')
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)

def tugma(buyurtma, turi, size='1l', size1='1l'):
    tugma = InlineKeyboardBuilder()
    print(size, 'size', size1, 'size1')
    if size==size1 and (turi in ['pepsi', 'fanta', 'cola']):
        size1 = '1l ✅'
        size2 = '1,5l'
    elif size=='1_5l' and (turi in ['pepsi', 'fanta', 'cola']):
        size1 = '1l'
        size2 = '1,5l ✅'
    elif size==size1 and turi=='aroq':
        size1 = '0,5 ✅'
        size2 = '0,7'
    else:
        size1 = '0,5'
        size2 = '0,7 ✅'
    if turi in ['pepsi', 'fanta', 'cola']:
        tugma.row(
        InlineKeyboardButton(text=size1, callback_data=f"1l-{turi}-*"),
        InlineKeyboardButton(text=size2, callback_data=f"1_5l-{turi}-*")
    )
    if turi=='aroq':
        tugma.row(
        InlineKeyboardButton(text=size1, callback_data=f"1l-{turi}-*"),
        InlineKeyboardButton(text=size2, callback_data=f"1_5l-{turi}-*")
    )
    tugma.row(
        InlineKeyboardButton(text='➖', callback_data=f"minus-{size}-{turi}"),
        InlineKeyboardButton(text=f'{buyurtma}', callback_data=f"{buyurtma}-soni"),
        InlineKeyboardButton(text='➕', callback_data=f"plus-{size}-{turi}")
    )
    
    tugma.row(
        InlineKeyboardButton(text='🛒savatga', callback_data=f"save-{size}-{turi}")
    )
    
    return tugma.as_markup()



nomer = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Nomer ulashish', request_contact=True)
        ]
    ],
    is_persistent=True,
    resize_keyboard=True
)

location = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='joylashuvingiz', request_location=True)
        ]
    ],
    is_persistent=True,
    resize_keyboard=True

)

'''
Pepsi 1
Pepsi 1.5
Cola 1
Cola1.1
Fanta 1
Fanta 1.5
Sok
Piyva 
Aroq
'''

ichimliklar = ReplyKeyboardMarkup(
    keyboard=[
        
        [
            KeyboardButton(text='Pepsi'),
            KeyboardButton(text='Coca Cola')
        ],
        [
            KeyboardButton(text='Fanta'),
            KeyboardButton(text='Sok')
        ],
        [
            KeyboardButton(text='Piyva'),
            KeyboardButton(text='Aroq')
        ],
        [
            KeyboardButton(text='◀️ Orqaga')
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)
