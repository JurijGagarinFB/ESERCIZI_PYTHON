"""
Bazaj Francesco     5F      4. Analisi di una frase
Scrivi un programma che chieda all’utente di inserire una frase.
Usa liste, cicli e funzioni per:
● separare la frase in una lista di parole
● contare quante volte compare ogni parola
● trovare la parola più lunga e quella più corta
● creare una lista delle parole che compaiono più di una volta
"""
print("Inserisci una frase:")
frase = input()
parole = frase.split()
def conta_parole(parole):
    conteggio = {}
    for parola in parole:
        if parola in conteggio:
            conteggio[parola] += 1
        else:
            conteggio[parola] = 1
    return conteggio
conteggio_parole = conta_parole(parole)
parola_piu_lunga = ""
parola_piu_corta = parole[0] if parole else ""
for parola in parole:
    if len(parola) > len(parola_piu_lunga):
        parola_piu_lunga = parola
    if len(parola) < len(parola_piu_corta):
        parola_piu_corta = parola
parole_multiple = []
for parola, conteggio in conteggio_parole.items():
    if conteggio > 1:
        parole_multiple += [parola]
print("Conteggio delle parole:")
for parola, conteggio in conteggio_parole.items():
    print(f"- {parola}: {conteggio} volte")
print(f"Parola più lunga: {parola_piu_lunga} (lunghezza: {len(parola_piu_lunga)})")
print(f"Parola più corta: {parola_piu_corta} (lunghezza: {len(parola_piu_corta)})")
print("Parole che compaiono più di una volta:", ", ".join(parole_multiple))