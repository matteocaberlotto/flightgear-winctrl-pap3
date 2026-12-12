# WINCTRL PAP3 MCP • FlightGear • 0.1
Prototipo per 737-800YV. GPL v3, vedi LICENSE. Protocollo e mappa LCD derivati da [rswilem/winctrl-xplane-plugin](https://github.com/rswilem/winctrl-xplane-plugin), src/include/products/pap3-mcp. Nessun componente X-Plane richiesto.

## Prova in FlightGear
1. Chiudi SimAppPro, X-Plane e probe.py. Collega il PAP3 prima di avviare FlightGear. Copia Input/HID/PAP3.xml in FG_ROOT/Input/HID/PAP3.xml (cartella data del simulatore). Se esiste già un profilo per lo stesso dispositivo, conservane una copia fuori da HID e tieni attivo un solo profilo. Nessuna modifica al Logitech.
2. Avvia il 737-800YV, a terra e senza pausa. Cerca [PAP3] open nella console. Il profilo abilita i comandi solo con /sim/aero uguale a 737-800YV.
3. Imposta 10000 col mouse sul MCP. Attendi 10000 sul PAP3, poi ruota uno scatto orario e uno antiorario. Verifica 10100 e 10000 anche nel cockpit. Prova poi 9900 e 12000 col mouse. Gli altri campi LCD restano vuoti. ALT HOLD non viene comandato.
4. Debug > Browse Internal Properties. Controlla /it-autoflight/input/alt, /input/pap3/alt-ft (ultimo valore preparato), /input/pap3/tx (richieste di invio, non conferme USB). Il timer prepara un report ogni 30 ms circa durante gli aggiornamenti. Durante una rotazione rapida il display può saltare valori intermedi.
5. Se manca open, cerca il nome esatto del dispositivo nel log HID di FlightGear e aggiungilo come elemento name nel file, poi riavvia. I nomi inclusi sono candidati. Se manca ALT step, controlla i nomi degli eventi con debug-events attivo. Gli indici 23/24 sono zero-based nel plugin di riferimento. Se il log segnala no output report, conserva il messaggio completo con ID. Se compare un errore Nasal, conserva anche la prima riga e lo stack. Per disinstallare rimuovi il solo PAP3.xml e riavvia.

## Test USB facoltativo e indipendente
A FlightGear chiuso, da questa cartella con Python 3 e accesso HID al dispositivo, esegui in un ambiente virtuale

    python -m pip install hidapi
    python probe.py

Su macOS/Linux usa python3 se necessario. Il test cerca 4098:bf0f. Se trova più interfacce stampa gli indici e richiede python probe.py --index N. Mostra 12345 per due secondi, poi 10000. Ruota lentamente ALT e confronta terminale e LCD. Ctrl+C chiude il test. Il test imposta la luminosità LCD al massimo e può lasciare visibile l'ultima quota fino alla disconnessione. Nessuna connessione a FlightGear.

## Verifiche
Il payload dei segmenti ALT è stato confrontato con drawDigit del sorgente C++ da 0 a 49900 ft per probe.py e per una traduzione JavaScript della funzione renderP. XML verificato come ben formato. Restano da verificare il runtime Nasal, l'associazione HID e il pannello reale.
