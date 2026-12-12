# FlightGear • WINCTRL 3N PAP • v0.2
Prova della manopola ALT sul 737-800YV. Nessuna scrittura HID verso il display fisico in questo profilo.

A FlightGear chiuso sostituisci il profilo di prova con Input/HID/WINCTRL/PAP3.xml nella cartella data attiva. Mantieni una sola copia attiva del profilo. Nessuna modifica al Logitech. Avvia il 737-800YV e verifica il messaggio [PAP3] DEVICE CONNECTED!

Imposta 10000 ft sul MCP virtuale. Uno scatto orario deve dare 10100, uno antiorario 10000. Prova anche dieci scatti rapidi. Il log [PAP3] ALT = mostra la rilettura di /it-autoflight/input/alt. Limiti 0 e 49900 ft. Se /sim/aero non corrisponde a 737-800YV o la proprietà manca, il log lo segnala e la quota resta invariata.

probe.py è il test USB opzionale della v0.1, separato da FlightGear. Non occorre eseguirlo. Usa solo a simulatore chiuso perché invia comandi al display. Riferimento per protocollo e indici dei pulsanti https://github.com/rswilem/winctrl-xplane-plugin (GPLv3, vedi LICENSE).
