class Trie :
    entree_compteur = 256 
    def __init__(self):
        self.d = {chr(i) : (format(i, '08b'), {}) for i in range(256)}
        self.len = 256
              
    def get_entree_compteur(self) : 
        return self.entree_compteur
    
    def get_biggest_prefixe(self , texte , indice) : 

        i = indice + 1
        
        if i >= len(texte) : 
            return texte[indice]
        
        phrase = texte[indice] 
        prefixe_valide = phrase
        actuelle = self.d[texte[indice]]
        
        while not (actuelle[1] == {}) and  i < len(texte) :
            
            phrase = phrase + texte[i]
              
            if phrase in actuelle[1] : 
                actuelle = actuelle[1][phrase]
                if not (actuelle[0] is None) : 
                    prefixe_valide = phrase 
            else : 
                return prefixe_valide 
            
            i = i + 1 
            
        return prefixe_valide 
    
    def ajout_entree(self , e) : # e est d'une longueur > 1 car tout les codes de longueur 1 sont initialisés à la base 
        taille_e = len(e)
        if taille_e <= 1 : 
            raise ValueError("l'entree doit etre > 1")
            
        phrase = e[0]
        actuelle = self.d[phrase]
        i = 1
        while i < taille_e - 1 : 
        
            phrase = phrase + e[i]
            if phrase not in actuelle[1] : 
                actuelle[1][phrase] = (None , {})
                
            actuelle = actuelle[1][phrase]
            i = i + 1 
        phrase = phrase + e[i]
        if phrase not in actuelle[1] or actuelle[1][phrase][0] is None:
            enfants = {}
            if phrase in actuelle[1] :
                enfants = actuelle[1][phrase][1]
            actuelle[1][phrase] = (format(self.entree_compteur, '08b') , enfants)
            self.entree_compteur = self.entree_compteur + 1 
            self.len = self.len + 1 
            
    def get_code_c(self , mot) : # part du principe que le mot est valide et existe dans l'arbre 
        phrase = mot[0]
        actuelle = self.d[phrase]
        i = 1 
        while i < len(mot) : 
            if phrase == mot : 
                return actuelle[0]
            phrase = phrase + mot[i]
            
            actuelle = actuelle[1][phrase]
            i = i + 1 
        return actuelle[0]
    
    def has_prefixe_e(self , e) :
        if len(e) == 1 : # il existe forcement e car toutes les entrées de longueur 1 existe à la base 
            return True 
        phrase = e[0]
        actuelle = self.d[phrase]
        i = 1 
        while actuelle[1] != {} and i < len(e) - 1 : 
            phrase = phrase + e[i]
            if not (phrase in actuelle[1]) : 
                return False 
            else : 
                actuelle = actuelle[1][phrase]
            i = i + 1 
                
        phrase = phrase + e[i] 
        if phrase in actuelle[1] : 
            if actuelle[1][phrase][0] is not None :
                return True 
            return False 
        return False 
         
        
    def get_len(self) :
        return self.len 
    
    def get_d(self) : 
        return self.d 
        


