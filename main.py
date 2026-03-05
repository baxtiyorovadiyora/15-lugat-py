# items metodi
talaba_0 = {
    'ism' :'alijon',
    'familiya':'shamshiyev',
    'yosh' :'22',
    'fakultet' : 'matematika',
    'kurs': 4
}
print(talaba_0.items())

for kalit, qiymat in talaba_0.items():
    print(f"Kalit :{kalit}")
    print(f"Qiymat : {qiymat} /n")

    telefonlar = {
        'ali':'inhone x',
        'vali':'galxy s9',
        'olim':'mi 10m pro',
        'orif':'nokia 3310',
    }
for k , q in telefonlar.items():
    print(f"{k.title ()} ning telefoni {q}")



# keys metodi
mahsulotlar = {
        'olma':1000 ,
        'anor':2000 ,
        'uzum':4000 ,
        'anjir':25000,
        'shftoli':3000,
    }
print(mahsulotlar.keys())




print("Do'konimizdagi mahsulotlar:")    
for mahsulot in sorted(mahsulotlar):
    print(mahsulot.title())

# values
print(telefonlar.values())

print('Foydalanuvchi quyidagi telefonlarni ishlatishadi :')
for tel in telefonlar.values():
    print(tel)

    telefonlar = {
     'ali':'iphone x',
    'vali':'galaxy s9',
    'olim':'mi 10 pro',
    'orif':'nokia 3310',
    'hamida':'galaxy s9',
    'maryam':'huawei p30',
    'tohir':'iphone x',
    'umar':'iphone x'   
    }
print('Foydalanuvchilar quyidagi telefonlarni ishlatishadi :')
for tel in telefonlar.values():
    print(tel)

print('Foydalanuvchilar quyidagi telefonlarni ishlatishadi :')   
for tel in set(telefonlar.values()):
    print(tel)


#  Amaliyot
davlatlar = {
  "o'zbekiston":'toshkent',
    'aqsh':'washington d.c.',
    'rossiya':'moskva',
    'tojikiston':'dushanbe',
    "qirg'iziston":'bishkek',
    'qozog\'iston':'nursulton',
    'malayziya':'kuala-lumpur',
    'singapur':'sungapur',
    'italiya':'rim'}
print('Duny davlatlari:')
for davlat in sorted(davlatlar):
    print(davlat.upper())

print('/nDavlatlarning poytahtlari')
for poytaxt in sorted(davlatlar.values()):
    print(poytaxt.title())

country = input('Qaysi davlatning poytaxtini bilishni istaysiz?:').lower()
capital = davlatlar.get(country)
if capital==None:
    print('Kechirasiz, bizda bu haqida ma\'lumot yo\'q')    
else:
    print(f"{country.upper()}ning poytaxti{capital.title()}shahri")
    