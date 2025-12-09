from aiogram.fsm.state import StatesGroup, State

class add_Ad(StatesGroup):
    ID_add = State()

class Narxlarni_saqla(StatesGroup):                                             
    son = State()

class Admin_panel_narx(StatesGroup):                                            
    narx = State()
    
class Narx_savatcha(StatesGroup):                                               
    savat = State()

class Save_buyurtma(StatesGroup):                                               
    nomer = State()
    loc = State()

class sign_up(StatesGroup):
    name = State()
    nomer = State()

class buyurtma_gtv(StatesGroup):
    id = State()

class Operator_data(StatesGroup):
    data = State()

