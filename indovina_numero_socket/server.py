import socket
import random
import threading

def gameInstance(conn, addr):
    numero_da_indovinare = random.randint(1, 100)
    print(f"Connessione stabilita con {addr}. Numero da indovinare: {numero_da_indovinare}")

    while True:
        data = conn.recv(1024).decode()
        guess = int(data)
        print(f"Ricevuto {guess} da {addr}")
        if guess < numero_da_indovinare:
            conn.sendall("Troppo basso".encode())
        elif guess > numero_da_indovinare:
            conn.sendall("Troppo alto".encode())
        else:
            conn.sendall("Indovinato!".encode())
            break
    conn.close()
    print(f"Connessione con {addr} chiusa.")

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 12345))
    server_socket.listen(5)
    print("Server in ascolto sulla porta 12345...")

    while True:
        conn, addr = server_socket.accept()
        client_thread = threading.Thread(
            target=gameInstance, args=(conn, addr)
        )
        client_thread.start()
if __name__ == "__main__":
    start_server()