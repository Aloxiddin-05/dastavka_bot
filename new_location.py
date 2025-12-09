from math import radians, sin, cos, sqrt, atan2

def haversine(lat1, lon1, lat2, lon2):
    # Yer radiusi (km)
    R = 6371.0

    # Kenglik va uzunlikni gradusdan radianlarga aylantirish
    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    # Koordinatalar orasidagi farq
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Haversine formulasi
    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    # Masofa (km) va metrlarga aylantirish
    distance_km = R * c
    distance_meters = distance_km * 1000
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

# Aiogram Location obyekti bilan ishlash
from aiogram.types import Location

joriy_joy = Location(latitude=39.658234, longitude=67.004633 )
joylar = [
    Location(latitude=41.312336, longitude=69.278707), # Joy 1
    Location(latitude=41.3076, longitude=69.2816),     # Joy 2
    Location(latitude=41.2890, longitude=69.2233),     # Joy 3
]

eng_yaqin, masofa = eng_yaqin_joyni_topish(joriy_joy.latitude, joriy_joy.longitude, joylar)
print(f"Eng yaqin joyning koordinatalari: kenglik: {eng_yaqin.latitude}, uzunlik: {eng_yaqin.longitude}")
print(f"Masofa: {masofa:.2f} metr")

