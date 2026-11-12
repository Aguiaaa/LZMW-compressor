fichier = None
buffer = ""


def lecture(fichier: str) -> None:
    """permet la lecture du contenu du fichier et son affichage à l'écran sous forme d'une chaîne de bits"""
    with open(fichier, "rb") as f:
        contenu = f.read()
    bits = ""
    for octet in contenu:
        bits += format(octet, '08b')
    print(bits)


def ecriture(fichier_chaine: str, fichier_bin: str) -> None:
    """produit en sortie un fichier binaire nommé fichier_bin encodant le texte fichier_chaine sous forme de fichier binaire."""
    with open(fichier_bin, "wb") as f:
        for i in range(0, len(fichier_chaine), 8):
            groupe = (fichier_chaine[i:i + 8] + "0000000")[:8]
            octet = int(groupe, 2)
            f.write(octet.to_bytes(1, "big"))


def ecrire_code(c: int, w: int, dernier: bool = False) -> None:
    """écrire un entier c dans un fichier binaire sur exactement w bits.
    si dernier est True, les bits restants sont complétés par des 0 et écrits."""
    global buffer
    buffer += format(c, f'0{w}b')
    assert fichier != None
    while len(buffer) >= 8:
        octet = int(buffer[:8], 2)
        fichier.write(octet.to_bytes(1, "big"))
        buffer = buffer[8:]
    if dernier and buffer != "":
        octet = int((buffer + "0000000")[:8], 2)
        fichier.write(octet.to_bytes(1, "big"))
        buffer = ""


def lire_code(w: int) -> int | None:
    """lire un entier codé sur w bits depuis un fichier binaire ouvert.
    renvoie None quand il ne reste plus que le bourrage (moins de w bits)."""
    global buffer
    assert fichier != None
    while len(buffer) < w:
        octet = fichier.read(1)
        if not octet:
            return None
        buffer += format(octet[0], '08b')
    code = int(buffer[:w], 2)
    buffer = buffer[w:]
    return code
