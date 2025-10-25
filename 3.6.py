import math


def oblicz_odleglosc_do_horyzontu(h):
    d = 3.57 * math.sqrt(h)  # Wzór odległośc
    return d

wzrost = 1.85  # w metrach

wysokosc_okna = 20  # w metrach

# Obliczanie odległości do horyzontu
odleglosc_na_plazy = oblicz_odleglosc_do_horyzontu(wzrost)
odleglosc_z_okna = oblicz_odleglosc_do_horyzontu(wysokosc_okna)


print(f"Odległość do horyzontu na plaży (przy wzroście {wzrost} m): {odleglosc_na_plazy:.2f} km")
print(f"Odległość do horyzontu z okna hotelu (przy wysokości {wysokosc_okna} m): {odleglosc_z_okna:.2f} km")
