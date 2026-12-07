import time

TXT_BLANC: str = '\033[0m'
TXT_VERT: str = '\033[92m'
TXT_ROUGE: str = '\033[91m'
TXT_JAUNE: str = '\033[33m'
TXT_BLEU: str = '\033[94m'
TXT_VIOLET: str = '\033[0;35m'

# Fonctions de narration/dialogues

def txt(texte: str, delai: float = 0.07) -> None:
    """Écris le texte lentement.
    
    ARGS:
        texte = le texte à écrire
        delai = le délai en secondes entre chaque lettre"""
    
    for char in texte:
        print(char, end="", flush=True)
        time.sleep(delai)
    print()

def nar(texte: str, delai: float = 0.07) -> None:
    """Cette fonction fait le texte du narrateur
    
    ARGS:
        texte = le texte à écrire
        delai = le délai en secondes entre chaque lettre"""

    txt(TXT_JAUNE + texte + TXT_BLANC)

# combat

def menuChoix(choix1: str, choix2: str, choix3: str = "", choix4: str = "", choix5: str = "") -> int:
    """Menu de choix du joueur
    
    ARGS:
        Choix 1 et 2 obligatoires. (Sinon ça ne s'appelle pas un choix)
        Les autres choix sont inexistants. Total: 5
        
    Return:
        la réponse en int du joueur"""

    txt(TXT_BLEU + "Choix:\n==============" + TXT_BLANC)
    print(f"\nChoix 1: {choix1}\nChoix 2: {choix2}")
    if choix3:
        print(f"Choix 3: {choix3}")
        if choix4:
            print(f"Choix 4: {choix4}")
            if choix5:
                print(f"Choix 5: {choix5}")

    # CONTINUER ICI POUR LE INPUT