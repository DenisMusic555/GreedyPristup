import heapq


def rasporedi_poslove(poslovi, broj_masina):
    raspored = [[] for i in range(broj_masina)]
    opterecenja = [0 for i in range(broj_masina)]

    prioritetni_red = []

    for i in range(broj_masina):
        heapq.heappush(prioritetni_red, (0, i))

    for posao in poslovi:
        trenutno_opterecenje, masina = heapq.heappop(prioritetni_red)

        raspored[masina].append(posao)
        opterecenja[masina] = trenutno_opterecenje + posao

        heapq.heappush(prioritetni_red, (opterecenja[masina], masina))

    return raspored, opterecenja


def prikazi_raspored(raspored, opterecenja):
    print("\nKonačan raspored poslova po mašinama:")
    print("-" * 60)

    for i in range(len(raspored)):
        print(f"Mašina {i + 1}: {raspored[i]} | Ukupno opterećenje: {opterecenja[i]}")

    print("-" * 60)
    print("Najmanje opterećenje:", min(opterecenja))
    print("Najveće opterećenje:", max(opterecenja))
    print("Ukupno vrijeme završetka rasporeda:", max(opterecenja))


def pokreni_primjer(naziv_primjera, poslovi, broj_masina):
    print("\n" + "=" * 70)
    print(naziv_primjera)
    print("=" * 70)

    print("Broj mašina:", broj_masina)
    print("Broj poslova:", len(poslovi))
    print("Poslovi:", poslovi)

    raspored, opterecenja = rasporedi_poslove(poslovi, broj_masina)

    prikazi_raspored(raspored, opterecenja)

    return {
        "naziv": naziv_primjera,
        "broj_masina": broj_masina,
        "broj_poslova": len(poslovi),
        "najmanje_opterecenje": min(opterecenja),
        "najvece_opterecenje": max(opterecenja),
        "ukupno_vrijeme": max(opterecenja)
    }


def prikazi_zbirne_rezultate(rezultati):
    print("\n" + "=" * 70)
    print("ZBIRNI PRIKAZ REZULTATA")
    print("=" * 70)

    print(f"{'Primjer':<35} {'Mašine':<8} {'Poslovi':<8} {'Min':<8} {'Max':<8} {'Vrijeme':<8}")
    print("-" * 70)

    for rezultat in rezultati:
        print(
            f"{rezultat['naziv']:<35} "
            f"{rezultat['broj_masina']:<8} "
            f"{rezultat['broj_poslova']:<8} "
            f"{rezultat['najmanje_opterecenje']:<8} "
            f"{rezultat['najvece_opterecenje']:<8} "
            f"{rezultat['ukupno_vrijeme']:<8}"
        )


# --------------------------------------------------
# Test primjeri
# --------------------------------------------------

poslovi_1 = [6, 14, 3, 9, 12]
broj_masina_1 = 3

poslovi_2 = [8, 17, 4, 11, 6, 20, 3, 15, 9, 13]
broj_masina_2 = 4

poslovi_3 = [12, 5, 18, 7, 20, 3, 14, 9, 6, 16, 2, 11, 8, 19, 4, 10, 15, 1, 13, 17]
broj_masina_3 = 5


rezultati = []

rezultati.append(
    pokreni_primjer("Primjer 1: 3 mašine i 5 poslova", poslovi_1, broj_masina_1)
)

rezultati.append(
    pokreni_primjer("Primjer 2: 4 mašine i 10 poslova", poslovi_2, broj_masina_2)
)

rezultati.append(
    pokreni_primjer("Primjer 3: 5 mašina i 20 poslova", poslovi_3, broj_masina_3)
)

prikazi_zbirne_rezultate(rezultati)