klaasid = int(input("Mitu klaasi vett oled täna joonud? "))

ml = klaasid * 250
protsent = (ml / 2000) * 100

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")