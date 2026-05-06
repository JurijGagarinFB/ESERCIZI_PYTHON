import socket

def start_client():
    saldo = input("Saldo iniziale: ")
    limite = input("Limite giornaliero: ")
    prelevato_oggi = "0"
    storico = ""
    
    while True:
        print("1.Operazione")
        print("2.Esci")
        scelta = input("Scelta: ")
        
        if scelta == "1":
            tipo = input("Tipo (D/P): ")
            
            if tipo == "D" or tipo == "P":
                importo = input("Importo: ")
                
                messaggio = saldo + ";" + limite + ";" + prelevato_oggi + ";" + tipo + ";" + importo
                
                client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                client.connect(("127.0.0.1", 12345))
                client.send(messaggio.encode())
                
                risposta = client.recv(1024).decode()
                client.close()
                
                parti = risposta.split(";")
                saldo = parti[0]
                prelevato_oggi = parti[1]
                esito = parti[2]
                
                print(esito)
                storico = storico + esito + "\n"
            else:
                print("Tipo non valido")
            
        elif scelta == "2":
            messaggio = saldo + ";" + limite + ";" + prelevato_oggi + ";INTERESSI;0"
            
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect(("127.0.0.1", 12345))
            client.send(messaggio.encode())
            
            risposta = client.recv(1024).decode()
            client.close()
            
            parti = risposta.split(";")
            saldo_finale = parti[0]
            
            print("\nSTORICO:")
            print(storico)
            print("SALDO FINALE: " + saldo_finale)
            break

if __name__ == "__main__":
    start_client()
