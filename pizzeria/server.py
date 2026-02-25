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
import threading

host = 'localhost'
port = 12345

serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSock.bind((host, port))
serverSock.listen(5)
print("Server in ascolto sulla porta 12345...")


pizze = {
    "Margherita": 5.0,
    "Diavola": 5.5,
    "Capricciosa": 5.5,
    "Quattro Formaggi": 6.0,
    "Bomba": 7.0,
    "Texana": 6.5
}

def pizzaInstance(conn, addr):
    print(f"Connessione stabilita con {addr}.")

    while True:

        arrayPizzeScelte = conn.recv(1024).decode()

        pizzaScelta = arrayPizzeScelte.split(",")[0]
        print(f"Ricevuta {pizzaScelta} da {addr}")
        if pizzaScelta not in pizze:
            conn.sendall("Pizza non valida".encode())
        
        numeroPizze = arrayPizzeScelte.split(",")[1]
        print(f"Ricevute {numeroPizze} pizze da {addr}")
        if not numeroPizze.isdigit() or int(numeroPizze) <= 0:
            conn.sendall("Impossibile ordinare questo numero di pizze".encode())
        break


    conn.close()
    print(f"Connessione con {addr} chiusa.")

def calcoloPromozione():


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 12345))
    server_socket.listen(5)
    print("Server in ascolto sulla porta 12345...")

    while True:
        conn, addr = server_socket.accept()
        client_thread = threading.Thread(
            target=pizzaInstance, args=(conn, addr)
        )
        client_thread.start()
if __name__ == "__main__":
    start_server()