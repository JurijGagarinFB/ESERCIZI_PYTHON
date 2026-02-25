"""
Ordini in una pizzeria
Obiettivo:
Realizzare un’applicazione client–server per la gestione degli ordini di una pizzeria.

Requisiti del server:
gestire un menu con prezzi;
ricevere l’ordine dal client;
calcolare il totale;
applicare eventuali promozioni.

Requisiti Client:
(Versione console)
scelta delle pizze tramite menu testuale;
inserimento quantità;
stampa del totale ordine.

(Versione GUI)
menu visuale delle pizze;
selezione tramite checkbox o liste;
visualizzazione del conto finale.
Gestione degli errori
quantità ≤ 0;
input non numerici;
prodotti non validi.
"""

import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))

    while True:
        risposta = input("Inserisci il numero da provare: ")
        client_socket.sendall(risposta.encode())

        dati = client_socket.recv(1024).decode()
        print("Risposta dal server:", dati)

        if dati == "Indovinato!":
            break

    client_socket.close()

if __name__ == "__main__":
    start_client()