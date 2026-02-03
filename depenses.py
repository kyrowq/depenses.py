depenses = []

# affichage du menu et gestion des choix
while True:
    print("\n1. Ajouter une dépense")
    print("2. Voir les dépenses")
    print("3. Voir le total")
    print("4. Quitter")

    choix = input("Choix :")

    # si l’utilisateur choisit 1 on ajoute une dépense
    if choix == "1":
        nom = input("Nom de la dépense :")
        montant = float(input("Montant (€):"))
        depenses.append(montant)
        print("Dépense ajoutée")

    # si l’utilisateur choisit 2 on affiche la liste des dépenses
    elif choix == "2":
        print("\nDépenses :")
        for i, d in enumerate(depenses, 1):
            print(f"{i}. {d} €")

    # si l’utilisateur choisit 3 on calcule et affiche le total des dépenses
    elif choix == "3":
        total = sum(depenses)
        print(f"\nTotal des dépenses : {total} €")
    
    # si l’utilisateur choisit 4 on quitte le programme
    elif choix == "4":
        print("Au revoir !")
        break