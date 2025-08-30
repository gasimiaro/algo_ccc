s = input()

# Dictionary to map substrings to their replacements
replacements = {
    ":loud_laugh:": "XD",
    ":slight_smile:": ":)",
    ":stuck_out_tongue:": ":p",
    ":open_mouth:": ":o",
    ":disappointed:": ":("
}

# Iterate over the dictionary items and apply replacements
for old, new in replacements.items():
    s = s.replace(old, new)

print(s)


##############################################################################################
##############################################################################################

from itertools import groupby

##############################################################################################
##############################################################################################

#swich case
fruit = input("Enter a fruit: ").lower()

match fruit:
  case "apple":
    print("An apple a day keeps the doctor away!")
  case "banana":
    print("Potassium power!")
  case "orange":
    print("Full of vitamin C!")
  case _:
    print("I don't know that fruit.")



##############################################################################################
##############################################################################################
#collections

from collections import Counter

# Compte les occurrences des lettres dans une chaîne
s = "Hello, world!"
c = Counter(s)

# Accès au nombre d'occurrences de chaque lettre
print(c["l"])  # Affiche 3
##############################################################################################

from collections import Counter

# Sample data (list of words)
words = ["apple", "banana", "orange", "apple", "grape", "apple"]

# Create a Counter
word_counts = Counter(words)

# Get all elements and counts (sorted by frequency)
all_common = word_counts.most_common()
print("All common words and counts:", all_common)

# Get the 2 most frequent words and counts
two_most_common = word_counts.most_common(2)
print("Two most common words and counts:", two_most_common)


#output
All common words and counts: [('apple', 3), ('banana', 1), ('orange', 1), ('grape', 1)]
Two most common words and counts: [('apple', 3), ('banana', 1)]


##############################################################################################
from collections import deque

# Création d'une file d'attente
d = deque()

# Ajout d'éléments
d.append(1)
d.appendleft(2)

# Accès aux éléments
print(d[0])  # Affiche 2 (premier élément)
print(d[-1])  # Affiche 1 (dernier élément)




##############################################################################################
##############################################################################################
#itertools


import itertools

# Combinaisons de 2 éléments parmi 4
comb = itertools.combinations([1, 2, 3, 4], 2)

# Affichage de chaque combinaison
for c in comb:
  print(c)
##############################################################################################
import itertools

# Produit cartésien de deux listes
prod = itertools.product([1, 2], ["a", "b"])

# Affichage de chaque paire
for p in prod:
  print(p)
##############################################################################################
import itertools

# Permutations de 3 éléments
perm = itertools.permutations([1, 2, 3])

# Affichage de chaque permutation
for p in perm:
  print(p)
##############################################################################################

import itertools

# Original sequence
words = ["apple", "banana", "orange", "apple", "grape"]

# Grouping by first letter
grouped_words = itertools.groupby(words, key=lambda word: word[0])

# Iterating over groups
for key, group in grouped_words:
  print(key, list(group))

    # [k for k, g in groupby('AAAABBBCCDAABBB')] --> A B C D A B
    # [list(g) for k, g in groupby('AAAABBBCCD')] --> AAAA BBB CC D


