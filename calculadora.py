"""Calculador de datos de la columna «Cuba saqueada» (Kitus).
Lee datos.csv y puntos-mapa.json, rehace cada cuenta propia y la compara con lo que dice el texto.
Uso: python -X utf8 calculadora.py"""
import csv, json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
D = {f['id']: float(f['valor']) for f in csv.DictReader(open(f'{AQUI}/datos.csv', encoding='utf8'))}
P = json.load(open(f'{AQUI}/puntos-mapa.json', encoding='utf8'))

# (cuenta, resultado, unidad, lo que dice la columna, mínimo y máximo que la hacen cierta)
CUENTAS = [
    ('Inversión en hoteles e inmobiliario por cada peso al campo', D['inv_hoteles'] / D['inv_agro'], 'veces', 'casi catorce veces', 13.5, 14),
    ('Huevos y aceite sobre el salario medio', 100 * (D['huevos'] + D['aceite']) / D['salario_cuba'], '%', 'cinco sextas partes', 82, 86),
    ('Libra de cerdo sobre el salario medio', 100 * D['cerdo'] / D['salario_cuba'], '%', '30 %', 29.5, 30.5),
    ('Dieta de diputado sobre sueldo mínimo', D['dieta'] / D['minimo_chile'], 'veces', 'casi quince veces; más de un año', 14.5, 15),
    ('Caída del gasto social, 2008-2024', D['social_2008'] - D['social_2024'], 'puntos del PIB', 'de 42 % a 19,5 %', 22.5, 22.5),
    ('Deuda perdonada por el Club de París', 100 * D['paris_perdon'] / D['paris_total'], '%', '8.500 de 11.100 millones', 76, 77),
    ('Deuda anulada por Rusia', D['rusia_total'] * D['rusia_parte'] / 100, 'millones de dólares', '31.680 de 35.200', 31680, 31680),
    ('Aumento del combustible vendido por EE. UU.', D['comb_2026'] / D['comb_2025'], 'veces', 'de 311 mil a 231,7 millones', 744, 746),
    ('Embargo total antes de GAESA', D['gaesa'] - D['embargo'], 'años', 'treinta y tres años', 33, 33),
    ('Desde el memorando de 1960', 2026 - D['memorando'], 'años', 'sesenta y seis años', 66, 66),
    ('Hoteles del conglomerado militar', len(P['hoteles']), 'hoteles', '92 hoteles', 92, 92),
    ('Establecimientos en total', sum(len(P[k]) for k in ('hoteles', 'bfi', 'fincimex', 'logistica')), 'lugares', '158', 158, 158),
]
if __name__ == '__main__':
    malas = 0
    for nombre, v, u, dice, a, b in CUENTAS:
        ok = a - 1e-9 <= v <= b + 1e-9; malas += not ok
        print(f"{'✓' if ok else '✗'} {nombre}: {v:,.1f} {u}  |  la columna dice: {dice}")
    print(f'\n{len(CUENTAS) - malas} de {len(CUENTAS)} cuentas coinciden con el texto.')
    raise SystemExit(malas > 0)
