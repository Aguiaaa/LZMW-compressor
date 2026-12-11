class dico_decompression : 
    def __init__(self, b=24):
        self.entree_compteur = 256
        self.codes = [bytes([i]) for i in range(256)]
        self.presents = set(self.codes)
        self.len = 256
        self.max_taille = 2 ** b

    def get_entree_compteur(self):
        return self.entree_compteur

    def get_phrase(self, code):
        return self.codes[code]

    def ajout_entree(self, e): 
        if len(e) <= 1:
            raise ValueError("l'entree doit etre > 1")

        if self.len >= self.max_taille: 
            return

        if e not in self.presents:
            self.codes.append(e)
            self.presents.add(e)
            self.entree_compteur = self.entree_compteur + 1
            self.len = self.len + 1

    def has_prefixe_e(self, e):
        return e in self.presents

    def get_len(self):
        return self.len
        