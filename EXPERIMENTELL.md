# Experimentelle Funktionen – Paperless Manager

Stand: 2026-12-13 · Version: 1.0.0b2

Diese Funktionen sind **ungeprüft**, aber seit 1.0.0b2 **immer aktiv und sichtbar**. Es gibt keinen Hauptschalter, keinen Einzelschalter und keine Kartenoption `show_experimental` mehr; gespeicherte Werte (`experimental_enabled`, `exp_edit`) werden ignoriert. Jede Funktion trägt in der Karte das Badge „Experimentell“ mit grünem Haken („funktioniert“) und rotem Kreuz („Problem“); nach einer Rückmeldung verschwindet es für diese Version. Die Liste steht in der Karte im Zahnrad-Tab unter „Einstellungen“. Wer das Bearbeiten sperren will, setzt in der Karte `read_only: true`.

## Offen (noch zu prüfen)

| Funktion | Schlüssel | Seit | Warum experimentell | Was zu prüfen ist | Status |
|---|---|---|---|---|---|
| Dokumente und Namen bearbeiten | `edit` | 1.0.0b1 | Neu gebaut. Schreibt in Paperless-ngx. Bisher nur gegen einen simulierten Paperless-Server und Karten-Testdaten geprüft, nicht gegen eine echte Instanz und nicht in einer echten Home-Assistant-Installation. | 1) Als Administrator ein Dokument öffnen (Abschnitt „Bearbeiten“ mit Badge). 2) Dokument öffnen, Titel ändern, speichern: stimmt der Titel in Paperless? 3) Korrespondent und Dokumenttyp setzen und wieder auf „keiner“ stellen. 4) Tags an- und abwählen (Posteingangs-Tag entfernen). 5) Erstellungsdatum und Archivnummer ändern (doppelte Archivnummer muss abgelehnt werden). 6) Korrespondent, Dokumenttyp und Tag umbenennen. 7) Mit einem Paperless-Benutzer ohne Änderungsrecht: Meldung „Rechte fehlen“. | offen |

## Geprüft (Historie)

| Funktion | Geprüft am | In Version | Bestätigt von |
|---|---|---|---|
| – | – | – | – |
