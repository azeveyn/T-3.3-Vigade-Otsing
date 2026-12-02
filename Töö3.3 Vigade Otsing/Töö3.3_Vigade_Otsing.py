
print("*** Arvude mäng ***")
print()

# Küsime kasutajalt täisarvu.
# Kui sisestus ei ole täisarv, küsime uuesti.
while True:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

# Kontrollime, kas sisestatud arv on null.
if a == 0:
    print("Nulliga pole mõtet midagi teha")

else:
    # Salvestame algse arvu eraldi muutujasse,
    # et saaksime seda kasutada ka hiljem.
    c = a
    b = a

    # Loendame arvus paaris ja paarituid numbreid.
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()

    paaris = 0
    paaritu = 0

    while b > 0:
        # Leiame arvu viimase numbri.
        number = b % 10

        # Kontrollime, kas number on paaris või paaritu.
        if number % 2 == 0:
            paaris += 1
        else:
            paaritu += 1

        # Eemaldame arvust viimase numbri.
        b = b // 10

    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()

    # Pöörame sisestatud arvu ümber.
    print("*Pöörame* sisestatud arvu ümber")
    print()

    b = 0

    while a > 0:
        # Võtame arvust viimase numbri.
        number = a % 10

        # Eemaldame algsest arvust viimase numbri.
        a = a // 10

        # Lisame saadud numbri pööratud arvu lõppu.
        b = b * 10
        b = b + number

    print("*Pööratud* arv", b)
    print()

    # Kontrollime Syracuse'i hüpoteesi.
    print("Kontrollime Syracuse’i hüpoteesi")
    print()

    # Kasutame algset arvu.
    c = abs(int(c))

    # Muutujad sammude arvu ja suurima arvu leidmiseks.
    sammud = 0
    suurim = c

    if c % 2 == 0:
        print(c, "- Paaris arv. Jagame 2-ga.")
    else:
        print(c, "- Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")

    # Teostame arvutusi seni, kuni jõuame arvuni 1.
    while c != 1:

        # Kui arv on paaris, jagame selle kahega.
        if c % 2 == 0:
            c = c // 2

        # Kui arv on paaritu, korrutame kolmega,
        # liidame ühe ja jagame kahega.
        else:
            c = (3 * c + 1) // 2

        # Loendame tehtud samme.
        sammud += 1

        # Leiame jada suurima arvu.
        if c > suurim:
            suurim = c

        # Kuvame jada järgmise arvu.
        print(c, end=" ")

    print()
    print("Teoreem on tõestatud")
    print("Samme:", sammud)
    print("Suurim arv jadas:", suurim)

