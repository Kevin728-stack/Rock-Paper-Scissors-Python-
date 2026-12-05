import random

optionen = ["Schere", "Stein", "Papier"]

# Wer schlägt wen? (Schlüssel gewinnt gegen den Wert)
gewinnt_gegen = {
    "Schere": "Papier",
    "Stein": "Schere",
    "Papier": "Stein",
}

spieler_punkte = 0
computer_punkte = 0

print("Schere, Stein, Papier!")

while True:
    user_input = input("Wähle Schere, Stein oder Papier (oder 'exit' zum Beenden): ").capitalize()

    if user_input == "Exit":
        print("Danke fürs Spielen!")
        print(f"Endergebnis: Du {spieler_punkte} - Computer {computer_punkte}")
        break

    if user_input not in optionen:
        print("Ungültige Eingabe. Bitte wähle Schere, Stein oder Papier.")
        continue

    computer = random.choice(optionen)
    print(f"Du hast {user_input} gewählt und der Computer hat {computer} gewählt.")

    if user_input == computer:
        print("Unentschieden!")
    elif gewinnt_gegen[user_input] == computer:
        print("Du hast gewonnen!")
        spieler_punkte += 1
    else:
        print("Der Computer hat gewonnen!")
        computer_punkte += 1

    print(f"Punktestand: Du {spieler_punkte} - Computer {computer_punkte}")
