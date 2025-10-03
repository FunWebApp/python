import math

pi = math.pi

# Initialize results file
with open('Results.txt','w') as file:
    file.write('Ici seront ecrit les resultats des calculs\n')

# Function to write result to file
def write_result(shape, value, unit):
    with open('Results.txt', 'a') as file:
        file.write(f'{shape}: {value:.2f} {unit}\n')

print("Bienvenue! Calculer l'aire de : Triangle_isosel | carre | cercle | cube | rectangle | cylindre")
print("Tapez 'quit' pour sortir du programme.")

while True:
    shape_type = input("\nQuelle forme voulez-vous calculer ? ").strip().lower()
    
    if shape_type == 'quit':
        print("Merci d'avoir utilisé le programme. À bientôt!")
        break

    try:
        if shape_type == 'triangle_isosel':
            hauteur = float(input('Hauteur (cm): '))
            base = float(input('Base (cm): '))
            if hauteur <= 0 or base <= 0:
                print('Ce triangle ne peut pas exister.')
                continue
            result = (hauteur * base) / 2
            unit = "cm²"

        elif shape_type == 'carre':
            cote = float(input('Côté (cm): '))
            if cote <= 0:
                print('Ce carré ne peut pas exister.')
                continue
            result = cote**2
            unit = "cm²"

        elif shape_type == 'rectangle':
            longueur = float(input('Longueur (cm): '))
            largeur = float(input('Largeur (cm): '))
            if longueur <= 0 or largeur <= 0:
                print('Ce rectangle ne peut pas exister.')
                continue
            result = longueur * largeur
            unit = "cm²"

        elif shape_type == 'cercle':
            rayon = float(input('Rayon (cm): '))
            if rayon <= 0:
                print('Ce cercle ne peut pas exister.')
                continue
            result = pi * rayon**2
            unit = "cm²"

        elif shape_type == 'cube':
            cote = float(input('Côté (cm): '))
            if cote <= 0:
                print('Ce cube ne peut pas exister.')
                continue
            result = 6 * cote**2
            unit = "cm²"

        elif shape_type == 'cylindre':
            rayon = float(input('Rayon de la base (cm): '))
            hauteur = float(input('Hauteur (cm): '))
            if rayon <= 0 or hauteur <= 0:
                print('Ce cylindre ne peut pas exister.')
                continue
            result = 2 * pi * rayon * (hauteur + rayon)
            unit = "cm²"

        else:
            print("Forme non reconnue. Choisissez : Triangle_isosel, carre, cercle, cube, rectangle, cylindre.")
            continue

        print(f"L'aire de {shape_type} est : {result:.2f} {unit}")
        write_result(shape_type, result, unit)

    except ValueError:
        print("Veuillez entrer un nombre valide.")

input("\nAppuyez sur Entrée pour quitter...")
