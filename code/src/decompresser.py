import sys
import os 
import file_utils 

arguments = sys.argv


FICHIER_BIN = open(arguments[1] , "rb")
FICHIER_TXT = open(arguments[2], "a" , encoding="utf-8")


#traitement  



FICHIER_BIN.close()
FICHIER_TXT.close()

