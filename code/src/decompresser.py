import sys
import os
import file_utils
import time
from dico_decompression import dico_decompression

arguments = sys.argv

if len(arguments) != 3:
    sys.exit(1)

FICHIER_BIN = open(arguments[1], "rb")
FICHIER_TXT = open(arguments[2], "wb")

taille_octet_bin = os.path.getsize(arguments[1])

debut = time.perf_counter()

b = FICHIER_BIN.read(1)[0]
file_utils.fichier = FICHIER_BIN
dico = dico_decompression(b)
P = None

while True:
    w = (dico.get_len() - 1).bit_length()
    code = file_utils.lire_code(w)
    if code is None:
        break

    M = dico.get_phrase(code)
    FICHIER_TXT.write(M)

    if P is not None:
        dico.ajout_entree(P + M)
    P = M

fin = time.perf_counter()
temps_ms = (fin - debut) * 1000

FICHIER_BIN.close()
FICHIER_TXT.close()

taille_octet_txt = os.path.getsize(arguments[2])

DECOMPRESSION_TXT = open("decompression.txt", "a", encoding="utf-8")
DECOMPRESSION_TXT.write(arguments[1] + ";")
DECOMPRESSION_TXT.write(arguments[2] + ";")
DECOMPRESSION_TXT.write(str(taille_octet_bin) + ";")
DECOMPRESSION_TXT.write(str(taille_octet_txt) + ";")
DECOMPRESSION_TXT.write(format(temps_ms, ".3f") + "\n")
DECOMPRESSION_TXT.close()