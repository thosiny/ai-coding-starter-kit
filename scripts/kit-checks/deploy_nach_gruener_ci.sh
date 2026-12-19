#!/usr/bin/env bash
# =====================================================================================
# Bereitstellung nur hinter grüner CI — mit Nachweis, dass die neue Version live ist
# (Kit v3.9, B4b + B5 + E13-Kernsatz). VORLAGE: je Projekt die drei Variablen unten setzen.
#
# Was dieses Skript tut, in Klartext:
#   1. Es nimmt den aktuellen Stand von main (Commit-Kennung) und wartet, bis die automatische
#      Prüfung (CI) für genau diesen Stand fertig ist. Ist sie nicht grün, bricht es ab —
#      es wird nichts bereitgestellt.
#   2. Erst dann startet es die Bereitstellung (der Befehl steht in DEPLOY_CMD).
#   3. Danach fragt es das Live-System, welche Version läuft (VERSION_URL liefert die
#      Commit-Kennung). Erst wenn das Live-System genau diese Kennung meldet, gilt die
#      Bereitstellung als erfolgt. Sonst: Abbruch mit Meldung „nicht live".
#   Warum: In einem realen Projekt wurde zweimal „live behoben" gemeldet, obwohl der
#   Bereitstellungs-Schritt nie lief, und einmal trotz roter CI bereitgestellt.
#
# Ausführen tut es ein Agent, nie der Mensch (general.md, B1). Ausgabe nennt immer die
# CI-Lauf-Nummer (B4e: „grün" nur mit Lauf-Nummer).
#
# Einstellungen (Umgebungsvariablen):
#   DEPLOY_CMD        Pflicht. Befehl der Bereitstellung, z. B. "npx vercel deploy --prod --yes"
#                     oder "lk agent deploy". Er läuft erst nach grüner CI.
#   VERSION_URL       Pflicht. Adresse, die die laufende Version liefert (Text oder JSON, der die
#                     volle oder die ersten 7 Zeichen der Commit-Kennung enthält), z. B.
#                     https://<app>/api/version. Ohne sie ist „live" nicht prüfbar (D14) → Abbruch.
#   CI_WORKFLOW       Name der CI-Datei (Standard: ci.yml).
#   BRANCH            Standard: main.
#   LIVE_TIMEOUT_S    Wie lange auf die neue Version gewartet wird (Standard: 600).
#   CI_WAIT_START_S   Wie lange auf das Erscheinen des CI-Laufs gewartet wird (Standard: 300).
#
# Prüfung der Vorlage: `bash -n scripts/kit-checks/deploy_nach_gruener_ci.sh` (läuft in der CI).
# Belegt nur lokal über `gh run list --help` / `gh run watch --help` (gh 2.89): Schalter
# --commit, --workflow, --json, --jq bzw. --exit-status. Nicht belegt: Verhalten gegen ein echtes Repo.
# =====================================================================================
set -euo pipefail

: "${DEPLOY_CMD:?DEPLOY_CMD fehlt — Befehl der Bereitstellung setzen}"
: "${VERSION_URL:?VERSION_URL fehlt — ohne Versionsadresse ist „live“ nicht prüfbar (D14)}"
CI_WORKFLOW="${CI_WORKFLOW:-ci.yml}"
BRANCH="${BRANCH:-main}"
LIVE_TIMEOUT_S="${LIVE_TIMEOUT_S:-600}"
CI_WAIT_START_S="${CI_WAIT_START_S:-300}"

melde() { printf '[bereitstellung] %s\n' "$*"; }
abbruch() { printf '[bereitstellung] ABBRUCH: %s\n' "$*" >&2; exit 1; }

command -v gh >/dev/null || abbruch "GitHub-Werkzeug gh fehlt — CI-Stand nicht prüfbar, keine Bereitstellung"
command -v curl >/dev/null || abbruch "curl fehlt — Live-Version nicht prüfbar, keine Bereitstellung"

# --- 1. Stand von main bestimmen ------------------------------------------------------
git fetch --quiet origin "$BRANCH"
SHA="$(git rev-parse "origin/$BRANCH")"
SHORT="${SHA:0:7}"
if [ "$(git rev-parse HEAD)" != "$SHA" ]; then
  abbruch "Arbeitskopie (HEAD $(git rev-parse --short HEAD)) ist nicht origin/$BRANCH ($SHORT) — erst auf diesen Stand wechseln"
fi
melde "Stand $BRANCH: $SHORT"

# --- 2. Auf den CI-Lauf genau dieses Commits warten -----------------------------------
RUN_ID=""
waited=0
while [ -z "$RUN_ID" ]; do
  RUN_ID="$(gh run list --workflow "$CI_WORKFLOW" --branch "$BRANCH" --commit "$SHA" --limit 1 \
            --json databaseId --jq '.[0].databaseId // empty')"
  if [ -z "$RUN_ID" ]; then
    [ "$waited" -ge "$CI_WAIT_START_S" ] && abbruch "kein CI-Lauf für $SHORT nach ${CI_WAIT_START_S} s gefunden"
    sleep 10; waited=$((waited + 10))
  fi
done
melde "CI-Lauf $RUN_ID für $SHORT — warte auf das Ergebnis"
if ! gh run watch "$RUN_ID" --exit-status --interval 15 >/dev/null; then
  abbruch "CI-Lauf $RUN_ID ist NICHT grün — keine Bereitstellung (B4b)"
fi
CONCLUSION="$(gh run view "$RUN_ID" --json conclusion --jq .conclusion)"
[ "$CONCLUSION" = "success" ] || abbruch "CI-Lauf $RUN_ID endete mit „$CONCLUSION“ — keine Bereitstellung"
melde "CI grün: Lauf $RUN_ID ($SHORT)"

# --- 3. Bereitstellen -----------------------------------------------------------------
melde "starte Bereitstellung: $DEPLOY_CMD"
bash -c "$DEPLOY_CMD"
melde "Bereitstellungs-Befehl beendet — das heißt noch NICHT live (B5)"

# --- 4. Live-Version prüfen -----------------------------------------------------------
deadline=$(( $(date +%s) + LIVE_TIMEOUT_S ))
while :; do
  LIVE="$(curl -fsS --max-time 10 "$VERSION_URL" 2>/dev/null || true)"
  if printf '%s' "$LIVE" | grep -q -e "$SHA" -e "$SHORT"; then
    melde "BEREITGESTELLT: das Live-System meldet $SHORT (CI-Lauf $RUN_ID, Adresse $VERSION_URL)"
    exit 0
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    abbruch "nicht live: $VERSION_URL meldet nach ${LIVE_TIMEOUT_S} s nicht $SHORT (Antwort: ${LIVE:0:120}) — Stand „gemergt, nicht live“"
  fi
  sleep 15
done
