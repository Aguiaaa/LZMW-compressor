class Trie:
    def __init__(self, b=24):
        self.entree_compteur = 256
        self.d = {i: [i, None] for i in range(256)}
        self.len = 256
        self.max_taille = 2 ** b

    def get_entree_compteur(self):
        return self.entree_compteur

    def get_biggest_prefixe(self, texte, indice):
        actuelle = self.d[texte[indice]]
        code_valide = actuelle[0]
        fin_valide = indice + 1

        i = indice + 1
        while actuelle[1] is not None and i < len(texte):
            octet = texte[i]
            if octet in actuelle[1]:
                actuelle = actuelle[1][octet]
                if actuelle[0] is not None:
                    fin_valide = i + 1
                    code_valide = actuelle[0]
            else:
                return texte[indice:fin_valide], code_valide
            i = i + 1

        return texte[indice:fin_valide], code_valide

    def ajout_entree(self, e):  # e est de type bytes et de longueur > 1
        taille_e = len(e)
        if taille_e <= 1:
            raise ValueError("l'entree doit etre > 1")

        if self.len >= self.max_taille:  # dictionnaire gelé
            return

        actuelle = self.d[e[0]]
        i = 1
        while i < taille_e - 1:
            if actuelle[1] is None:
                actuelle[1] = {}
            octet = e[i]
            if octet not in actuelle[1]:
                actuelle[1][octet] = [None, None]
            actuelle = actuelle[1][octet]
            i = i + 1

        if actuelle[1] is None:
            actuelle[1] = {}
        octet = e[i]
        if octet not in actuelle[1]:
            actuelle[1][octet] = [self.entree_compteur, None]
            self.entree_compteur = self.entree_compteur + 1
            self.len = self.len + 1
        elif actuelle[1][octet][0] is None:
            actuelle[1][octet][0] = self.entree_compteur
            self.entree_compteur = self.entree_compteur + 1
            self.len = self.len + 1

    def get_code_c(self, mot):  # part du principe que le mot est valide et existe dans l'arbre
        actuelle = self.d[mot[0]]
        i = 1
        while i < len(mot):
            actuelle = actuelle[1][mot[i]]
            i = i + 1
        return actuelle[0]

    def has_prefixe_e(self, e):
        if len(e) == 1:
            return True
        actuelle = self.d[e[0]]
        i = 1
        while actuelle[1] is not None and i < len(e) - 1:
            if e[i] not in actuelle[1]:
                return False
            actuelle = actuelle[1][e[i]]
            i = i + 1

        if actuelle[1] is not None and e[i] in actuelle[1]:
            return actuelle[1][e[i]][0] is not None
        return False

    def get_len(self):
        return self.len
