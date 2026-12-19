# Golden Thread — Die Gesamtstory der Applikation

> **Vorlage.** `/init` füllt dieses Dokument beim Projektstart: der komplette Nutzer-Ablauf
> („Journey") von Anfang bis Ende, visuell, mit Verweisen auf Epics, Features (PROJ) und
> Requirements. Ein gefülltes Beispiel stammt aus einem realen Projekt (dort `docs/Golden-Thread.md`).

**Was ist das?** Der rote Faden der Applikation — die eine Seite, auf der jeder (auch ein neuer Agent oder Mensch) die Gesamtstory sieht: Wer tut was in welcher Reihenfolge, und welches Epic/Feature/Requirement setzt es um.

**Designprinzip:** Dieses Dokument zeigt **Story und Verweise, nie Status.** Status lebt ausschließlich in `features/INDEX.md` — eine Wahrheit, keine doppelte Pflege. Der Golden Thread ändert sich nur, wenn sich die *Story* ändert.

**Ansehen:** In VS Code `cmd+shift+V` (Markdown-Vorschau) — das Mermaid-Diagramm rendert grafisch. Auf GitHub automatisch.

---

## Der Gesamtablauf

```mermaid
flowchart TB
    subgraph S1["STAGE 1 — <Rolle>: <was passiert>"]
        A1["<Schritt><br/><i>REQ-… · PROJ-…</i>"]
        A2["<Schritt><br/><i>REQ-… · PROJ-…</i>"]
        A1 --> A2
    end

    subgraph S2["STAGE 2 — <Rolle>: <was passiert>"]
        B1["<Schritt><br/><i>REQ-… · PROJ-…</i>"]
    end

    S1 ==> S2

    subgraph FUND["FUNDAMENT (quer über alle Stages)"]
        F1["Auth + RLS + Migrationen<br/><i>PROJ-1</i>"]
        F2["<weitere Querschnitts-Fähigkeit><br/><i>PROJ-…</i>"]
    end
```

🔮 = geplant/Roadmap — aktueller Stand je Feature: `features/INDEX.md`.

## Verweis-Tabelle: Stage → Status → Epic → Features → Requirements → Wireframe

| # | St. | Stage (Nutzersicht) | Epic | Features | Requirements | Wireframe |
|---|-----|---------------------|------|----------|--------------|-----------|
| 1.1 | ⚪ | … | EPIC-… | PROJ-… | REQ-… | ⏳ / [ansehen](../wireframes/PROJ-X-….html) |

**Status-Legende (Spalte „St."):** ⚪ noch nicht gestartet (Roadmap/Planned) · 🔵 als Nächstes dran (aktuelle/nächste Welle) · 🟡 in Arbeit/Test (In Progress/In Review) · 🟢 getestet & abgenommen (Approved/Deployed). Pflege: **ausschließlich der Orchestrator**, synchron mit `features/INDEX.md` (Quelle der Wahrheit) — nie von Hand; der Quality-Auditor prüft die Übereinstimmung.

**Wireframe-Spalte:** `/wireframe` trägt nach der Freigabe (Design-Gate) den Link ein. **Bildergeschichte:** `docs/Storyboard.html` (aus `docs/Storyboard-Template.html` kopieren) blättert alle freigegebenen Wireframes in Journey-Reihenfolge durch — `/wireframe` pflegt das Manifest automatisch.

## Pflege-Regel

- Neues Feature oder Epic → eine Zeile in der Tabelle + ggf. ein Kasten im Diagramm. Erledigt der, der das Feature anlegt (`/init`, `/write-spec` bzw. der Product Manager bei der Abnahme Mx).
- Status wird hier **nie** gepflegt — dafür ist `features/INDEX.md` da.
- Faustregel: Wenn ein neuer Nutzer die App-Story nicht aus diesem Dokument versteht, fehlt hier etwas.
