"""
Bazaj Francesco     5F      3. Gestione magazzino
Scrivi un programma che gestisca un magazzino di prodotti.
Ogni prodotto è descritto da: nome, prezzo e quantità disponibile.
Il programma deve:
● salvare i prodotti in una lista di dizionari (o liste)
● usare una funzione per calcolare il valore totale del magazzino
● usare un ciclo per trovare il prodotto con il valore totale più alto (prezzo × quantità)
● creare una lista dei prodotti esauriti (quantità = 0)
● stampare un riepilogo finale
"""
print("Inserisci il numero di prodotti da registrare:")
num_prodotti = int(input())
magazzino = []
for _ in range(num_prodotti):
    print("Inserisci il nome del prodotto:")
    nome = input()
    print("Inserisci il prezzo del prodotto:")
    prezzo = float(input())
    print("Inserisci la quantità disponibile del prodotto:")
    quantita = int(input())
    magazzino += [{"nome": nome, "prezzo": prezzo, "quantita": quantita}]
def calcola_valore_totale(magazzino):
    valore_totale = 0
    for prodotto in magazzino:
        valore_totale += prodotto["prezzo"] * prodotto["quantita"]
    return valore_totale
valore_totale_magazzino = calcola_valore_totale(magazzino)
prodotto_valore_massimo = None
valore_massimo = -1
prodotti_esauriti = []
for prodotto in magazzino:
    valore_prodotto = prodotto["prezzo"] * prodotto["quantita"]
    if valore_prodotto > valore_massimo:
        valore_massimo = valore_prodotto
        prodotto_valore_massimo = prodotto
    if prodotto["quantita"] == 0:
        prodotti_esauriti += [prodotto]
print(f"Valore totale del magazzino: {valore_totale_magazzino:.2f}")
if prodotto_valore_massimo:
    print(f"Prodotto con il valore totale più alto: {prodotto_valore_massimo['nome']} (Valore: {valore_massimo:.2f})")
else:
    print("Nessun prodotto nel magazzino.")
print("Prodotti esauriti:")
for prodotto in prodotti_esauriti:
    print(f"- {prodotto['nome']}")