users = {'6209960731':{'name':"Sardor", 'nomer':'+998903130911', 'buyurtmalar':{}, 'savatcha':{'narxi':'none','nomi':'none'}}}


narx_data = {'somsa':"5000", 'shashlik':'45000', 'jiz':'170000', 'tovuq':'50000', 'tushonka':'20000', 'non':'5000','pepsi1':'6000', 'pepsi':'12000','fanta':'12000', 'fanta1':'2000','cola':'12000', 'cola1':'15000', 'sok':'15000', 'piyva':'20000', 'aroq':'35000', 'aroq7':'50000', 'operator':'ma`lumotlar'}


def get_user(user_id):
    for user in users.keys():
        print(user, user_id)
        if user==user_id:
            return True
        else:
            continue

print(users[str(6209960731)]['buyurtmalar'])



from math import radians, sin, cos, sqrt, atan2
from aiogram.types import Location

bazadagi_joylar = [
    Location(latitude=39.658234, longitude=67.004633 ), # Joy 1
]

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # Yer radiusi (km)
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    distance_km = R * c
    distance_meters = distance_km * 1000  # Metrda
    return distance_meters

def eng_yaqin_joyni_topish(joriy_lat, joriy_lon, joylar):
    eng_yaqin_joy = None
    minimal_masofa = float('inf')
    for joy in joylar:
        masofa = haversine(joriy_lat, joriy_lon, joy.latitude, joy.longitude)
        if masofa < minimal_masofa:
            minimal_masofa = masofa
            eng_yaqin_joy = joy
    return eng_yaqin_joy, minimal_masofa
