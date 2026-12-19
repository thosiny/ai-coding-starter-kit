## Mehrkanal-Regeln MK1–MK4 (v0.1 — v3.10, Profil `dialog`)

> **Profil `dialog`.** Im Projekt installiert unter `.claude/rules/mehrkanal.md`. **Gilt nur, wenn ein
> Gesprächskern über zwei oder mehr Kanäle läuft** (z. B. Telefon + Website-Chat + Messenger). Ein Projekt
> mit genau einem Kanal liest diese Datei und tut nichts weiter. Ergänzt `dialog.md` (D1–D14) — ersetzt nichts.
>
> **Herkunft und Status:** Die Regeln stammen aus **einem** realen Projekt (Sprach-POC mit
> nachgezogenem Text-Kanal, Dezember 2026). Das Mehrkanal-Ziel und die Reihenfolge „Eigenschaften
> erst in einem Kanal" sind Entscheidungen des Menschen; die Bauregeln sind Lehren der Agenten.
> **Kern-Kandidat bzw. Kandidat für ein eigenes Profil `multichannel`, wartet auf zweiten Beleg**
> (Regel E8, `kern-und-profile.md`).

### Warum eine eigene Datei und nicht ein Abschnitt in `dialog.md`

`dialog.md` ist v1.1, verbindlich und mehrfach belegt. MK1–MK4 sind einmal belegt und gelten nur für
einen Teil der Dialog-Projekte. In einer eigenen Datei behalten sie ihren eigenen Status, ohne D1–D14
aufzuweichen, und lassen sich mit einem einzigen Verschieben in ein Profil `multichannel` heben, sobald
ein zweites Projekt sie belegt.

---

### MK1 — Ein Kern für alle Kanäle, mit Vertragsversion je Release (v3.10, B30)

Zustand und Politik (D1) gibt es **einmal**, nicht je Kanal. Die Kanäle teilen einen **Kern-Vertrag**
(Werkzeuge, Ergebnisse, Fehlerfälle) und unterscheiden sich nur in der Ausgabeform (MK2). Jede
Änderung am Vertrag erhöht seine **Vertragsversion**; jede Bereitstellung nennt, gegen welche Version
jeder Kanal läuft. Die endgültige Versionsnummer vergibt der Integrator, Builder arbeiten mit Platzhalter.

*Beleg:* Eine Argument-Prüfung kannte die Werkzeuge des zweiten Kanals nicht — derselbe Fehler, der im
ersten Kanal längst behoben war (vgl. `dialog.md`, Durchsetzung: „dasselbe Gesprächsmuster ein zweites Mal").
**Prüfsatz:** Es gibt genau eine Stelle im Code, an der die Politik eines Werkzeugs entschieden wird;
jede Release-Notiz nennt die Vertragsversion je Kanal.

### MK2 — Ausgabeform je Kanal, Inhalt aus dem Kern (v3.10, B30)

Was gesagt wird, kommt aus dem Kern; **wie** es erscheint, entscheidet der Kanal. Eine Form, die in
einem Kanal richtig ist, ist im anderen oft falsch.

*Beleg:* Die Vorleseform einer Telefonnummer (in Paaren gesprochen) landete im Chat und schrieb die vom
Kunden getippte Nummer falsch gegliedert zurück.
**Prüfsatz:** Je Ausgabe mit Zahlen, Uhrzeiten, Namen oder Listen steht im Dialog-Entwurf (§5a) die
Form je Kanal; je Kanal mindestens ein Testfall für diese Form.

### MK3 — Eigenschaften erst in einem Kanal definieren und testen, dann übertragen (v3.10, B30)

Eine neue Eigenschaft des Agenten (Charakter, Befugnis, Gesprächsführung) wird **in einem Kanal**
vollständig definiert und gemessen — in der Regel im billiger testbaren Text-Kanal — und erst danach
mit eigenem Paket und eigener Prüfung in den nächsten Kanal übertragen. Nie in allen Kanälen zugleich.

**Prüfsatz:** Das Übertragungspaket verweist auf die bestandene Prüfung des Ursprungskanals und hat eigene
Testfälle im Zielkanal.

### MK4 — Vor jeder Bereitstellung: der andere Kanal ist nachweislich unverändert — inklusive geteilter Daten (v3.10, F11, K-T6)

Bevor ein gemeinsamer Stand (`main`) bereitgestellt wird, prüft der Strang, der bereitstellt, ob die
Änderungen **eines anderen Strangs** seinen eigenen Kanal verändern — und umgekehrt. Prüfmittel ist ein
**Schnappschuss je Kanal**, der **byte-gleich** bleiben muss, wenn keine Änderung für diesen Kanal
freigegeben ist. Der Schnappschuss umfasst nicht nur Anweisungstexte und Werkzeugdefinitionen, sondern
**alle geteilten Daten**: Wortlisten (z. B. was als „Ja" oder „Nein" gilt), Normalisierungstabellen,
Vorlagen, Konfigurationswerte.

*Beleg (zweifach):* (a) Ein Prüfbericht verglich die Anweisungs- und Werkzeug-Ausgabe des Telefon-Kanals
vor und nach einer fremden Änderung — byte-gleich, Bereitstellung frei. (b) Eine Wortliste („welche
Antworten gelten als Ja") war für Chat und Telefon dieselbe; ein Fix für den Chat änderte das
Telefonverhalten, und kein Telefon-Test deckte es ab, weil der Schnappschuss nur Texte verglich.

**Zeitpunkt:** vor **jeder** Bereitstellung, nicht nur beim Bau. Die allgemeine Form (Schnappschuss vor
jeder Bereitstellung eines gemeinsamen Stands) steht im Kern, `general.md`, Abschnitt zu mehreren Strängen (F11);
MK4 konkretisiert sie je Kanal und für geteilte Daten.
**Prüfsatz:** Jede Bereitstellung nennt je nicht betroffenem Kanal den Schnappschuss-Vergleich
(„byte-gleich" mit Lauf-Nummer) oder eine ausdrückliche Freigabe der Änderung. Eine geteilte Datei, die
in keinem Schnappschuss vorkommt, ist ein Befund (D14). Der Schnappschuss-Test wird einmal absichtlich
rot gemacht (eine Wortliste geändert), bevor er als Wächter gilt.

---

### Durchsetzung

- Der Dialog-Entwurf (`docs/templates/Dialog-Entwurf-Template.md` §5a) nennt bei mehreren Kanälen die
  geteilten Daten und den Schnappschuss-Test je Kanal.
- Der Quality-Auditor prüft MK1–MK4 in der Kategorie „Dialogführung", **meldet Verstöße bis zum
  zweiten Beleg aber nur als Hinweis, nicht als FAIL** — mit Ausnahme von MK4: eine Bereitstellung ohne
  Schnappschuss-Nachweis für einen anderen Kanal ist ein FAIL.
- Alle Ausgaben an den Menschen folgen K1/K2.
