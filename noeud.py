#!/usr/bin/env python
"""
Script permettant de lire un texte en entree, puis :
  * Estimer une loi de probabilité à partir des fréquences des caractères
  * Calculer l'entropie de cette loi de probabilités
  * Créer un codage de Huffman à partir de cette loi de probabilité
  * Calculer l'efficacité de ce codage sur le texte donné en entrée
  * Calculer l'efficacité de ce codage sur de nouveaux textes
"""

import math
from collections import Counter

################################################################################

class Noeud():    
  """
  Classe représentant un noeud de l'arbre binaire. Tout noeud contient un fils
  `gauche, un fils `droit` (qui peuvent être vides -> `None`), mais aussi une
  fréquence (égale à la somme des fréquences de ses fils). Optionnellement, on
  peut ajouter un symbole sur certains noeuds, notamment sur les feuilles pour
  obtenir un codage préfixe.
  """
  def __init__(self, freq, sym="", gauche=None, droit=None):
    self.gauche = gauche
    self.droit = droit
    self.freq = freq
    self.sym = sym

  ##############################################################################
  
  def __str__(self):
    """Fonction appelée automatiquement quand on `print(Node)`"""
    return Noeud.str_rec(self).strip()
  
  ##############################################################################
  
  @staticmethod
  def str_rec(n, tab='', pre='─'):
    """Affichage récursif de l'arbre"""    
    compl = '│ ' if pre == '├' else '  '     
    return f"{tab}{pre}─{n.freq} {f'({n.sym})' if n.sym else ''}\n" + \
           Noeud.str_rec(n.droit, tab + compl, '├' if n.gauche else '└') + \
           Noeud.str_rec(n.gauche, tab + compl, '└') if n else ""
 
 ###############################################################################
  
  def __lt__(self, autre):
    """Fonction appelée pour comparer des noeuds par fréquence dans `sorted`"""
    return self.freq < autre.freq
 
################################################################################

# Vos fonctions ici
