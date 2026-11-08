"""Compară frecvențele notelor la acordajul La=440 Hz și La=432 Hz."""

NOTE = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]


def frecventa(semitonuri_fata_de_la, acord):
    return acord * 2 ** (semitonuri_fata_de_la / 12)


if __name__ == "__main__":
    print("Nota   440 Hz    432 Hz")
    for index, nota in enumerate(NOTE):
        distanta = index - NOTE.index("La")
        print(f"{nota:<5} {frecventa(distanta, 440):7.2f} {frecventa(distanta, 432):9.2f}")
