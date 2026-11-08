import sys
import os 
import file_utils 

arguments = sys.argv

FICHIER_TXT = open(arguments[1], "r" , encoding="utf-8")
FICHIER_BIN = open(arguments[2] , "ab")

b = 24 

if len(arguments) == 4 : 
    b = int(arguments[3])


#traitement  
 
 
 
FICHIER_BIN.close()
FICHIER_TXT.close()