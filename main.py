#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")


#### Fonctions secondaires


def read_data(filename):
    """
    Lit le contenu d’un fichier texte et retourne une liste de mots.

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: liste des mots présents dans le fichier

    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, 'r', encoding='utf-8') as file:
        mots = [mot.strip() for mot in file]
    return mots


def ensemble_mots(filename):
    """
    Retourne l’ensemble (set) des mots contenus dans un fichier.

    Args:
        filename (str): nom du fichier

    Returns:
        set: ensemble des mots

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """
    Retourne le sous-ensemble des mots de n lettres.

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous-ensemble des mots de n lettres
    """
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """
    Retourne le sous-ensemble des mots contenant la chaîne s.

    Args:
        mots (set): ensemble de mots
        s (str): chaîne de caractères recherchée

    Returns:
        set: sous-ensemble des mots contenant s
    """
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """
    Retourne les mots de n lettres commençant par 'start' et finissant par 'stop'.

    Args:
        mots (set): ensemble de mots
        start (str): préfixe
        stop (str): suffixe
        n (int): longueur du mot

    Returns:
        set: sous-ensemble correspondant
    """
    return {
        mot for mot in mots
        if len(mot) == n and mot.startswith(start) and mot.endswith(stop)
    }


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """
    Effectue une recherche complexe :
    - mots dont la longueur est entre nmin et nmax
    - commençant par un élément de lstart
    - contenant une chaîne de lmid (non en position initiale/finale)
    - se terminant par un élément de lstop

    Args:
        mots (set): ensemble de mots
        lstart (list): préfixes
        lmid (list): motifs intermédiaires
        lstop (list): suffixes
        nmin (int): longueur minimale
        nmax (int): longueur maximale

    Returns:
        set: sous-ensemble des mots correspondants
    """
    result = set()
    for mot in mots:
        n = len(mot)
        if nmin <= n <= nmax:
            if any(mot.startswith(s) for s in lstart):
                if any(m in mot[1:-1] for m in lmid):
                    if any(mot.endswith(s) for s in lstop):
                        result.add(mot)
    return result


#### Fonction principale


def main():
    """Fonction principale : vérifie le bon fonctionnement des fonctions secondaires."""
    # Lecture des mots
    mots = read_data(FILENAME)
    print([mots[i] for i in [24499, 28281, 57305, 118091, 199316, 223435, 336455]])

    # Passage en ensemble
    ens = ensemble_mots(FILENAME)
    print([mot for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"] if mot in ens])

    # Mots de 7 lettres
    m7 = mots_de_n_lettres(ens, 7)
    print(f"Nombre de mots de 7 lettres : {len(m7)}")
    print("Exemples :", random.sample(list(m7), 5))

    # Mots contenant des lettres particulières
    mk = mots_avec(ens, 'k')
    print(f"Nombre de mots avec 'k' : {len(mk)}")
    print(random.sample(list(mk), 5))

    moo = mots_avec(ens, 'oo')
    print(f"Nombre de mots avec 'oo' : {len(moo)}")
    print(random.sample(list(moo), 5))

    # Recherches plus complexes
    print("Mots de 14 lettres commençant par 'z' :", cherche1(ens, 'z', '', 14))
    print("Mots de 18 lettres se terminant par 'z' :", cherche1(ens, '', 'z', 18))
    print("Mots de 17 lettres commençant par 'sur' et finissant par 'ons' :", cherche1(ens, 'sur', 'ons', 17))

    # Recherche complexe avec ç
    consonnes = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n",
                 "p", "q", "r", "s", "t", "v", "w", "x", "z"]
    voyelles = ["a", "e", "i", "o", "u", "y"]
    print(cherche2(ens, consonnes, ["ç"], voyelles, 8, 12))


if __name__ == "__main__":
    main()






















# def main():
#     mots = liste_mots(FILENAME)
    
#     print( [ mots[i] for i in [24499, 28281, 57305, 118091, 199316, 223435, 336455] ])
#     # ['bachi-bouzouks', 'bayadères', 'coloquintes', 'ectoplasmes', 'macchabées', 'oryctéropes', 'zouaves']
    
#     print([ mot for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"] if mot in mots ])
#     # ['dangerosité', 'gratifiant']
    
#     m7 = mots_de_n_lettres(mots, 7)
#     print(len(m7))
#     # # 27945 mots de 7 lettres
#     print( random.sample(list(m7), 5))

#     mk = mots_avec(mots, 'k')
#     print(len(mk))
#     # # 1621 mots contenant un k
#     print( random.sample(list(mk), 5))

#     m7k = m7 & mk
#     print(len(m7k))
#     # 180 mots de 7 lettres contenant un k

#     mw = mots_avec(mots, 'w')
#     mkw = mk & mw
#     print(len(mkw))
#     # 32 mots contenant un k ET un w

#     mz = mots_avec(mots, 'z')
#     print(len(mz))
#     # 35177 mots contenant un z

#     m_z = { mot for mot in mz if mot.startswith('z')}
#     print(len(m_z))    
#     # 796 mots commençant par z

#     mz_ = { mot for mot in mz if mot.endswith('z')}
#     print(len(mz_))    
#     # 33118 mots terminant par z

#     mznt = mz - m_z - mz_
#     print(len(mznt))
#     # print()
#     # # 1330 mots avec z en position non terminale

#     print(m_z & mz_)

#     print(mznt&mk)

#     m_k = { mot for mot in mk if mot.startswith('k')}
#     print(len(m_k))    
#     # 491 mots commençant par k

#     mk_ = { mot for mot in mk if mot.endswith('k')}
#     print(len(mk_))    
#     # 84 mots terminant par k

#     mknt = mk - m_k - mk_
#     print(len(mknt))
#     # print()
#     # 1052 mots avec k en position non terminale

#     print(mknt&mz)


# if __name__ == "__main__":
#     main()
