import sys
import os
import file_utils
from Trie import Trie
import time

arguments = sys.argv

FICHIER_TXT = open(arguments[1], "rb")
FICHIER_BIN = open(arguments[2] , "wb")

COMPRESSION_TXT = open("compression.txt", "a", encoding="utf-8")
COMPRESSION_TXT.write(arguments[1] + ";")
COMPRESSION_TXT.write(arguments[2] + ";")
taille_octet_txt = os.path.getsize(arguments[1])
COMPRESSION_TXT.write(str(taille_octet_txt) + ";")

b = 24

if len(arguments) == 4 :
    b = int(arguments[3])

FICHIER_BIN.write(b.to_bytes(1, byteorder="big"))
file_utils.fichier = FICHIER_BIN

taille_max_dict = 2 ** b
trie = Trie()
P = None
i = 0
data = FICHIER_TXT.read().decode("latin-1")
count_code = 0
taille_fichier = len(data)

debut = time.time()

while i < taille_fichier :
    M = trie.get_biggest_prefixe(data, i)
    taille_trie = trie.get_len()
    code = trie.get_code_c(M)
    w = (taille_trie - 1).bit_length()
    dernier = (i + len(M) >= taille_fichier)
    file_utils.ecrire_code(int(code, 2), w, dernier)
    count_code = count_code + 1
    if P is not None :
        PM = P + M
        if  taille_trie < taille_max_dict and not (trie.has_prefixe_e(PM)) :
            trie.ajout_entree(PM)
    P = M
    i = i + len(M)


fin = time.time()
temps_ms = (fin - debut) * 1000

FICHIER_BIN.close()
FICHIER_TXT.close()

taille_octet_bin = os.path.getsize(arguments[2])
COMPRESSION_TXT.write(str(taille_octet_bin) + ";")
taux_de_compression = 0
if taille_octet_txt > 0 :
    taux_de_compression = taille_octet_bin / taille_octet_txt
COMPRESSION_TXT.write(format(taux_de_compression, ".5f") + ";")
COMPRESSION_TXT.write(str(temps_ms) + ";")
COMPRESSION_TXT.write(str(b) + ";")
COMPRESSION_TXT.write(str(count_code) + ";")
COMPRESSION_TXT.write(str(trie.get_len()))
COMPRESSION_TXT.write("\n")

COMPRESSION_TXT.close()
