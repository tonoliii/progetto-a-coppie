import string
 
# Legge il file
 
with open("commedia.txt", "r", encoding="utf-8") as f:
 
    righe = f.readlines()
 
num_righe = len(righe)
 
# Trasformo il testo in lista di parole, senza punteggiatura
 
parole = []
 
for riga in righe:
 
    riga = riga.lower()
 
    for p in string.punctuation:
 
        riga = riga.replace(p, "")
 
    parole.extend(riga.split())
 
num_parole = len(parole)
 
# Calcolo frequenze
 
frequenze = {}
 
for parola in parole:
 
    frequenze[parola] = frequenze.get(parola, 0) + 1
 
 
# Funzioni per le azioni del menu
 
def mostra_num_righe():
 
    print("\nNumero di righe:", num_righe)
 
def mostra_num_parole():
 
    print("\nNumero totale di parole:", num_parole)
 
def mostra_parole_frequenti():
 
    print("\nPrime 10 parole più frequenti:")
 
    for _ in range(10):
 
        if not frequenze:
 
            break
 
        parola_max = max(frequenze, key=frequenze.get)
 
        print(parola_max, ":", frequenze[parola_max])
 
        del frequenze[parola_max]
 
def cerca_parola():
 
    parola = input("\nInserisci la parola da cercare: ").lower()
 
    print(f"La parola '{parola}' compare {frequenze.get(parola, 0)} volte.")
 
 
# Menu
while True:
    print("\n--- MENU ---")
    print("1. Mostra numero di righe")
    print("2. Mostra numero totale di parole")
    print("3. Mostra le 10 parole più frequenti")
    print("4. Cerca frequenza di una parola specifica")
    print("5. Esci")
 
    scelta = input("\nScegli un'opzione (1-5): ")
 
    if scelta == "1":
        mostra_num_righe()
    elif scelta == "2":
        mostra_num_parole()
    elif scelta == "3":
        mostra_parole_frequenti()
    elif scelta == "4":
        cerca_parola()
    elif scelta == "5":
        print("Uscita dal programma. ")
        break
    else:
        print("Scelta non valida. Riprova.")
 
 