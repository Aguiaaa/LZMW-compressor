import sys
import os 
import file_utils 
import Trie
arguments = sys.argv

FICHIER_TXT = open(arguments[1], "r" , encoding="utf-8")
FICHIER_BIN = open(arguments[2] , "ab")

b = 24 

if len(arguments) == 4 : 
    b = int(arguments[3])

taille_max_dict = 2 ** b 
dict = Trie()
 
 
FICHIER_BIN.close()
FICHIER_TXT.close()