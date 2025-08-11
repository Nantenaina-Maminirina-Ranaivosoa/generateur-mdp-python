import random

lettres_minuscules = "abcdefghijklmnopqrstuvwxyz"
lettres_majuscules = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
chiffres = "0123456789"
symboles = "!@#$%^&*()-_=+[]{}|;:,.<>?/"

tous_les_caracteres = lettres_minuscules + lettres_majuscules + chiffres + symboles

# Demander la longueur du mot de passe
longueur = int(input("Longueur du mot de passe : "))

# S'assurer qu'il y a au moins un caractère de chaque type
mot_de_passe = [
    random.choice(lettres_minuscules),
    random.choice(lettres_majuscules),
    random.choice(chiffres),
    random.choice(symboles),
]

# Compléter avec des caractères aléatoires jusqu'à la longueur demandée
mot_de_passe += [random.choice(tous_les_caracteres) for _ in range(longueur - 4)]

# Mélanger l'ordre des caractères
random.shuffle(mot_de_passe)

# Convertir en chaîne de texte
mot_de_passe_final = "".join(mot_de_passe)

print("Mot de passe généré :", mot_de_passe_final)
