"""
ESERCIZIO – Monitoraggio Temperature Giornaliere Client–Server in Python
con GUI
Contesto reale
Un’azienda che si occupa di monitoraggio ambientale e climatico deve realizzare
un sistema per la raccolta e l’elaborazione delle temperature giornaliere rilevate in
una determinata area (es. laboratorio scolastico, serra, magazzino refrigerato).
Ogni giorno vengono effettuate due rilevazioni di temperatura:
 una alle ore 12:00
 una alle ore 24:00
Un operatore inserisce i dati tramite un client con interfaccia grafica, che li invia a
un server centrale incaricato di analizzarli.
Obiettivo dell’esercizio
Sviluppare un’applicazione Client–Server in Python che consenta:
 l’invio delle temperature giornaliere
 il calcolo di statistiche complessive da parte del server

Specifiche tecniche
�� Server (console)
Il server deve:
1. Mettersi in ascolto su una porta scelta dallo studente
2. Accettare la connessione di un client
3. Ricevere la stringa contenente i dati di più giorni
4. Per ogni giorno:
o separare data, temperatura delle 12:00 e temperatura delle 24:00
o convertire le temperature in valori numerici
5. Calcolare:
o temperatura media complessiva (su tutte le rilevazioni)
o temperatura massima registrata
o temperatura minima registrata
6. Preparare una risposta formattata, ad esempio:
Numero giorni analizzati: 3
Numero rilevazioni totali: 6

Temperatura media: 18.85 °C
Temperatura massima: 20.0 °C
Temperatura minima: 16.2 °C
7. Inviare la risposta al client
8. Chiudere correttamente la connessione

Vincoli
 Utilizzare socket TCP
 Il client deve usare Tkinter
 Il server gestisce una richiesta alla volta
 Codice commentato e leggibile

Esempio di utilizzo
Input client:
01/03/2025;18.5;16.2
02/03/2025;19.1;17.0
03/03/2025;20.0;18.4
Risposta server:
Numero giorni analizzati: 3
Numero rilevazioni totali: 6

Temperatura media: 18.87 °C
Temperatura massima: 20.0 °C
Temperatura minima: 16.2 °C
"""
import socket
def calcola_statistiche(dati):
    righe = dati.strip().split('\n')
    num_giorni = len(righe)
    temperature = []

    for riga in righe:
        parti = riga.split(';')
        if len(parti) != 3:
            continue
        try:
            temp_12 = float(parti[1])
            temp_24 = float(parti[2])
            temperature.append(temp_12)
            temperature.append(temp_24)
        except ValueError:
            continue

    if not temperature:
        return None

    num_rilevazioni = len(temperature)
    temp_media = sum(temperature) / num_rilevazioni
    temp_massima = max(temperature)
    temp_minima = min(temperature)

    risposta = (
        f"Numero giorni analizzati: {num_giorni}\n"
        f"Numero rilevazioni totali: {num_rilevazioni}\n\n"
        f"Temperatura media: {temp_media:.2f} °C\n"
        f"Temperatura massima: {temp_massima:.2f} °C\n"
        f"Temperatura minima: {temp_minima:.2f} °C\n"
    )
    return risposta
def main():
    HOST = 'localhost'
    PORT = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server in ascolto su {HOST}:{PORT}...")
        conn, addr = s.accept()
        with conn:
            print(f"Connessione stabilita con {addr}")
            dati = conn.recv(1024).decode('utf-8')
            print("Dati ricevuti:")
            print(dati)
            risposta = calcola_statistiche(dati)
            if risposta is None:
                risposta = "Nessuna temperatura valida ricevuta."
            conn.sendall(risposta.encode('utf-8'))
            print("Risposta inviata al client.")
if __name__ == "__main__":
    main()
root = tk.Tk()
root.title("Invio Temperature Giornaliere - Stazione Meteo")
text_input = tk.Text(root, height=15, width=50)
text_input.pack(pady=10)
send_button = tk.Button(root, text="Invia dati", command=send_data)
send_button.pack(pady=10)
root.mainloop()
