"""
Bazaj Francesco     5F      2) Statistiche su una sequenza di numeri
Scrivi un programma che chieda all’utente di inserire una lista di numeri interi.
Usa funzioni e cicli per:
● calcolare la media dei numeri
● contare quanti numeri sono sopra la media e quanti sotto
● creare una nuova lista contenente solo i numeri maggiori della media
● determinare la lunghezza della sequenza più lunga di numeri consecutivi uguali
"""
print("Inserisci una lista di numeri interi separati da spazio:")
input_numeri = input()
numeri = []
for n in input_numeri.split():
    numeri += [int(n)]
def calcola_media(lista):
    somma = 0
    for num in lista:
        somma += num
    return somma / len(lista) if len(lista) > 0 else 0
media = calcola_media(numeri)
sopra_media = 0
sotto_media = 0
numeri_maggiori_media = []
for num in numeri:
    if num > media:
        sopra_media += 1
        numeri_maggiori_media += [num]
    elif num < media:
        sotto_media += 1
lunghezza_massima = 1
lunghezza_corrente = 1
for i in range(1, len(numeri)):
    if numeri[i] == numeri[i - 1]:
        lunghezza_corrente += 1
        if lunghezza_corrente > lunghezza_massima:
            lunghezza_massima = lunghezza_corrente
    else:
        lunghezza_corrente = 1
print(f"Media dei numeri: {media:.2f}")
print(f"Numeri sopra la media: {sopra_media}")
print(f"Numeri sotto la media: {sotto_media}")
print("Numeri maggiori della media:", numeri_maggiori_media)
print(f"Lunghezza della sequenza più lunga di numeri consecutivi uguali: {lunghezza_massima}")