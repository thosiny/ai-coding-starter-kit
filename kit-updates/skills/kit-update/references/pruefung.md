# Prüfung nach dem Einbau (vor Commit)

```bash
cd ai-coding-starter-kit
# 1. Bereitstellungskopie = installierte Datei (je geänderter Datei)
diff -q kit-updates/skills/<skill>/SKILL.md .claude/skills/<skill>/SKILL.md
# 2. keine Verweise auf alte Pfade nach Verschiebungen
grep -rn "<alter Pfad>" --include=*.md . | grep -v proposals/
# 3. keine Projekt- oder Kundennamen im Kern (Liste je Lauf ergänzen)
grep -rniE "bpa|salon|voice-agent-poc|adam" .claude/rules .claude/skills docs/*.md | grep -v "Beleg"
# 4. Frontmatter jeder geänderten Skill-Datei: name + description vorhanden
head -5 .claude/skills/*/SKILL.md | grep -c "^name:"
```

Treffer bei 3 sind nicht automatisch Fehler (ein zitierter Beleg ist erlaubt) — aber jeder Treffer
wird angesehen und entweder verallgemeinert oder als Beleg markiert.
