---
title: "E-Mail und Nachrichten"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-002"
status: "Stabile Version v1.1.0"
lang: de
---

# Gestaltung

Neue HTML-Nachrichten SOLLTEN (SHOULD) Arial 11 pt, #202124 verwenden. Antworten und Weiterleitungen SOLLTEN Arial 11 pt, #34495E verwenden. Markenname in der Signatur: Courier New 10 pt, #526B57.

Jede RELAY-E-Mail-Signatur MUSS nach einer Leerzeile mit zwei ASCII-Bindestrichen und genau einem Leerzeichen beginnen, gefolgt von einem Zeilenumbruch. Die nächste Zeile lautet im englischen Beispiel Best regards,. Das abschließende Leerzeichen im Klartext beibehalten.

```text
Confirmed. Please proceed.

-- 
Best regards,
[Operator name]
n0hup // RELAY
n0hup.nl
Connection lost. Mission continues.
```

Antworten DÜRFEN (MAY) eine kompakte Signatur mit Operatorname und n0hup // RELAY verwenden. Aussagekräftige Betreffzeilen nutzen; bei formeller Korrespondenz From, Date, To und Subject erhalten. In technischen Diskussionen nur relevante Passagen mit > zitieren, weitere Ebenen mit >> und >>>. Vollständige Aufzeichnungen getrennt aufbewahren.

| Outlook für Mac | Empfehlung |
|---|---|
| CC anzeigen | ON |
| BCC anzeigen | OFF |
| Sich selbst automatisch hinzufügen | Do not add |
| Separates Verfassen-Fenster | ON |
| Senden rückgängig machen | 10 Sekunden, soweit unterstützt |
| Original einrücken | OFF |
| Originalformat verwenden | OFF, wenn geeignet |
| Nur ausgewählten Text beantworten | OFF |
| Original nach Senden schließen | ON |
| Zuordnung | From, Date, To, Subject |
| Serienmail-Konto | Vorgesehenes Konto prüfen; Eurodesign nur für Eurodesign-Arbeit |

Klartext SOLLTE 72 Zeichen pro Zeile anstreben; bei Format=Flowed SOLLTEN 78 Zeichen einschließlich Zitatzeichen und Leerzeichen nicht überschritten werden. HTML-Fließtext nicht manuell umbrechen. Festes Layout für Code und ASCII-Diagramme erhalten. Darstellung im hellen und dunklen Modus prüfen.

Postfächer: relay@n0hup.nl (allgemein), engage@n0hup.nl (Kunden/Verträge), talent@n0hup.nl (Personalgewinnung).

Automatische Betreffzeilen: [RELAY][CATEGORY] Description, Kategorien INCIDENT, MAINTENANCE, RELEASE, SECURITY, RECOVERY oder REPORT. Message-ID, In-Reply-To und References in der Mailbibliothek erhalten.

Referenzen: [RFC 3676](https://www.rfc-editor.org/rfc/rfc3676.html) und [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html). Der Signaturtrenner ist eine etablierte Klartextkonvention; Leerzeile und Platzierung der Grußformel sind RELAY-spezifisch.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |

## RFC- und RSC-Hyperlinks / 1.1.1

2026-12-09. RFC- und RSC-Hyperlinks.
