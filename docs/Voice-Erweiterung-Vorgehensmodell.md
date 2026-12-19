# Voice-Erweiterung des Vorgehensmodells (v0.1 — 10.12.2026)

> **Ergänzung zu** `docs/Agenten-Vorgehensmodell.md` und `docs/Projekt-Blueprint-Techstack.md` —
> ersetzt nichts. Gilt für Projekte, in denen eine Anwendung **gesprochen** mit Menschen redet
> (Telefon-Agent, Sprach-Widget). Erster Anwendungsfall: Voice-Agent-POC.
> Die Dialogregeln für Sprache stehen getrennt in `.claude/rules/dialog-voice.md` (v0.1, unbewiesen).
>
> **Status:** Die Abläufe hier (Init aus Bestandsdokument, Abnahme mit Go/Stopp-Messung, Meilenstein-Bauplan) sind
> Verfahrensregeln und sofort anwendbar. Die **Sprach-Teststufen (§3)** sind eine Hypothese über
> den besten Testaufbau; sie werden im Voice-Agent-POC erprobt und danach bestätigt oder angepasst.

Jeder Abschnitt folgt **Was → Warum → Ergebnis**.

---

## 1. Init aus Bestandsdokument (statt Interview)

**Was:** Liegen die Anforderungen schon in einem Dokument vor (Konzept, Leitfaden, Pflichtenheft),
führt `/init` **kein** Interview. Ablauf:

1. **Lesen:** Der Agent liest das/die Quelldokument(e) vollständig.
2. **Entwürfe erzeugen**, ohne Rückfrage:
   - `docs/PRD.md` (Vision, Zielgruppe, Epics, Roadmap, Erfolgskriterien, Constraints, Non-Goals),
   - `docs/requirements.md` mit `REQ-<Bereich>-<Nr>` je Anforderung (T1-Format),
   - `features/INDEX.md` (Epics-Tabelle + Features, Status „Roadmap"),
   - `docs/Golden-Thread.md`, `docs/Meilensteine.md` (§5).
3. **Herkunft je Zeile (D14):** Jede Anforderung trägt `Quelle: <Dokument>, <Abschnitt>`.
   Was im Quelldokument fehlt oder sich widerspricht, wird **nicht** aufgefüllt, sondern als
   `LÜCKE:` bzw. `WIDERSPRUCH:` eingetragen.
4. **Nur die Lücken fragen:** eine Frage je Lücke, mit Empfehlung (Grill-Me), gebündelt in **einem**
   Fragebogen statt einzeln.
5. **Echo + Challenge + Start Projekt** wie gewohnt (Vorgehensmodell §4).

**Warum:** Das Interview von `/init` fragt ab, was schon geschrieben steht — genau die nicht
wertstiftende Arbeit, die das System abschaffen soll. Die Herkunftszeile verhindert, dass der Agent
„plausible" Anforderungen erfindet, die niemand bestellt hat.

**Ergebnis:** Vom Konzept zu Start Projekt in einem Durchgang; dein Input = Lückenfragen + Freigabe.

---

## 2. Stack-Erweiterung für Sprach-Agenten (bewusste Abweichung vom festen Stack)

**Was:** Der feste Stack (Blueprint §1) bleibt für Web-Oberfläche, Datenbank und Portal. Für die
Sprache kommt eine **zweite Laufzeit** dazu. Abweichung dokumentiert und freigegeben bei Start M0
(Fundament-Meilenstein), nach Alternativenvergleich (Vorgehensmodell §11).

| Baustein | Technologie | Aufgabe in Alltagssprache |
|---|---|---|
| Sprach-Agent | **LiveKit Agents (Python)**, gehostet auf LiveKit Cloud (Region eu-central) | nimmt Anrufe und Browser-Gespräche an, führt das Gespräch |
| Sprachmodell | **Gemini 3.8 Live** über Vertex AI (Location `eu`) oder LiveKit Inference (EU-Endpunkt) | hört und spricht, ruft Werkzeuge |
| Telefonie | **Twilio** (eigenes Konto, SIP zum EU-Endpunkt von LiveKit) | echte Rufnummer, Weiterleitung an Menschen |
| Werkzeuge | **MCP-Server / API-Routen in Next.js** auf Vercel (Frankfurt) | Geschäftslogik und Sperren (Politik-Schicht) |
| Daten | **Supabase** (Frankfurt) wie gehabt | Gesprächsprotokoll, Buchungen, Konfiguration |
| Tracing | **Langfuse** (EU) | Nachvollziehen jedes Gesprächs |

**Ordnerstruktur (Monorepo):**

```
<projekt>/
├── web/          # Next.js-App aus dem Kit (Portal, Testseite, Token-Endpunkt, MCP-Werkzeuge)
├── agent/        # Python-Sprach-Agent (uv, pytest), eigener Test-Befehl
├── supabase/migrations/
├── evals/voice/  # Szenarien, Personas, Testmatrix der Sprach-Tests (§3)
├── docs/  features/  .claude/   # wie im Kit
```

**Einwegtüren (nach der Einrichtung nicht mehr änderbar, deshalb im Scaffold fest vorgegeben):**
LiveKit-Projekt mit **EU-Datenregion** anlegen · Agent nach **eu-central** deployen.

**Zusätzliche Mensch-Eingriffe beim Scaffold:** Konten LiveKit (EU-Projekt), Google Cloud (Vertex AI,
Abrechnung), Twilio (bezahltes Konto, Regulatory Bundle für die Rufnummer). Der Agent liefert je
Dienst den Klickpfad; Schlüssel trägt nur der Mensch ein.

**Env-Vorlage — zusätzliche Zeilen:**

```bash
# ── LiveKit ─ cloud.livekit.io → Projekt → Settings → Keys
LIVEKIT_URL=
LIVEKIT_API_KEY=
LIVEKIT_API_SECRET=
# ── Sprachmodell ─ "vertex" (Location eu) oder "inference" (LiveKit, EU-Endpunkt)
MODEL_ROUTE=
GOOGLE_CLOUD_PROJECT=
# ── Telefonie ─ console.twilio.com → Account Info
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TRANSFER_TO=        # Test-Mobilnummer für die Weiterleitung an Menschen
# ── Tracing ─ cloud.langfuse.com (EU) → Settings → API Keys
LANGFUSE_PUBLIC_KEY=
LANGFUSE_SECRET_KEY=
```

**Warum:** Ein Sprach-Agent braucht dauerhafte Audio-Verbindungen, die in Vercel-Funktionen nicht
laufen; Logik und Daten bleiben trotzdem im bekannten Stack. Ein Monorepo hält beide Laufzeiten mit
einem Werkzeugvertrag zusammen.

**Ergebnis:** `/scaffold` legt beide Teile an; Logik und Sperren liegen weiter dort, wo das Kit sie kennt.

---

## 3. Sprach-Teststufen (Hypothese — wird im POC erprobt)

**Was:** Ein Abnahmekriterium bei Sprache ist **nicht im Browser** beobachtbar, sondern im
**Gesprächsprotokoll** (`call_turns`, `call_steps`), in der **Latenzmessung** oder im **Audio**.

**DoR-Änderung (Vorgehensmodell §5):** „jedes Kriterium beobachtbar im Browser" wird zu
„jedes Kriterium beobachtbar im Browser **oder** im Gesprächsprotokoll, in einer Messung oder im
Audio — mit Angabe, wo".

**Drei Stufen, von billig nach teuer:**

| Stufe | Was läuft | Spur (T7) | Kosten | Findet |
|---|---|---|---|---|
| **V1 Text-Simulation** | Dieselbe System Instruction und dieselben Werkzeuge, Modell im Textmodus; Skript-Dialoge | M, skriptfähig | gering, keine Sprachminuten | Intent-Erkennung, Werkzeugwahl, Reihenfolge (D2), Lücken (D14), Regelverstöße |
| **V2 Simulierte Anrufer** | Ein zweiter Agent spielt Personas (eilig, verwirrt, verärgert, Notfall) per Audio; mit Lärm und Unterbrechungen | M, explorativ | Sprachminuten | Turn-Taking, Unterbrechung (S2), Stille (S1), Latenz, Zahlen-Normalisierung (S3) |
| **V3 Echte Anrufe** | Muttersprachler rufen an, je Sprache | H (Grund: Sprach-/Dialogqualität) | Sprachminuten + Menschenzeit | Menschenähnlichkeit, Akzent, Telefonqualität, Weiterleitung end-to-end |

**Zuordnung zu den Kit-Stufen:** Stufe A je Paket = V1 + gezielte V2-Fälle; Stufe B = V1 als
permanenter Regressionstest (`agent/` mit pytest) + V2-Suite vor jeder Welle, die Prompt oder
Werkzeuge berührt (Verhaltens-Eval, N = 5); V3 nur für H-Fälle und zur Abnahme mit Go/Stopp-Messung.

**Kosteneinheit (Ergänzung zu T11):** zusätzlich **Gesprächsminute** (Sprachminute je Anruf); jede
Kostenmeldung nennt Minuten **und** Kosten je Minute.

**Warum:** Sonst bekäme kein Sprach-Paket eine DoR, und jeder Test wäre ein teurer echter Anruf.
V1 fängt die meisten Fehler ohne Sprachkosten; Menschen hören nur dort zu, wo nur Menschen urteilen können.

**Ergebnis:** Maschine vor Mensch (T7) gilt auch für Sprache.

---

## 4. Abnahme Mx mit Go/Stopp-Messung und POC-Gate — Validierungs-Entscheidung

**Was:** Für Vorhaben, die etwas **beweisen** sollen (POC, Spike, Pilot), ist die Abnahme eines
Validierungs-Meilensteins eine **Abnahme Mx mit Go/Stopp-Messung**; am Ende der Phase steht das
**POC-Gate** (früher „Tor V" bzw. „Gate V0 … V-POC"). Das Release-Gate bleibt für Releases.

**Was der Orchestrator vorlegt:**
1. **Messbericht** je Erfolgskriterium: Ziel · gemessen · Anzahl Fälle · je Sprache/Variante.
2. **Kosten Soll-Ist** (T11) und **offene Befunde**.
3. **Echo + Challenge** (Vorgehensmodell §4), inkl. der Frage: „Was würde das Ergebnis kippen?"
4. **Empfehlung:** **Go** · **Go mit Auflagen** (welche, bis wann) · **No-Go** mit Ausweichpfad
   (z. B. anderes Modell, anderer Anbieter, Scope kleiner).

**Regel:** Ein Kriterium ohne Messung gilt als **nicht erfüllt**, nicht als „vermutlich ok".
Zielwerte werden vor der Messung festgelegt und danach nicht verschoben (T11-Logik).

**Warum:** Ein POC endet nicht mit einer Abnahme, sondern mit einer Entscheidung, ob weiter
investiert wird. Ohne festes Gate wird diese Entscheidung aus dem Bauch getroffen.

**Ergebnis:** Jeder Meilenstein endet mit einer gemessenen, dokumentierten Entscheidung von dir.

---

## 5. Bauplan mit Meilensteinen

**Was:** Neue Datei `docs/Meilensteine.md` — die **einzige** Quelle für Meilensteine. Je Meilenstein:

| Feld | Inhalt |
|---|---|
| ID + Name | `M0`, `M1`, … |
| Ziel | was danach bewiesen bzw. nutzbar ist |
| Validiert Annahme | Nummer aus der Annahmen-Tabelle (z. B. „Annahme 4: Gemini in der EU") |
| Features / Pakete | `PROJ-x` / Wellen |
| Abhängigkeiten | welche Meilensteine vorher abgeschlossen sein müssen |
| Gate | Abnahme Mx mit Go/Stopp-Messung (Validierung) oder Release-Gate |
| Mensch-Aufgaben | Konten, Anträge, Testanrufe — mit Vorlaufzeit |

**Reihenfolge-Prinzipien:** gelten für jedes Projekt und stehen seit v3.9 im Kern —
Vorgehensmodell §12 (Risiko zuerst, Testwerkzeug vor Funktion, Vorlaufzeiten früh anstoßen,
„Muss vorher erledigt sein" je Abnahme). Sprach-Beispiel für eine Vorlaufzeit: der
Rufnummern-Antrag wird im ersten Meilenstein angestoßen.

**Bauplan-Landkarte:** `docs/Bauplan.html` bekommt über den Journey-Spalten eine
**Meilenstein-Leiste** (M0 → M1 → …, je mit Gate und Status). Status kommt weiter **nur** aus
`features/INDEX.md`; die Leiste zeigt Reihenfolge und Abhängigkeiten.

**Warum:** Die bisherige Landkarte zeigt, *wo wir stehen*; der Bauplan muss zusätzlich zeigen,
*in welcher Reihenfolge* und *wo geprüft wird*.

**Ergebnis:** Ein Blick zeigt, was als Nächstes kommt und an welchem Punkt du entscheidest.

---

## Bewusst später (nicht Teil dieser Erweiterung)

- Katalog der Telefonie-Mensch-Aufgaben → wird im Bauplan je Meilenstein geführt (§5).
- Compliance-Gate vor einem Pilot mit echten Firmen (AVV, DSFA, KI-Register) → vor dem MVP.
- Arbeitsteilung Chat vs. Claude Code: Planung im Chat, Bau-Wellen in Claude Code auf dem Mac.
