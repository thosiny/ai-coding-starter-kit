# Entscheidungsvorlage — <Paket / Meilenstein / Thema> — <Datum>

> **Vorlage** (v3.9, V1 + K-T2). Statt Einzelfragen legt der Product Manager (PM) **alle** Entscheidungen,
> die ein größeres Paket braucht, **gebündelt** vor. Der Mensch entscheidet **einmal**; danach setzt der PM
> mit voller Befugnis um, solange Budget-Rahmen, Projektumfang und Vorhaben eingehalten sind.
> **Ablage:** `docs/entscheidungen/<datum>-<thema>.md` oder als Abschnitt im Arbeitsplan (Start Mx).
> **Grundlage:** Synthese-Bericht der Recherche (`Synthese-Bericht-Template.md`, Abschnitt „Entscheidungen"),
> bei Architekturfragen zusätzlich eine Entscheidungsnotiz (`ADR-Template.md`).
> **Prüfsatz (V1):** Am Ende jedes Meilensteins nennt der Abschlussbericht die Zahl der Rückfragen an den
> Menschen außerhalb von Start Mx und Abnahme Mx — **Ziel 0**, jede einzelne mit Begründung.
> *Beleg (aus einem realen Projekt):* Mit nummerierten Entscheidungen und „alle übernehmen" als Antwortform
> dauerten zwei Entscheidungsrunden je unter einer Minute. Wo Freigaben die Folgeaktion **nicht** wörtlich
> nannten („ja", „direkt mit dem Test beginnen"), hielt der Freigabe-Modus vor Push und Bereitstellung an.

**Worum es hier geht**
- E1 … E<n> — die Entscheidungen dieser Vorlage — **entscheiden** (Antwortform unten)
- <PROJ-x / Mx / weitere Kürzel> — <Klartext-Name> — <was du damit tust>

## 1. Kontext in drei Sätzen
1. _(Was steht an — welches Paket, welcher Meilenstein, welches Ziel?)_
2. _(Warum jetzt — was hängt an der Entscheidung, was wartet?)_
3. _(Worauf die Empfehlungen beruhen — Recherche, Messung, Einschätzung; mit Verweis)_

**Kennzeichnung in dieser Vorlage:** [belegt] = Quelle/Recherche · [gemessen] = eigener Lauf ·
[Einschätzung Claude] = Bewertung des PM, keine Entscheidung des Menschen.

## 2. Entscheidungen

| Nr | Frage | Optionen | **Empfehlung** | Kosten | Folgen | Einwegtür? | Quelle / Recherche |
|---|---|---|---|---|---|---|---|
| E1 | _(eine Frage, in Klartext)_ | a) … · b) … · c) … | _(Option + ein Satz warum)_ | _(Betrag mit Einheit, T11; Zeit)_ | _(was danach passiert, was ausgeschlossen ist)_ | ja / nein | _(Synthese §…, ADR-…, Messung …)_ |
| E2 | | | | | | | |

- **Einwegtür** = lässt sich später nicht oder nur teuer ändern (z. B. Datenregion, Migration in Produktion,
  Anbieterwechsel mit Datenumzug). Einwegtüren stehen einzeln, nie in einer Sammelzeile.
- **Jede Zeile hat eine Empfehlung.** Eine Frage ohne Empfehlung ist nicht entscheidungsreif.

## 3. Prüfbudget-Rahmen je Checkpoint

| Checkpoint / Prüfrunde | Was läuft (exakte Zahl inkl. Zusatz- und möglicher Teilläufe) | Rahmen in USD (inkl. Nachprüfungen) | Grundlage der Schätzung |
|---|---|---|---|
| CP<n> | _(z. B. Probelauf 6 Fälle + volle Runde 48 Fälle + Nachprüfung der gefallenen Fälle)_ | _(z. B. bis 8 USD)_ | _(letzter gemessener Lauf, Kosten-Kompendium Zeile …)_ |

**Innerhalb dieses Rahmens fragt der PM nicht** — er meldet hinterher Soll-Ist (T11, T12). Erst wenn der
Rahmen überschritten würde, kommt eine neue Frage mit Betrag und billigerer Alternative.

## 4. Folgeaktionen mit Freigabe (wörtlich)

Mit „alle übernehmen" (oder der Antwort in Abschnitt 7) gibt der Mensch **genau diese Aktionen** frei.
Der PM **zitiert die passende Zeile** bei jeder Ausführung („Freigabe <Datum>, Zeile F3").

| Nr | Aktion (wörtlich) | Ziel | Bedingung | Höchstbetrag |
|---|---|---|---|---|
| F1 | Push auf `main` | Repository <name> | _(z. B. alle Prüfungen bestanden, Lauf-Nummer gemeldet)_ | — |
| F2 | Deploy des Dienstes <name> | <Umgebung: Test / Produktion> | _(z. B. „Kanal B nachweislich unverändert")_ | — |
| F3 | Migration Nr. <nnn> (<Tabellen>) | <Datenbank / Umgebung> | _(z. B. erst nach Prüfung mit erzwungener Rücknahme)_ | — |
| F4 | Modellläufe <Art> | <Prüfrunde> | innerhalb Prüfbudget §3 | <Betrag> USD |
| F5 | _(weitere Aktion)_ | | | |

**Bricht eine Bedingung**, ist die Freigabe für diese Zeile erloschen; der PM fragt mit Begründung neu.

## 5. Was danach ohne Rückfrage passiert
- _(Liste der Schritte, die der PM selbst entscheidet und ausführt: Wellenschnitt, Modellwahl je Paket,
  Fix-Runden, Zwei-Wege-Türen, Nachprüfungen im Rahmen §3 …)_
- Entscheidungen, Zeitpunkt und Wortlaut gehen **sofort** in die betroffene Spec (Abschnitt
  „Entscheidungen") und in den Arbeitsplan — nicht nur in den Chat.

## 6. Wann der PM trotzdem fragt
Nur bei:
1. **Budget-Überschreitung** (Rahmen §3 oder Monatsbudget aus `docs/Budget-und-Dienste.md`).
2. **Umfangsänderung** (Projektumfang, Vorhaben, ein Feature mehr oder weniger).
3. **Einwegtür außerhalb dieser Vorlage** — feste Liste: Migration in Produktion · Konto- oder
   Abrechnungseinstellungen ändern · Tarifwechsel · Region / Datenstandort · Anbieterwechsel mit Datenumzug ·
   _(projektspezifische Ergänzungen)_.
4. **Geheimnis, Zahlung oder Identitätsnachweis** — das bleibt beim Menschen (V2).
5. **Gebrochene Bedingung** einer Zeile in §4.

## 7. Antwortform
- „**alle übernehmen**" — alle Empfehlungen E1 … E<n> und alle Folgeaktionen F1 … F<n> gelten.
- „**alle übernehmen, Abweichung bei E<x>: <Option / Wortlaut>**" — der Rest gilt wie empfohlen.
- „**Stopp bei E<x>**" — diese Entscheidung ist offen; der PM sagt, was davon abhängt und weiterläuft.

## 8. Protokoll
| Zeitpunkt (Datum, Uhrzeit) | Wortlaut der Antwort (exakt) | Gilt für | eingetragen in |
|---|---|---|---|
| _(…)_ | _(„…")_ | E1–E<n>, F1–F<n> | _(Spec §…, Arbeitsplan §…)_ |

Zeitpunkte und Wortlaut **exakt** übernehmen — nie zusammenfassen, nie runden. *Beleg (aus einem realen
Projekt):* Ein Doku-Agent schrieb „E1–E13 angenommen 23:54"; richtig waren E1–E11 um 23:54, E12/E13
um 21:08 (v3.9, K-T9).
