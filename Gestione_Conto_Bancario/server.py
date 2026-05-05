import socket

def calcola(saldo_str, limite_str, prelevato_str, tipo, importo_str):
    saldo = float(saldo_str)
    lim = float(limite_str)
    prelevato = float(prelevato_str)
    
    if tipo == "D":
        importo = float(importo_str)
        comm = round(importo * 0.005, 2)
        saldo = saldo + importo - comm
        esito = "D +" + str(importo) + " Comm:" + str(comm) + " Saldo:" + str(round(saldo, 2))
        
    elif tipo == "P":
        importo = float(importo_str)
        if importo > saldo:
            esito = "ERRORE Prelievo " + str(importo) + " saldo insufficiente"
        elif prelevato + importo > lim:
            esito = "ERRORE Prelievo " + str(importo) + " limite superato"
        else:
            comm = round(importo * 0.01, 2)
            saldo = saldo - importo - comm
            prelevato = prelevato + importo
            esito = "P -" + str(importo) + " Comm:" + str(comm) + " Saldo:" + str(round(saldo, 2))
            
    elif tipo == "INTERESSI":
        interessi = 0.0
        if saldo > 0:
            interessi = round(saldo * 0.02, 2)
            saldo = saldo + interessi
        esito = "Interessi:" + str(interessi) + " Saldo:" + str(round(saldo, 2))
        
    return str(round(saldo, 2)) + ";" + str(round(prelevato, 2)) + ";" + esito

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 12345))
    server.listen(1)
    
    while True:
        conn, addr = server.accept()
        dati = conn.recv(1024).decode()
        parti = dati.split(";")
        
        risultato = calcola(parti[0], parti[1], parti[2], parti[3], parti[4])
        
        conn.send(risultato.encode())
        conn.close()

if __name__ == "__main__":
    start_server()