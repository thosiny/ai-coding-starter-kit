#!/usr/bin/env python3
"""Nachweis-Vorprüfung vor jeder Regelprüfung (Kit v3.9, B3).

Was es tut (in Klartext):
    Bevor der Quality-Auditor (ein Prüf-Agent) die Regeln prüft, prüft dieses Skript die
    „Buchhaltung" des Projekts — kostenlos, ohne Modell, immer gleich. In einem realen Projekt
    fiel die erste Regelprüfung in 4 von 4 Meilensteinen vor allem an genau diesen Punkten.

Geprüft wird (je Prüfart eine Kennung im Bericht):
    (a) NUMMERNKETTE  — T1/T2: jedes Paket hat Story-ID und Anforderungen; jede genannte
        Anforderung steht in docs/requirements.md; jeder Testfall hat Story-Bezug, Kriterium,
        Spur und Statuszeile; die Story des Testfalls gibt es; Anforderungen des Meilensteins
        kommen in einem Paket vor.
    (b) BEFUNDE       — T8: „gefallen → BUG-xx" ↔ Eintrag im zentralen docs/Bug-Tracker.md,
        Status-Abgleich in beide Richtungen, offene Tracker-Einträge des Meilensteins;
        STATUS — Feature-Status im Spec-Kopf = Status in features/INDEX.md.
    (c) KUERZEL       — K2: Kürzel aus docs/ und features/ sind in docs/Kuerzel-Legende.md erklärt
        (Musterliste KUERZEL_MUSTER unten).
    (d) ARBEITSPLAN   — B12: docs/plans/<Mx>-Arbeitsplan.md hat alle Abschnitte, die in der
        Arbeitsplan-Vorlage mit „(Pflicht)" markiert sind (Überschriften werden aus der Vorlage
        gelesen, nicht hier abgeschrieben).
    (e) MESSSTAND     — T11: jeder Prüflauf (Lauf-Nummer in einem Prüfrunden-Bericht des
        Meilensteins) hat eine Zeile im Kosten-Kompendium — soweit maschinenlesbar.
    (f) AUFGABEN      — V2: offene Aufgaben in docs/Mensch-Aufgaben.md enthalten keine Such-Aufträge
        („schau nach", „finde heraus" …) und haben Frist und Aufwand.

Grundsatz (D14): Fehlt eine Quelldatei, heißt das „nicht prüfbar" — nie „in Ordnung".
„Nicht prüfbar" zählt wie ein Befund (Exit 1).

Aufruf:
    python3 scripts/kit-checks/nachweis_vorpruefung.py [--milestone M7] [--root .] [--out PFAD]
Bericht: --out oder docs/tests/<Mx|gesamt>-Vorpruefung-<JJJJ-MM-TT>.md
Exit: 0 = keine Befunde · 1 = Befunde oder nicht prüfbar · 2 = Aufruffehler
Nur Python-Standardbibliothek. Tests: scripts/kit-checks/tests/test_nachweis_vorpruefung.py
"""
from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Musterliste der Kürzel (c). Je Eintrag: Familienname, Muster für ein konkretes Kürzel im Text.
# Eine Legende erklärt ein Kürzel, wenn (1) das Kürzel wörtlich darin steht, (2) ein Bereich es
# einschließt („M0–M5", „D1–D14", „A1…A13") oder (3) die Familie allgemein erklärt ist
# („PROJ-n", „BUG-<xx>", „E1…En", „A1, A2, …").
# Neue Kürzelfamilie im Projekt? Hier eine Zeile ergänzen.
# ---------------------------------------------------------------------------
KUERZEL_MUSTER: list[tuple[str, str]] = [
    ("PROJ", r"\bPROJ-\d+\b"),
    ("PKT", r"\bPKT-\d+\b"),
    ("EPIC", r"\bEPIC-\d+\b"),
    ("REQ", r"\bREQ-[A-Z][A-Z0-9]*-\d+\b"),
    ("TC", r"\bTC-\d+-\d+\b"),
    ("BUG", r"\bBUG-\d+\b"),
    ("CP", r"\bCP\d+\b"),
    ("M", r"\bM\d{1,2}\b"),
    ("D", r"\bD\d{1,2}\b"),
    ("S", r"\bS\d{1,2}\b"),
    ("T", r"\bT\d{1,2}\b"),
    ("K", r"\bK\d{1,2}\b"),
    ("E", r"\bE\d{1,2}\b"),
    ("A", r"\bA\d{1,3}\b"),
]

# Such-Wörter, die in einer offenen Aufgabe des Menschen nicht vorkommen dürfen (f, V2).
SUCHWOERTER = [
    r"schau\w* nach", r"\bprüfe\b", r"nachsehen", r"nachschauen", r"prüfe nach", r"prüfe,? ob", r"prüfen,? ob",
    r"\bsuche\b", r"\bsuchen\b", r"\bsuch dir\b", r"finde heraus", r"herausfinden", r"\blook up\b",
    r"\brecherchier\w*",
]

STATUS_VOKABULAR = ["roadmap", "planned", "architected", "wireframed", "in progress", "in review",
                    "approved", "deployed"]
OFFEN_WOERTER = ("offen", "in fix", "open", "überfällig", "in arbeit")
BEHOBEN_WOERTER = ("geschlossen", "behoben", "closed", "fixed", "erledigt")
GESCHLOSSEN_WOERTER = ("geschlossen", "behoben", "closed", "fixed", "erledigt", "verschoben")

ARBEITSPLAN_VORLAGE = Path(".claude/skills/product-manager/references/arbeitsplan-template.md")
KIT_ROOT = Path(__file__).resolve().parents[2]

PRUEFARTEN = ["NUMMERNKETTE", "BEFUNDE", "STATUS", "KUERZEL", "ARBEITSPLAN", "MESSSTAND", "AUFGABEN"]


@dataclass
class Befund:
    pruefart: str
    ort: str  # Datei:Zeile (relativ zur Wurzel)
    regel: str
    was: str
    art: str = "Befund"  # Befund | nicht prüfbar | Hinweis


@dataclass
class Ergebnis:
    befunde: list[Befund] = field(default_factory=list)
    geprueft: dict[str, int] = field(default_factory=dict)  # Prüfart -> Zahl geprüfter Einheiten
    notizen: list[str] = field(default_factory=list)
    umfang: set[int] | None = None  # PROJ-Nummern im Prüfumfang (None = unbekannt)

    def add(self, *args, **kw):
        self.befunde.append(Befund(*args, **kw))

    def zaehle(self, pruefart: str, n: int = 1):
        self.geprueft[pruefart] = self.geprueft.get(pruefart, 0) + n

    @property
    def rot(self) -> bool:
        return any(b.art in ("Befund", "nicht prüfbar") for b in self.befunde)


# ---------------------------------------------------------------------------
# Lese-Helfer
# ---------------------------------------------------------------------------

def lies(p: Path) -> list[str]:
    return p.read_text(encoding="utf-8", errors="replace").splitlines()


def rel(root: Path, p: Path) -> str:
    try:
        return str(p.relative_to(root))
    except ValueError:
        return str(p)


def zellen(zeile: str) -> list[str]:
    s = zeile.strip()
    if not s.startswith("|"):
        return []
    s = s.strip("|")
    return [c.strip() for c in s.split("|")]


def ohne_markup(s: str) -> str:
    return re.sub(r"[*_`]", "", s).strip()


def tabellen(zeilen: list[str]):
    """Liefert (kopf, [(zeilennr, zellen), …]) je Markdown-Tabelle."""
    i = 0
    while i < len(zeilen):
        kopf = zellen(zeilen[i])
        if kopf and i + 1 < len(zeilen) and re.match(r"^\s*\|[\s:|-]+\|\s*$", zeilen[i + 1]):
            reihen = []
            j = i + 2
            while j < len(zeilen) and zeilen[j].strip().startswith("|"):
                reihen.append((j + 1, zellen(zeilen[j])))
                j += 1
            yield [ohne_markup(k).lower() for k in kopf], reihen
            i = j
        else:
            i += 1


def spalte(kopf: list[str], *namen: str) -> int | None:
    for n in namen:
        for idx, k in enumerate(kopf):
            if k == n or k.startswith(n):
                return idx
    return None


REQ_RE = re.compile(r"\bREQ-[A-Z][A-Z0-9]*-\d+[a-z]?\b")
REQ_BEREICH_RE = re.compile(r"\b(REQ-([A-Z][A-Z0-9]*)-)(\d+)\s*(?:…|\.\.\.|–|bis)\s*(?:REQ-)?(?:\2-)?(\d+)\b")


def req_ids(text: str) -> set[str]:
    ids = set(REQ_RE.findall(text))
    for m in REQ_BEREICH_RE.finditer(text):
        praefix, a, b = m.group(1), m.group(3), m.group(4)
        breite = len(a)
        if int(b) >= int(a) and int(b) - int(a) < 200:
            for n in range(int(a), int(b) + 1):
                ids.add(f"{praefix}{str(n).zfill(breite)}")
    return ids


def proj_ids(text: str) -> set[int]:
    """PROJ-Nummern aus einer Zelle, auch Kurzformen wie „PROJ-11/12"."""
    out = set()
    for m in re.finditer(r"PROJ-(\d+)((?:/\d+)*)", text):
        out.add(int(m.group(1)))
        for extra in re.findall(r"/(\d+)", m.group(2)):
            out.add(int(extra))
    return out


def status_norm(s: str) -> str | None:
    t = ohne_markup(s).lower()
    for v in STATUS_VOKABULAR:
        if t.startswith(v):
            return v
    for v in STATUS_VOKABULAR:
        if v in t:
            return v
    return None


def erstes_wort_status(s: str) -> str:
    t = ohne_markup(s).lower().strip(" —-")
    return t


def ist_offen(status: str) -> bool | None:
    t = erstes_wort_status(status)
    if not t:
        return None
    if t.startswith(OFFEN_WOERTER):
        return True
    if t.startswith(GESCHLOSSEN_WOERTER):
        return False
    # Andere Formulierungen („maschinell bestanden", „beobachtet …"): nicht offen im Sinne von T8.
    return False


# ---------------------------------------------------------------------------
# Projektmodell
# ---------------------------------------------------------------------------

@dataclass
class Feature:
    nr: int
    status_index: str
    zeile: int
    spec: Path | None
    meilenstein: str


def lade_index(root: Path, erg: Ergebnis) -> dict[int, Feature] | None:
    p = root / "features" / "INDEX.md"
    if not p.exists():
        erg.add("STATUS", "features/INDEX.md", "T1", "features/INDEX.md fehlt — Feature-Liste nicht prüfbar",
                art="nicht prüfbar")
        return None
    zeilen = lies(p)
    feats: dict[int, Feature] = {}
    for kopf, reihen in tabellen(zeilen):
        i_id = spalte(kopf, "id")
        i_status = spalte(kopf, "status")
        if i_id is None or i_status is None or "feature" not in kopf:
            continue
        i_spec = spalte(kopf, "spec")
        i_ms = spalte(kopf, "meilenstein")
        for nr, z in reihen:
            if len(z) <= max(i_id, i_status):
                continue
            m = re.match(r"PROJ-(\d+)$", ohne_markup(z[i_id]))
            if not m:
                continue
            spec = None
            if i_spec is not None and i_spec < len(z):
                lm = re.search(r"\(([^)]+\.md)\)", z[i_spec])
                if lm:
                    spec = (p.parent / lm.group(1)).resolve()
            if spec is None:
                kand = sorted((root / "features").glob(f"PROJ-{m.group(1)}-*.md"))
                spec = kand[0] if kand else None
            ms = z[i_ms] if i_ms is not None and i_ms < len(z) else ""
            feats[int(m.group(1))] = Feature(int(m.group(1)), z[i_status], nr, spec, ms)
    return feats


def lade_requirements(root: Path, erg: Ergebnis):
    p = root / "docs" / "requirements.md"
    if not p.exists():
        erg.add("NUMMERNKETTE", "docs/requirements.md", "T1",
                "docs/requirements.md fehlt — ob genannte Anforderungen existieren, ist nicht prüfbar",
                art="nicht prüfbar")
        return None, []
    zeilen = lies(p)
    ids: set[str] = set()
    reihen_out = []  # (zeile, id, feature-zelle, gate-zelle)
    for kopf, reihen in tabellen(zeilen):
        i_id = spalte(kopf, "id", "nr")
        i_feat = spalte(kopf, "feature")
        i_gate = spalte(kopf, "entscheidung", "gate", "meilenstein")
        if i_id is None:
            continue
        for nr, z in reihen:
            if i_id >= len(z):
                continue
            m = REQ_RE.fullmatch(ohne_markup(z[i_id]))
            if not m:
                continue
            ids.add(m.group(0))
            feat = z[i_feat] if i_feat is not None and i_feat < len(z) else ""
            gate = z[i_gate] if i_gate is not None and i_gate < len(z) else None
            reihen_out.append((nr, m.group(0), feat, gate))
    for nr, zeile in enumerate(zeilen, 1):
        m = re.match(r"^#{2,6}\s+\**(REQ-[A-Z][A-Z0-9]*-\d+[a-z]?)", zeile)
        if m:
            ids.add(m.group(1))
    return ids, reihen_out


@dataclass
class Paket:
    feature: int
    pkt: str
    datei: Path
    zeile: int
    story_id: str | None
    reqs: set[str]
    req_zeile: int | None


def lade_pakete(spec: Path) -> list[Paket]:
    zeilen = lies(spec)
    m = re.match(r"PROJ-(\d+)", spec.name)
    feat = int(m.group(1)) if m else -1
    pakete: list[Paket] = []
    aktuell: Paket | None = None
    for nr, zeile in enumerate(zeilen, 1):
        # Paket-Kopf nach T1: „### Paket PKT-2: …" (auch „### PKT-2: …"); Notizen wie „### PKT-1 (Datum)" nicht.
        h = re.match(r"^#{2,4}\s+(?:Paket\s+(PKT-\d+)\b|(PKT-\d+)\s*[:—–])", zeile)
        if h:
            aktuell = Paket(feat, h.group(1) or h.group(2), spec, nr, None, set(), None)
            pakete.append(aktuell)
            continue
        if re.match(r"^#{1,4}\s", zeile):
            aktuell = None
            continue
        if aktuell is None:
            continue
        s = re.match(r"^\s*[-*]\s*\*\*Story-ID:\*\*\s*(\S+)", zeile)
        if s:
            aktuell.story_id = s.group(1).strip()
        a = re.match(r"^\s*[-*]\s*\*\*Anforderungen:\*\*(.*)$", zeile)
        if a and aktuell.req_zeile is None:
            aktuell.reqs = req_ids(a.group(1))
            aktuell.req_zeile = nr
    # Dasselbe Paket kann mehrere Überschriften haben (Definition + Umsetzungsnotizen):
    # zusammenführen; die Zeile der Definition (mit Story-ID) gilt.
    zusammen: dict[str, Paket] = {}
    for pk in pakete:
        z = zusammen.get(pk.pkt)
        if z is None:
            zusammen[pk.pkt] = pk
            continue
        if z.story_id is None and pk.story_id is not None:
            z.story_id, z.zeile = pk.story_id, pk.zeile
        if z.req_zeile is None and pk.req_zeile is not None:
            z.reqs, z.req_zeile = pk.reqs, pk.req_zeile
    return list(zusammen.values())


def spec_status(spec: Path) -> tuple[str | None, int]:
    for nr, zeile in enumerate(lies(spec)[:25], 1):
        m = re.match(r"^\s*(?:#+\s*)?\**Status:?\**:?\s*(.+)$", zeile, re.I)
        if m:
            return m.group(1).strip(), nr
    return None, 0


@dataclass
class Testfall:
    tc: str
    datei: Path
    zeile: int
    story: str | None
    reqs: set[str]
    kriterium: bool
    spur: bool
    status: str | None
    status_zeile: int


def lade_testfaelle(datei: Path) -> list[Testfall]:
    zeilen = lies(datei)
    out: list[Testfall] = []
    akt: Testfall | None = None
    for nr, zeile in enumerate(zeilen, 1):
        h = re.match(r"^#{2,5}\s+(TC-\d+-\d+)\b", zeile)
        if h:
            akt = Testfall(h.group(1), datei, nr, None, set(), False, False, None, 0)
            out.append(akt)
            continue
        if re.match(r"^#{1,5}\s", zeile):
            akt = None
            continue
        if akt is None:
            continue
        if "**Story:**" in zeile and akt.story is None:
            s = re.search(r"\*\*Story:\*\*\s*(PROJ-\d+/PKT-\d+)", zeile)
            akt.story = s.group(1) if s else ""
            ra = re.search(r"\*\*Anforderungen:\*\*([^·]*)", zeile)
            if ra:
                akt.reqs = req_ids(ra.group(1))
            if re.search(r"\*\*Kriterium:\*\*\s*\S", zeile):
                akt.kriterium = True
        if re.search(r"\*\*Kriterium:\*\*\s*\S", zeile):
            akt.kriterium = True
        if re.search(r"\*\*Spur:\*\*\s*\S", zeile):
            akt.spur = True
        st = re.match(r"^\s*[-*]\s*\*\*Status:\*\*\s*(.*)$", zeile)
        if st and akt.status is None:
            akt.status = st.group(1).strip()
            akt.status_zeile = nr
    return out


@dataclass
class Bug:
    nr: str
    zeile: int
    feature: str
    testfall: str
    status: str


def lade_bugs(root: Path, erg: Ergebnis) -> dict[str, Bug] | None:
    p = root / "docs" / "Bug-Tracker.md"
    if not p.exists():
        erg.add("BEFUNDE", "docs/Bug-Tracker.md", "T8",
                "zentraler Bug-Tracker fehlt — Abgleich Testfall ↔ Befund nicht prüfbar", art="nicht prüfbar")
        return None
    bugs: dict[str, Bug] = {}
    for kopf, reihen in tabellen(lies(p)):
        i_bug = spalte(kopf, "bug")
        i_status = spalte(kopf, "status")
        if i_bug is None or i_status is None:
            continue
        i_feat = spalte(kopf, "feature")
        i_tc = spalte(kopf, "testfall")
        for nr, z in reihen:
            if i_bug >= len(z):
                continue
            m = re.fullmatch(r"BUG-\d+", ohne_markup(z[i_bug]))
            if not m:
                continue
            g = lambda i: z[i] if i is not None and i < len(z) else ""  # noqa: E731
            status = g(i_status)
            if len(z) < len(kopf):
                status = f"\0Zeile hat {len(z)} statt {len(kopf)} Spalten"
            bugs[m.group(0)] = Bug(m.group(0), nr, g(i_feat), g(i_tc), status)
    return bugs


# ---------------------------------------------------------------------------
# Prüfarten
# ---------------------------------------------------------------------------

def ms_token(ms: str | None) -> str | None:
    return ms.upper() if ms else None


def gehoert_zum_meilenstein(text: str, ms: str | None) -> bool:
    if not ms:
        return True
    return re.search(rf"\b{re.escape(ms)}\b", text or "", re.I) is not None


def pruefe_kette_und_befunde(root: Path, ms: str | None, erg: Ergebnis):
    feats = lade_index(root, erg)
    req_set, req_reihen = lade_requirements(root, erg)
    bugs = lade_bugs(root, erg)
    if feats is None:
        return
    if ms:
        im_ms = {n for n, f in feats.items() if gehoert_zum_meilenstein(f.meilenstein, ms)}
        if not any(f.meilenstein for f in feats.values()):
            erg.add("NUMMERNKETTE", "features/INDEX.md", "T1",
                    f"INDEX hat keine Spalte „Meilenstein\" — Zuordnung zu {ms} nicht prüfbar; geprüft werden alle Features",
                    art="nicht prüfbar")
            im_ms = set(feats)
        elif not im_ms:
            erg.add("NUMMERNKETTE", "features/INDEX.md", "T1",
                    f"kein Feature trägt {ms} in der Spalte „Meilenstein\" — nichts zu prüfen ist kein Bestehen",
                    art="nicht prüfbar")
    else:
        im_ms = set(feats)
    erg.umfang = set(im_ms)
    erg.notizen.append("Features im Prüfumfang: " + (", ".join(f"PROJ-{n}" for n in sorted(im_ms)) or "keine"))

    alle_pakete: dict[str, Paket] = {}
    # Story-IDs aller Specs (Testfälle dürfen Pakete anderer Features nennen)
    for spec in sorted((root / "features").glob("PROJ-*.md")):
        for pk in lade_pakete(spec):
            if pk.story_id:
                alle_pakete[pk.story_id] = pk

    # STATUS + Pakete der Features im Umfang
    reqs_in_paketen: set[str] = set()
    for n in sorted(im_ms):
        f = feats[n]
        if f.spec is None or not f.spec.exists():
            erg.add("STATUS", f"features/INDEX.md:{f.zeile}", "T1",
                    f"PROJ-{n}: Spec-Datei fehlt — Status und Pakete nicht prüfbar", art="nicht prüfbar")
            continue
        sp_rel = rel(root, f.spec)
        st, st_zeile = spec_status(f.spec)
        erg.zaehle("STATUS")
        if st is None:
            erg.add("STATUS", f"{sp_rel}:1", "general.md (Status Updates)",
                    f"PROJ-{n}: keine Statuszeile im Spec-Kopf")
        elif status_norm(st) != status_norm(f.status_index):
            erg.add("STATUS", f"{sp_rel}:{st_zeile}", "general.md (Status Updates)",
                    f"PROJ-{n}: Spec-Kopf „{ohne_markup(st)[:40]}\" ≠ INDEX „{ohne_markup(f.status_index)[:40]}\" "
                    f"(features/INDEX.md:{f.zeile})")
        pakete = lade_pakete(f.spec)
        if not pakete and status_norm(f.status_index) not in (None, "roadmap"):
            erg.add("NUMMERNKETTE", f"{sp_rel}:1", "T1",
                    f"PROJ-{n}: kein Paket „### Paket PKT-m\" gefunden — Story-Kette nicht prüfbar",
                    art="nicht prüfbar")
        for pk in pakete:
            erg.zaehle("NUMMERNKETTE")
            soll = f"PROJ-{n}/{pk.pkt}"
            if not pk.story_id:
                erg.add("NUMMERNKETTE", f"{sp_rel}:{pk.zeile}", "T1", f"{soll}: Zeile „**Story-ID:**\" fehlt")
            elif pk.story_id != soll:
                erg.add("NUMMERNKETTE", f"{sp_rel}:{pk.zeile}", "T1",
                        f"{soll}: Story-ID lautet „{pk.story_id}\" (passt nicht zu Datei und Überschrift)")
            if pk.req_zeile is None:
                erg.add("NUMMERNKETTE", f"{sp_rel}:{pk.zeile}", "T1",
                        f"{soll}: Zeile „**Anforderungen:**\" fehlt (keine Story ohne Anforderungs-Bezug)")
            elif not pk.reqs:
                erg.add("NUMMERNKETTE", f"{sp_rel}:{pk.req_zeile}", "T1",
                        f"{soll}: Anforderungen-Zeile ohne REQ-Nummer")
            elif req_set is not None:
                for r in sorted(pk.reqs - req_set):
                    erg.add("NUMMERNKETTE", f"{sp_rel}:{pk.req_zeile}", "T1",
                            f"{soll}: {r} steht nicht in docs/requirements.md")
            reqs_in_paketen |= pk.reqs

    # Anforderung ohne Story (T2)
    if req_set is not None:
        for zeile, rid, feat_zelle, gate in req_reihen:
            betroffen = proj_ids(feat_zelle) & im_ms
            if not betroffen or rid in reqs_in_paketen:
                continue
            if ms and gate is not None and not gehoert_zum_meilenstein(gate, ms):
                continue
            art = "Befund" if ms else "Hinweis"
            erg.add("NUMMERNKETTE", f"docs/requirements.md:{zeile}", "T2",
                    f"{rid} gehört zu {', '.join(f'PROJ-{x}' for x in sorted(betroffen))}, steht aber in keiner "
                    "„Anforderungen:\"-Zeile eines Pakets (Anforderung ohne Story)", art=art)

    # Testfälle
    tdir = root / "docs" / "tests"
    tcs: dict[str, Testfall] = {}
    alle_tcs: dict[str, Testfall] = {}
    if tdir.exists():
        for datei in sorted(tdir.glob("PROJ-*.md")):
            if datei.name.endswith("-befunde.md"):
                continue
            mm = re.match(r"PROJ-(\d+)-", datei.name)
            for tc in lade_testfaelle(datei):
                alle_tcs[tc.tc] = tc
                if mm and int(mm.group(1)) in im_ms:
                    tcs[tc.tc] = tc
    for n in sorted(im_ms):
        f = feats[n]
        if status_norm(f.status_index) in (None, "roadmap", "planned"):
            continue
        if not tdir.exists() or not [d for d in tdir.glob(f"PROJ-{n}-*.md") if not d.name.endswith("-befunde.md")]:
            erg.add("NUMMERNKETTE", f"features/INDEX.md:{f.zeile}", "T1/T8",
                    f"PROJ-{n} ({ohne_markup(f.status_index)}): kein Testdokument docs/tests/PROJ-{n}-*.md",
                    art="nicht prüfbar")
    for tc in tcs.values():
        erg.zaehle("NUMMERNKETTE")
        ort = f"{rel(root, tc.datei)}:{tc.zeile}"
        if tc.story is None:
            erg.add("NUMMERNKETTE", ort, "T1", f"{tc.tc}: Zeile „**Story:** PROJ-n/PKT-m\" fehlt (kein Testfall ohne Story)")
        elif tc.story == "":
            erg.add("NUMMERNKETTE", ort, "T1", f"{tc.tc}: Story-Zeile ohne Story-ID im Format PROJ-n/PKT-m")
        elif tc.story not in alle_pakete:
            erg.add("NUMMERNKETTE", ort, "T1", f"{tc.tc}: Story {tc.story} gibt es in keiner Feature-Spec")
        if tc.story is not None and not tc.kriterium:
            erg.add("NUMMERNKETTE", ort, "T1", f"{tc.tc}: „**Kriterium:**\" fehlt")
        if not tc.spur:
            erg.add("NUMMERNKETTE", ort, "T7", f"{tc.tc}: „**Spur:**\" (M oder H) fehlt")
        if req_set is not None:
            for r in sorted(tc.reqs - req_set):
                erg.add("NUMMERNKETTE", ort, "T1", f"{tc.tc}: {r} steht nicht in docs/requirements.md")
        if tc.status is None:
            erg.add("NUMMERNKETTE", ort, "T8", f"{tc.tc}: Statuszeile „**Status:**\" fehlt")
            continue
        st = ohne_markup(tc.status).lower()
        if st.startswith("gefallen"):
            erg.zaehle("BEFUNDE")
            refs = re.findall(r"BUG-\d+", tc.status)
            sort = f"{rel(root, tc.datei)}:{tc.status_zeile}"
            if not refs:
                erg.add("BEFUNDE", sort, "T8", f"{tc.tc}: „gefallen\" ohne BUG-Nummer")
            elif bugs is not None:
                for b in refs:
                    if b not in bugs:
                        erg.add("BEFUNDE", sort, "T8", f"{tc.tc}: {b} steht nicht im Bug-Tracker")
                    elif erstes_wort_status(bugs[b].status).startswith(BEHOBEN_WOERTER):
                        erg.add("BEFUNDE", sort, "T8",
                                f"{tc.tc}: noch „gefallen\", aber {b} ist „{ohne_markup(bugs[b].status)[:40]}\" "
                                f"(docs/Bug-Tracker.md:{bugs[b].zeile}) — Nachtest eintragen")

    # Tracker-Seite (b)
    if bugs is not None:
        for b in bugs.values():
            feats_b = proj_ids(b.feature)
            if ms and not (feats_b & im_ms):
                continue
            erg.zaehle("BEFUNDE")
            ort = f"docs/Bug-Tracker.md:{b.zeile}"
            if b.status.startswith("\0"):
                erg.add("BEFUNDE", ort, "T8", f"{b.nr}: {b.status[1:]} — Status nicht lesbar (D14)")
                continue
            offen = ist_offen(b.status)
            if offen is None:
                erg.add("BEFUNDE", ort, "T8", f"{b.nr}: Status-Spalte leer (D14: leer ist kein Stand)")
                continue
            if offen:
                erg.add("BEFUNDE", ort, "T8",
                        f"{b.nr} ist offen („{ohne_markup(b.status)[:50]}\") — Abnahme gesperrt, außer der Mensch "
                        "verschiebt ihn ausdrücklich (Vermerk mit Datum)")
            for tcid in sorted(set(re.findall(r"\bTC-\d+-\d+\b", b.testfall))):
                tc = alle_tcs.get(tcid)
                if tc is None:
                    if alle_tcs:
                        erg.add("BEFUNDE", ort, "T1/T8", f"{b.nr}: Testfall {tcid} steht in keinem Testdokument",
                                art="Hinweis")
                    continue
                if offen and tc.status and ohne_markup(tc.status).lower().startswith("bestanden"):
                    erg.add("BEFUNDE", ort, "T8",
                            f"{b.nr} ist offen, aber {tcid} steht auf „bestanden\" "
                            f"({rel(root, tc.datei)}:{tc.status_zeile})")


# --- (c) Kürzel --------------------------------------------------------------

def legende_abdeckung(text: str):
    """Liefert (wörtliche Kürzel, {Familie: Menge abgedeckter Nummern}, {Familien allgemein erklärt})."""
    woertlich: set[str] = set()
    for _fam, muster in KUERZEL_MUSTER:
        woertlich |= set(re.findall(muster, text))
    bereiche: dict[str, set[int]] = {}
    allgemein: set[str] = set()
    for fam, _m in KUERZEL_MUSTER:
        f = re.escape(fam)
        # Bereich mit Ende-Zahl: M0–M5, D1–D14, A1…A13, CP0-CP5, E1 bis E13
        for m in re.finditer(rf"\b{f}-?(\d+)\s*(?:–|…|\.\.\.|-|bis)\s*(?:{f}-?)?(\d+)\b", text):
            a, b = int(m.group(1)), int(m.group(2))
            if b >= a and b - a < 500:
                bereiche.setdefault(fam, set()).update(range(a, b + 1))
        # Allgemeine Familie: PROJ-n, BUG-<xx>, REQ-…, TC-n-m, E1…En, A1, A2, …
        allg = [
            rf"\b{f}-(?:[nmxk]\b|<|…|\.\.\.)",
            rf"\b{f}\d+\s*(?:,\s*{f}\d+\s*)*,\s*(?:…|\.\.\.)",
            rf"\b{f}\d+\s*(?:…|–|-|\.\.\.|bis)\s*{f}?[nN]\b",
        ]
        if any(re.search(a, text) for a in allg):
            allgemein.add(fam)
    return woertlich, bereiche, allgemein


def pruefe_kuerzel(root: Path, erg: Ergebnis):
    leg = root / "docs" / "Kuerzel-Legende.md"
    if not leg.exists():
        erg.add("KUERZEL", "docs/Kuerzel-Legende.md", "K2",
                "Kürzel-Legende fehlt — ob Kürzel erklärt sind, ist nicht prüfbar", art="nicht prüfbar")
        return
    woertlich, bereiche, allgemein = legende_abdeckung(leg.read_text(encoding="utf-8", errors="replace"))
    gesehen: dict[str, tuple[str, int]] = {}
    dateien = []
    for sub in ("docs", "features"):
        d = root / sub
        if d.exists():
            dateien += sorted(d.rglob("*.md"))
    for p in dateien:
        r = rel(root, p)
        if r.startswith(("docs/templates", "docs/Kuerzel-Legende.md")) or "/templates/" in r:
            continue
        im_code = False
        for nr, zeile in enumerate(lies(p), 1):
            if zeile.strip().startswith("```"):
                im_code = not im_code
                continue
            if im_code:
                continue
            for fam, muster in KUERZEL_MUSTER:
                for k in re.findall(muster, zeile):
                    if k in gesehen:
                        gesehen[k] = (gesehen[k][0], gesehen[k][1] + 1)
                        continue
                    gesehen[k] = (f"{r}:{nr}", 1)
    familie = {}
    for k in gesehen:
        for fam, muster in KUERZEL_MUSTER:
            if re.fullmatch(muster, k):
                familie[k] = fam
                break
    for k in sorted(gesehen, key=lambda x: (familie.get(x, ""), len(x), x)):
        erg.zaehle("KUERZEL")
        fam = familie.get(k, "")
        if k in woertlich or fam in allgemein:
            continue
        nm = re.search(r"(\d+)$", k)
        if nm and int(nm.group(1)) in bereiche.get(fam, set()):
            continue
        ort, n = gesehen[k]
        erg.add("KUERZEL", ort, "K2", f"Kürzel {k} ({n}× in docs/ und features/) ist in docs/Kuerzel-Legende.md nicht erklärt")


# --- (d) Arbeitsplan -----------------------------------------------------------

def pflicht_abschnitte(vorlage: Path) -> list[tuple[str, str, str]]:
    """(Nummer, erstes Titelwort, volle Überschrift) je „(Pflicht)"-Abschnitt."""
    out = []
    for zeile in lies(vorlage):
        m = re.match(r"^##\s+(\d+[a-z]?)\s+(.+?)\s*\(Pflicht\)\s*$", zeile)
        if m:
            titel = m.group(2)
            wort = re.split(r"[\s—(–-]+", titel.strip())[0].lower()
            out.append((m.group(1), wort, zeile.strip()))
    return out


def pruefe_arbeitsplan(root: Path, ms: str | None, erg: Ergebnis, vorlage_arg: str | None):
    kandidaten = [Path(vorlage_arg)] if vorlage_arg else [root / ARBEITSPLAN_VORLAGE, KIT_ROOT / ARBEITSPLAN_VORLAGE]
    vorlage, pflicht = None, []
    for k in kandidaten:
        if k.exists():
            pf = pflicht_abschnitte(k)
            if pf:
                vorlage, pflicht = k, pf
                break
            erg.notizen.append(f"Vorlage {k} hat keine „(Pflicht)\"-Abschnitte — übersprungen")
    if vorlage is None:
        erg.add("ARBEITSPLAN", str(ARBEITSPLAN_VORLAGE), "B12",
                "keine Arbeitsplan-Vorlage mit „(Pflicht)\"-Abschnitten gefunden — Pläne nicht prüfbar",
                art="nicht prüfbar")
        return
    erg.notizen.append(f"Arbeitsplan-Vorlage: {vorlage} ({len(pflicht)} Pflichtabschnitte)")
    plaene_dir = root / "docs" / "plans"
    if ms:
        plaene = [plaene_dir / f"{ms}-Arbeitsplan.md"]
    else:
        plaene = sorted(plaene_dir.glob("*-Arbeitsplan.md")) if plaene_dir.exists() else []
        if not plaene:
            erg.add("ARBEITSPLAN", "docs/plans/", "B12", "kein Arbeitsplan gefunden", art="nicht prüfbar")
    for plan in plaene:
        pr = rel(root, plan)
        if not plan.exists():
            erg.add("ARBEITSPLAN", pr, "B12", f"{pr} fehlt", art="nicht prüfbar")
            continue
        heads: dict[str, list[tuple[int, str]]] = {}
        for nr, zeile in enumerate(lies(plan), 1):
            m = re.match(r"^##\s+(\d+[a-z]?)\s+(.+)$", zeile)
            if m:
                heads.setdefault(m.group(1), []).append((nr, m.group(2)))
        for num, eintraege in heads.items():
            if len(eintraege) > 1:
                erg.add("ARBEITSPLAN", f"{pr}:{eintraege[1][0]}", "B12",
                        f"Abschnitt {num} kommt {len(eintraege)}× vor")
        for num, wort, voll in pflicht:
            erg.zaehle("ARBEITSPLAN")
            treffer = heads.get(num, [])
            if any(t[1].strip().lower().startswith(wort) for t in treffer):
                continue
            if treffer:
                erg.add("ARBEITSPLAN", f"{pr}:{treffer[0][0]}", "B12",
                        f"Pflichtabschnitt „{voll[3:]}\" fehlt — unter {num} steht „{treffer[0][1][:50]}\"")
            else:
                erg.add("ARBEITSPLAN", f"{pr}:1", "B12", f"Pflichtabschnitt „{voll[3:]}\" fehlt "
                        "(trifft er nicht zu: Überschrift stehen lassen, darunter „entfällt, weil …\")")


# --- (e) Messstand -------------------------------------------------------------

LAUF_RE = re.compile(r"(?:actions/runs/|\bL(?:a|ä)uf(?:e)?(?:-Nr\.?|nummer)?\s*#?)(\d{6,})")
LAUF_LISTE_RE = re.compile(r"\b\d{8,}\b")
PRUEFLAUF_WORT = re.compile(r"\b(?:CP\d+|Prüfrunde|Runde\s*\d+|R\d+|Nachprüfung|Probelauf|Eval-Lauf|Anrufer-Matrix)\b")


def pruefe_messstand(root: Path, ms: str | None, erg: Ergebnis):
    """Jeder Prüflauf mit Lauf-Nummer braucht eine Zeile im Kosten-Kompendium (T11).

    Quellen (maschinenlesbar): Prüfrunden-Berichte unter docs/tests (Ordner/Dateien <Mx>-… oder cp<x>-…)
    und Zeilen in Testdokumenten bzw. Bug-Tracker-Einträgen der Features im Umfang, die einen Prüflauf
    benennen (CPx, Prüfrunde, Runde N, Nachprüfung, Probelauf, Eval-Lauf) und eine Lauf-Nummer tragen.
    Reine CI-Läufe (ohne diese Wörter) sind keine bezahlten Prüfläufe und zählen nicht.
    """
    komp = root / "docs" / "Kosten-Kompendium.md"
    tdir = root / "docs" / "tests"
    laeufe: dict[str, str] = {}

    def sammle(p: Path, nur_mit_wort: bool):
        for nr, zeile in enumerate(lies(p), 1):
            if nur_mit_wort and not PRUEFLAUF_WORT.search(zeile):
                continue
            ids = LAUF_RE.findall(zeile)
            if ids and nur_mit_wort:
                # „Läufe 111, 222, 333": weitere Nummern derselben Aufzählung mitnehmen
                ids += [x for x in LAUF_LISTE_RE.findall(zeile) if len(x) == len(ids[0])]
            for lauf in ids:
                laeufe.setdefault(lauf, f"{rel(root, p)}:{nr}")

    berichte = 0
    if tdir.exists():
        for p in sorted(tdir.rglob("*.md")):
            teil = p.relative_to(tdir).parts[0]
            if re.search(r"Vorpruefung|Regelpruefung|Quality-Audit|Re-Audit", p.name):
                continue
            if teil.startswith("PROJ-"):
                umfang = erg.umfang
                mm = re.match(r"PROJ-(\d+)-", teil)
                if mm and not p.name.endswith("-befunde.md") and (umfang is None or int(mm.group(1)) in umfang):
                    sammle(p, True)
                continue
            if ms and not re.match(rf"^(?:{re.escape(ms)}|CP{ms[1:]})(?:-|$|\.)", teil, re.I):
                continue
            berichte += 1
            sammle(p, False)
    bt = root / "docs" / "Bug-Tracker.md"
    if bt.exists():
        zeilen = lies(bt)
        for nr, zeile in enumerate(zeilen, 1):
            if not zeile.startswith("| BUG-"):
                continue
            z = zellen(zeile)
            if erg.umfang is not None and len(z) > 1 and not (proj_ids(z[1]) & erg.umfang):
                continue
            if PRUEFLAUF_WORT.search(zeile):
                ids = LAUF_RE.findall(zeile)
                if ids:
                    ids += [x for x in LAUF_LISTE_RE.findall(zeile) if len(x) == len(ids[0])]
                for lauf in ids:
                    laeufe.setdefault(lauf, f"docs/Bug-Tracker.md:{nr}")
    erg.notizen.append(f"Messstand: {berichte} Prüfrunden-Berichte, {len(laeufe)} Prüfläufe mit Lauf-Nummer gefunden")
    if not laeufe:
        erg.add("MESSSTAND", "docs/tests/", "T11",
                f"keine Prüflauf-Nummer {'für ' + ms + ' ' if ms else ''}maschinenlesbar gefunden — Abgleich mit "
                "dem Kosten-Kompendium entfällt; der Auditor prüft die Messstand-Zeilen von Hand", art="Hinweis")
        return
    if not komp.exists():
        erg.add("MESSSTAND", "docs/Kosten-Kompendium.md", "T11",
                f"Kosten-Kompendium fehlt — {len(laeufe)} Prüfläufe ohne Abgleich", art="nicht prüfbar")
        return
    ktext = komp.read_text(encoding="utf-8", errors="replace")
    for lauf, ort in sorted(laeufe.items()):
        erg.zaehle("MESSSTAND")
        if lauf not in ktext:
            erg.add("MESSSTAND", ort, "T11", f"Prüflauf {lauf} hat keine Messstand-Zeile im Kosten-Kompendium")


# --- (f) Mensch-Aufgaben -------------------------------------------------------

def pruefe_aufgaben(root: Path, erg: Ergebnis):
    p = root / "docs" / "Mensch-Aufgaben.md"
    if not p.exists():
        erg.add("AUFGABEN", "docs/Mensch-Aufgaben.md", "V2 / B11",
                "Aufgabenliste des Menschen fehlt — nicht prüfbar", art="nicht prüfbar")
        return
    such = re.compile("|".join(SUCHWOERTER), re.I)
    gefunden = False
    for kopf, reihen in tabellen(lies(p)):
        i_nr = spalte(kopf, "nr")
        i_auf = spalte(kopf, "aufgabe")
        i_status = spalte(kopf, "status")
        if None in (i_nr, i_auf, i_status):
            continue
        gefunden = True
        i_bis = spalte(kopf, "bis", "frist")
        i_aufw = spalte(kopf, "aufwand")
        for nr, z in reihen:
            if max(i_nr, i_auf, i_status) >= len(z):
                continue
            a = ohne_markup(z[i_nr])
            if not re.fullmatch(r"A\d+", a):
                continue
            status = ohne_markup(z[i_status]).lower()
            if not status.startswith(("offen", "in arbeit", "überfällig")):
                continue
            erg.zaehle("AUFGABEN")
            ort = f"docs/Mensch-Aufgaben.md:{nr}"
            m = such.search(z[i_auf])
            if m:
                erg.add("AUFGABEN", ort, "V2", f"{a}: Such-Auftrag „{m.group(0)}\" — suchen macht der PM "
                        "(Connector → Claude in Chrome → erst dann fragen)")
            for idx, name in ((i_bis, "Frist (Bis)"), (i_aufw, "Aufwand")):
                if idx is None:
                    continue
                wert = ohne_markup(z[idx]) if idx < len(z) else ""
                if wert in ("", "—", "-", "–", "?"):
                    erg.add("AUFGABEN", ort, "B11", f"{a}: {name} fehlt")
    if not gefunden:
        erg.add("AUFGABEN", "docs/Mensch-Aufgaben.md", "B11",
                "keine Aufgabentabelle (Spalten Nr · Aufgabe · Status) gefunden — nicht prüfbar", art="nicht prüfbar")


# ---------------------------------------------------------------------------
# Bericht
# ---------------------------------------------------------------------------

def bericht(erg: Ergebnis, ms: str | None, root: Path, datum: str) -> str:
    titel = ms or "gesamt"
    n_bef = sum(1 for b in erg.befunde if b.art == "Befund")
    n_np = sum(1 for b in erg.befunde if b.art == "nicht prüfbar")
    n_hin = sum(1 for b in erg.befunde if b.art == "Hinweis")
    z = [
        f"# Nachweis-Vorprüfung {titel} — {datum}",
        "",
        "> Erzeugt von `scripts/kit-checks/nachweis_vorpruefung.py` (Kit v3.9, B3) — deterministisch, ohne Modell.",
        f"> Projekt: `{root}` · Prüfumfang: {'Meilenstein ' + ms if ms else 'ganzes Projekt'}",
        "",
        "**Worum es hier geht**",
        f"- {titel} — {'Meilenstein, dessen Abnahme ansteht' if ms else 'alle Meilensteine'} — Befunde vor der Regelprüfung beheben lassen",
        "- T1/T2 — Testregeln „eine Nummernkette\" und „Abdeckung\" — nichts, die Maschine bessert nach",
        "- T7/T8/T11 — Testregeln Spur, Befunde, Kostenmaßstab — nichts",
        "- K2 — Kürzel-Kopfzeile, jedes Kürzel steht in der Legende — nichts",
        "- B11/B12 — Aufgabenliste des Menschen, Pflichtabschnitte im Arbeitsplan — nichts",
        "- V2 — der Mensch sucht nichts selbst — nichts",
        "- D14 — eine Lücke wird gemeldet, nie als „in Ordnung\" gezählt — nichts",
        "- PROJ-n, PKT-m, TC-n-m, BUG-n, REQ-… — Feature, Paket, Testfall, Befund, Anforderung — nichts",
        "",
        f"## Ergebnis: {'ROT' if erg.rot else 'GRÜN'} — {n_bef} Befunde · {n_np} nicht prüfbar · {n_hin} Hinweise",
        "",
        "| Prüfart | geprüft | Befunde | nicht prüfbar | Hinweise |",
        "|---|---|---|---|---|",
    ]
    for pa in PRUEFARTEN:
        b = [x for x in erg.befunde if x.pruefart == pa]
        z.append(f"| {pa} | {erg.geprueft.get(pa, 0)} | {sum(x.art == 'Befund' for x in b)} | "
                 f"{sum(x.art == 'nicht prüfbar' for x in b)} | {sum(x.art == 'Hinweis' for x in b)} |")
    z += ["", "„geprüft\" zählt Pakete, Testfälle, Befunde, Kürzel, Pflichtabschnitte, Läufe oder Aufgaben. "
          "Eine Prüfart mit 0 geprüft und ohne „nicht prüfbar\" hatte nichts im Umfang.", ""]
    if erg.notizen:
        z += ["**Grundlage:**"] + [f"- {n}" for n in erg.notizen] + [""]
    z += ["## Befunde", "", "| Nr | Art | Prüfart | Datei:Zeile | Regel | Was fehlt |", "|---|---|---|---|---|---|"]
    reihenfolge = {"nicht prüfbar": 0, "Befund": 1, "Hinweis": 2}
    for i, b in enumerate(sorted(erg.befunde, key=lambda x: (reihenfolge[x.art], PRUEFARTEN.index(x.pruefart))), 1):
        was = b.was.replace("|", "/")
        z.append(f"| V{i} | {b.art} | {b.pruefart} | `{b.ort}` | {b.regel} | {was} |")
    if not erg.befunde:
        z.append("| — | — | — | — | — | keine |")
    z += ["", "**Nächster Schritt:** " + ("Befunde und „nicht prüfbar\" beheben (oder vom PM als akzeptiert "
          "vermerken), dann erneut laufen lassen; erst danach die Regelprüfung." if erg.rot else
          "Regelprüfung starten; der Auditor prüft zwei „in Ordnung\"-Stellen dieses Berichts stichprobenartig nach."), ""]
    return "\n".join(z)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Nachweis-Vorprüfung vor jeder Regelprüfung (Kit v3.9, B3)")
    ap.add_argument("--milestone", help="Meilenstein, z. B. M7 (ohne: ganzes Projekt)")
    ap.add_argument("--root", default=".", help="Projektwurzel (Standard: aktueller Ordner)")
    ap.add_argument("--out", help="Berichtsdatei (Standard: docs/tests/<Mx|gesamt>-Vorpruefung-<Datum>.md)")
    ap.add_argument("--template", help="Arbeitsplan-Vorlage (Standard: aus dem Projekt, sonst aus dem Kit)")
    ap.add_argument("--date", help="Datum im Bericht (JJJJ-MM-TT), Standard heute")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"Projektwurzel {root} gibt es nicht", file=sys.stderr)
        return 2
    ms = args.milestone.upper() if args.milestone else None
    if ms and not re.fullmatch(r"M\d{1,2}", ms):
        print(f"--milestone erwartet Mx (z. B. M7), nicht {args.milestone}", file=sys.stderr)
        return 2
    datum = args.date or _dt.date.today().isoformat()

    erg = Ergebnis()
    pruefe_kette_und_befunde(root, ms, erg)
    pruefe_kuerzel(root, erg)
    pruefe_arbeitsplan(root, ms, erg, args.template)
    pruefe_messstand(root, ms, erg)
    pruefe_aufgaben(root, erg)

    text = bericht(erg, ms, root, datum)
    out = Path(args.out) if args.out else root / "docs" / "tests" / f"{ms or 'gesamt'}-Vorpruefung-{datum}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    n_bef = sum(1 for b in erg.befunde if b.art == "Befund")
    n_np = sum(1 for b in erg.befunde if b.art == "nicht prüfbar")
    print(f"Vorprüfung {ms or 'gesamt'}: {'ROT' if erg.rot else 'GRÜN'} — {n_bef} Befunde, {n_np} nicht prüfbar. "
          f"Bericht: {os.path.relpath(out)}")
    return 1 if erg.rot else 0


if __name__ == "__main__":
    sys.exit(main())
