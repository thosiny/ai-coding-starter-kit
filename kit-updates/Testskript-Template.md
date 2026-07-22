# Testskript — <Feature/Paket> (story-basiert)

> **Zweck:** Ein wiederholbares Testskript, das EINE User Story bis zu ihren Testschritten und dem Abgleich Ist/Soll durchzieht. Bedient **Stufe A** (Mensch, Human-in-the-Loop) und **Stufe B** (Playwright) aus derselben Quelle.
> **Wer füllt es:** `/write-spec` erzeugt das Skelett (Story + AC + leere Schritte) mit der Spec. Der **Orchestrator** löst die **Testdaten** (echte IDs/Login via Supabase-MCP) auf und schreibt die Schritt-Erwartungen. Ablage: `docs/tests/<PROJ>-<feature>.md` (lebende Datei).
> **Sprache:** Klartext (K1) — der Mensch muss jeden Schritt ohne Rückfrage ausführen können.

## Story-Bezug (das Bindeglied)
- **Feature:** PROJ-<x> — <Klartext-Name>
- **Story:** „Als <Rolle> möchte ich <Ziel>, um <Nutzen>."
- **Erwarteter Mehrwert (aus der Story):** <der messbare Nutzen — wird in Schritt <n> ausdrücklich geprüft>
- **Geprüfte Abnahmekriterien:** AC<..>, AC<..> (jedes AC taucht unten als Given/When/Then-Schritt auf)

## Testdaten (real — vom Orchestrator via MCP aufgelöst, nie erfunden)
| Was | Wert |
|---|---|
| Umgebung/URL | <z. B. Vercel-Preview oder http://localhost:3000/...> |
| Rolle / Login | <E-Mail> (Passwort tippt der Mensch) |
| Datensatz-IDs | <echte IDs, z. B. Session / Teilnehmer> |
| Startzustand | <sauberer Ausgangszustand, z. B. „0 Painpoints"> |

## Vorbedingungen
- [ ] Migration(en) angewendet: <Nr.> · Typen neu generiert
- [ ] Code-Stand: <Branch/Commit> · Dev-Server läuft **oder** Preview-URL erreichbar
- [ ] Als <Rolle> eingeloggt

## Testschritte (je Schritt: Aktion → erwartetes Ergebnis)
> Given/When/Then-Stil. Jeder Schritt trägt sein AC. Häkchen = Ist == Soll.

### Schritt 1 — <Kurzname> · (AC<..>)
- **Gegeben:** <Vorbedingung/Ausgangslage>
- **Wenn:** <konkrete Aktion, Klick für Klick, mit echten Beispielwerten>
- **Dann (Soll):**
  - [ ] <sichtbares erwartetes Ergebnis 1>
  - [ ] <sichtbares erwartetes Ergebnis 2>

### Schritt 2 — <Kurzname> · (AC<..>)
- **Gegeben:** …
- **Wenn:** …
- **Dann (Soll):**
  - [ ] …

### Schritt N — Mehrwert-Check · (Story-Nutzen)
- **Wenn:** <die Handlung, die den versprochenen Nutzen zeigt>
- **Dann (Soll):**
  - [ ] Der erwartete Mehrwert ist eingetreten: <messbare Beobachtung>

## Nachbereitung / Cleanup
- [ ] Angelegte Testdaten entfernt (Orchestrator via MCP) — Startzustand wiederhergestellt

## Ergebnis-Log
| Datum | Stufe | Lauf | Ergebnis | Nicht gesetzte Häkchen / Befund |
|---|---|---|---|---|
| YYYY-MM-DD | A (HITL) | 1 | bestanden / Befund | <nur die Abweichungen> |
| YYYY-MM-DD | B (Playwright) | 1 | grün / rot | <Datei in e2e/> |

---
**Abnahmeregel (Tor 2):** abnahmereif, wenn **alle AC-Häkchen der Stufe A gesetzt** sind **und** Stufe B grün ist — nachweisbar in diesem Log. Der Mehrwert-Check (Schritt N) ist ein AC-gleichwertiges Pflicht-Häkchen. Rückführung zur Anforderung erfolgt über die Story oben.
