# Testfälle — PROJ-<n> <Klartext-Name>

> **Zweck:** Alle Testfälle eines Features an einem Ort — nummeriert, jeder mit Bezug zu seiner
> User Story und den Anforderungen, die er nachweist. Wird abgearbeitet, bis jeder Testfall
> **geschlossen** ist. Ersetzt das frühere „Testskript je Build".
> **Wer füllt es:** `/write-spec` erzeugt die Testfall-Köpfe (Nummer, Story, Anforderungen,
> Kriterium). Der **Orchestrator** ergänzt Testdaten, Zugang, URL und die Schritte **vor** Tor 1.
> **Ablage:** `docs/tests/PROJ-<n>-<feature>.md` (lebende Datei).
> **Sprache:** Klartext (K1) — jeder Schritt muss ohne Rückfrage ausführbar sein.

## Kopf
- **Feature:** PROJ-<n> — <Klartext-Name>
- **Anforderungen im Umfang:** REQ-<…>, REQ-<…>
- **Teststrategie (vom Menschen gewählt, T4):** schlank | Standard | voll (mit Explorationsrunde)
- **Stand:** <Datum> · geschlossen: <n> von <n>

## Testumgebung — fertig vorbereitet (T3, Bringschuld der Maschine)
> Der Mensch klickt nur. Er schreibt **kein SQL**, setzt **keine URL zusammen** und **räumt nichts auf**.

| Was | Wert |
|---|---|
| URL (vollständig, anklickbar) | https://<…>/<pfad>/<echte-id> |
| Rolle / Zugang | <E-Mail> — Passwort tippt der Mensch |
| Vorbereitete Testdaten | <was angelegt wurde, mit echten IDs> |
| Ausgangszustand | <z. B. „Liste leer, keine Einträge"> |
| Aufräumen nach dem Test | **macht der Orchestrator** (MCP) — nichts zu tun |

## Abdeckung: Maschine oder Mensch? (T7)
> Voreinstellung ist **M**. Jedes **H** braucht eine Begründung.
> Klartext für den Menschen: „Von <n> Testfällen prüft die Maschine <m>, du prüfst <h>."

| Testfall | Spur | Prüfart | Ablaufart | Begründung (nur bei H) |
|---|---|---|---|---|
| TC-<n>-01 | M | Vitest-Integrationstest | skriptfähig | — |
| TC-<n>-02 | M | Playwright-Rauchtest | skriptfähig | — |
| TC-<n>-03 | M | Verhaltens-Eval | skriptfähig | — |
| TC-<n>-04 | H | Mensch | explorativ | Tonfall/Dialogqualität — nicht maschinell beurteilbar |

---

## Testfälle

### TC-<n>-01 — <Kurzname>
- **Story:** PROJ-<n>/PKT-<m> · **Anforderungen:** REQ-<…> · **Kriterium:** AC<…>
- **Spur:** M | H · **Ablaufart:** skriptfähig | explorativ
- **Status:** offen | bestanden (<Datum>) | gefallen → BUG-<xx>
- **Gegeben:** <Ausgangslage>
- **Wenn:** <konkrete Aktion, Klick für Klick, mit echten Beispielwerten>
- **Dann (Soll):**
  - [ ] <sichtbares erwartetes Ergebnis 1>
  - [ ] <sichtbares erwartetes Ergebnis 2>

### TC-<n>-02 — <Kurzname>
- **Story:** … · **Anforderungen:** … · **Kriterium:** …
- **Spur:** … · **Ablaufart:** … · **Status:** …
- **Gegeben / Wenn / Dann (Soll):** …

### TC-<n>-<letzte> — Mehrwert-Check
- **Story:** PROJ-<n>/PKT-<m> · **Anforderungen:** <…> · **Kriterium:** Story-Nutzen
- **Wenn:** <die Handlung, die den versprochenen Nutzen zeigt>
- **Dann (Soll):**
  - [ ] Der erwartete Mehrwert ist eingetreten: <messbare Beobachtung>

---

## Explorationsrunde (nur bei Strategie „voll" oder auf Vorschlag nach dem Bau, T6)
- **Durchgeführt am:** <Datum> · **Dauer:** <…>
- **Ergebnis getrennt erfasst:**

| Beobachtung | Art | Wohin | Nummer |
|---|---|---|---|
| <…> | Fehler | Befundliste | BUG-<xx> |
| <…> | neue Anforderung | `docs/requirements.md` + neue Story | REQ-<…> → PROJ-<n>/PKT-<m> |

> **Keine Beobachtung ohne Nummer.** Was hier keine Nummer bekommt, wird weder gebaut noch
> getestet noch wiedergefunden. Es gibt keinen Fließtext-Abschnitt „Feedback-Runde" mehr.

## Übersicht (für das Tor-2-Briefing, T8)

| Testfall | Kurzname | Story | Anforderung | Spur | Status |
|---|---|---|---|---|---|
| TC-<n>-01 | <…> | PROJ-<n>/PKT-<m> | REQ-<…> | M | bestanden (<Datum>) |

---
**Abnahmeregel (Tor 2):** abnahmereif, wenn **jeder Testfall geschlossen** ist, der
Mehrwert-Check bestanden ist, `docs/tests/PROJ-<n>-befunde.md` keine offenen Einträge hat und
alle neuen Anforderungen aus der Explorationsrunde als `REQ-` + Story erfasst sind.
**Einmal-Regel (T7):** Zu jedem Befund, den der Mensch gefunden hat, entsteht im selben Fix-Zug
ein automatischer Test, der ihn künftig fängt.
**Abdeckungs-Report (T2):** Aus den Zeilen „Story" und „Anforderungen" oben lässt sich jederzeit
der Report Anforderung → Story → Testfall → Ergebnis erzeugen. Deshalb ist das Format Pflicht.
