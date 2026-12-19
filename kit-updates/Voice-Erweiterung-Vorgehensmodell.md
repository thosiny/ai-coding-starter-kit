# Voice-Erweiterung des Vorgehensmodells (v0.2 — 19.12.2026)

> **Ergänzung zu** `docs/Agenten-Vorgehensmodell.md` und `docs/Projekt-Blueprint-Techstack.md` —
> ersetzt nichts. Gilt für Projekte, in denen eine Anwendung **gesprochen** mit Menschen redet
> (Telefon-Agent, Sprach-Widget). Erster Anwendungsfall: ein Sprach-Agent-POC.
> **Profil `voice`** (v3.10) — im Projekt installiert unter `docs/Voice-Erweiterung-Vorgehensmodell.md`.
> Die Dialogregeln für Sprache stehen getrennt in `.claude/rules/dialog-voice.md` (Hypothesen mit Belegstand).
> **v0.2:** Die allgemeinen Teile (früher §1 „Init aus Bestandsdokument", §4 „Abnahme mit Go/Stopp-Messung",
> §5 Reihenfolge der Meilensteine) stehen jetzt im Kern — `docs/Agenten-Vorgehensmodell.md` §12, §14, §15 —
> weil sie für jedes Projekt gelten. Hier bleibt nur, was nur für Sprache gilt.
>
> **Status:** Die Stack-Erweiterung (§2) ist Verfahrensregel. Die **Sprach-Teststufen (§3)** sind im
> ersten Sprach-POC erprobt (Text-Test, Anrufer-Test; Echter Anruf steht noch aus) und werden nach dem
> POC-Gate bestätigt oder angepasst.

Jeder Abschnitt folgt **Was → Warum → Ergebnis**.

---

## 1. Init aus Bestandsdokument → Kern

Steht seit v3.10 im Kern: `docs/Agenten-Vorgehensmodell.md` §14 (gilt für jedes Projekt mit Konzeptdokument).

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

## 3. Sprach-Teststufen: Text-Test · Anrufer-Test · Echter Anruf (im POC erprobt)

**Was:** Ein Abnahmekriterium bei Sprache ist **nicht im Browser** beobachtbar, sondern im
**Gesprächsprotokoll** (`call_turns`, `call_steps`), in der **Latenzmessung** oder im **Audio**.

**DoR-Änderung (Vorgehensmodell §5):** „jedes Kriterium beobachtbar im Browser" wird zu
„jedes Kriterium beobachtbar im Browser **oder** im Gesprächsprotokoll, in einer Messung oder im
Audio — mit Angabe, wo".

**Drei Stufen, von billig nach teuer** (Namen entschieden vom Menschen, v3.10, B34 — früher V1/V2/V3):

| Stufe | Was läuft | Spur (T7) | Kosten | Findet |
|---|---|---|---|---|
| **Text-Test** (Text-Simulation) | Dieselbe System Instruction und dieselben Werkzeuge, Modell im Textmodus; Skript-Dialoge | M, skriptfähig | gering, keine Sprachminuten | Intent-Erkennung, Werkzeugwahl, Reihenfolge (D2), Lücken (D14), Regelverstöße |
| **Anrufer-Test** (simulierte Anrufer) | Ein zweiter Agent spielt Personas (eilig, verwirrt, verärgert, Notfall) per Audio; mit Lärm und Unterbrechungen | M, explorativ | Sprachminuten | Turn-Taking, Unterbrechung (S2), Stille (S1), Latenz, Zahlen-Normalisierung (S3) |
| **Echter Anruf** | Muttersprachler rufen an, je Sprache | H (Grund: Sprach-/Dialogqualität) | Sprachminuten + Menschenzeit | Menschenähnlichkeit, Akzent, Telefonqualität, Weiterleitung end-to-end |

**Zuordnung zu den Kit-Stufen:** Stufe A je Paket = Text-Test + gezielte Anrufer-Test-Fälle; Stufe B =
Text-Test als permanenter Regressionstest (`agent/` mit pytest) + Anrufer-Test-Suite vor jeder Welle,
die Prompt oder Werkzeuge berührt (Verhaltens-Eval, N = 5); Echter Anruf nur für H-Fälle und zur
Abnahme mit Go/Stopp-Messung.

**Gestufte Prüfrunden (Kern-Regel, hier für Sprache konkret):** Probelauf auf 6–8 Zellen (prüft den
Testaufbau: Lauftag, Persona-Daten, Kontingent des Anrufer-Modells) → volle Matrix → Nachprüfung nur
der gefallenen Zellen. Eine neue Messart (z. B. „Testanrufer korrigiert falsch Zurückgelesenes") wird in
einem eigenen Lauf eingeführt, nicht mitten in einer Vergleichsserie.

**Auswertung (v3.10, F9, S5):** Jeder gefallene Anruf bekommt genau eine Befundklasse — **Agent ·
Testaufbau · Grenze Spracherkennung**; Erkennung wird als „beim ersten Mal richtig" und „nach Korrektur
richtig" getrennt gemeldet. Klangfragen (Stimme, Tempo) entscheidet der Mensch über Hörvarianten A/B/C/D (S6).

**Kosteneinheit (Ergänzung zu T11):** zusätzlich **Gesprächsminute** (Sprachminute je Anruf); jede
Kostenmeldung nennt Minuten **und** Kosten je Minute.

**Warum:** Sonst bekäme kein Sprach-Paket eine DoR, und jeder Test wäre ein teurer echter Anruf.
Der Text-Test fängt die meisten Fehler ohne Sprachkosten; Menschen hören nur dort zu, wo nur Menschen urteilen können.

**Ergebnis:** Maschine vor Mensch (T7) gilt auch für Sprache.

---

## 4. Abnahme Mx mit Go/Stopp-Messung → Kern

Steht seit v3.10 im Kern: `docs/Agenten-Vorgehensmodell.md` §15 (gilt für jedes Vorhaben, das etwas beweisen soll).
Für Sprache zusätzlich: der Messbericht nennt je Kriterium die Sprache bzw. Variante und die
**Gesprächsminuten** (Kosteneinheit aus §3).

---

## 5. Meilensteine → Kern

Reihenfolge-Prinzipien und Meilenstein-Felder stehen im Kern: `docs/Agenten-Vorgehensmodell.md` §12 und
`docs/templates/Meilensteine-Template.md`. Sprach-Beispiel für eine Vorlaufzeit: der Rufnummern-Antrag
(Regulatory Bundle) wird im ersten Meilenstein angestoßen.

---

## Bewusst später (nicht Teil dieser Erweiterung)

- Katalog der Telefonie-Mensch-Aufgaben → wird im Bauplan je Meilenstein geführt (§5).
- Compliance-Gate vor einem Pilot mit echten Firmen (AVV, DSFA, KI-Register) → vor dem MVP.
- Arbeitsteilung Chat vs. Claude Code: Planung im Chat, Bau-Wellen in Claude Code auf dem Mac.
