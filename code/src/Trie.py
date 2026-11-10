class Trie :
    entree_compteur = 256 
    def __init__(self):
        self.d = {chr(i) : (format(i, '08b'), {}) for i in range(256)}
        self.len = len(self.d)
              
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
    
    def ajout_entree(self , e) : 
        phrase = e[0]
        actuelle = self.d[phrase]
        i = 1
        while i < len(e) - 1 : 
        
            phrase = phrase + e[i]
            if phrase not in actuelle[1] : 
                actuelle[1][phrase] = (None , {})
                
            actuelle = actuelle[1][phrase]
            i = i + 1 
        phrase = phrase + e[i]
        if phrase not in actuelle[1] or actuelle[1][phrase][0] is None:
            actuelle[1][phrase] = (format(self.entree_compteur, '08b') , {})
            self.entree_compteur = self.entree_compteur + 1 
            self.len = self.len + 1 
            
    def get_len(self) :
        return self.len 
    
    def get_d(self) : 
        return self.d 
        
x = Trie()
x.ajout_entree("ab")
print(x.get_d())
        