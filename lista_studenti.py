"""
Bazaj Francesco     5F      1) lista di studenti
L’utente inserisce per ogni studente: nome e una lista di voti (numeri interi da 1 a 10).
Il programma deve:
● salvare i dati in una lista di liste (o lista di dizionari)
● usare una funzione per calcolare la media dei voti di ogni studente
● usare un ciclo per determinare:
    ○ lo studente con la media più alta
    ○ lo studente con la media più bassa
● creare una nuova lista con i nomi degli studenti promossi (media ≥ 6)
● stampare un riepilogo finale con nome, media e stato (promosso / bocciato)
"""
print("Inserisci il numero di studenti da registrare:")
num_studenti = int(input())
studenti = []
for _ in range(num_studenti):
    print("Inserisci il nome dello studente:")
    nome = input()
    voti = []
    print("Inserisci i voti dello studente (inserisci -1 per terminare):")
    while True:
        voto = int(input())
        if voto == -1:
            break
        voti += [voto]
    studenti += [[nome, voti]]
def calcola_media(voti):
    somma = 0
    for voto in voti:
        somma += voto
    return somma / len(voti) if len(voti) > 0 else 0
media_alta = -1
media_bassa = 11
studente_alto = ""
studente_basso = ""
promossi = []
for studente in studenti:
    nome = studente[0]
    voti = studente[1]
    media = calcola_media(voti)
    if media > media_alta:
        media_alta = media
        studente_alto = nome
    if media < media_bassa:
        media_bassa = media
        studente_basso = nome
    if media >= 6:
        promossi += [nome]
    stato = "promosso" if media >= 6 else "bocciato"
    print(f"Studente: {nome}, Media: {media:.2f}, Stato: {stato}")
print(f"\nStudente con la media più alta: {studente_alto} ({media_alta:.2f})")
print(f"Studente con la media più bassa: {studente_basso} ({media_bassa:.2f})")
print("Studenti promossi:", ", ".join(promossi))