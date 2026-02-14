import socket
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 12345))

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