#!/usr/bin/env python3
"""Wächter-Tests für die Kit-Hooks (v3.8).

Jeder Hook wird hier einmal absichtlich ausgelöst (muss sperren) und einmal im
Normalfall geprüft (darf nicht sperren) — D9: eine Sperre kann in zwei
Richtungen irren. Lauf: `python3 .claude/hooks/tests/test_hooks.py`
Läuft ohne Netz und ohne Projekt-Abhängigkeiten in einem Wegwerf-Ordner.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HOOKS = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def run_hook(name, payload, project, env_extra=None):
    env = dict(os.environ, CLAUDE_PROJECT_DIR=project, **(env_extra or {}))
    return subprocess.run([sys.executable, os.path.join(HOOKS, name)], input=json.dumps(payload),
                          capture_output=True, text=True, env=env, cwd=project, timeout=60)


class Base(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        g = lambda *a: subprocess.run(["git", *a], cwd=self.dir, capture_output=True, check=True)
        g("init", "-q")
        g("config", "user.email", "t@t")
        g("config", "user.name", "t")
        self.write("README.md", "x\n")
        g("add", "-A")
        g("commit", "-qm", "chore(kit): start")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write(self, rel, text):
        p = os.path.join(self.dir, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as fh:
            fh.write(text)


class ConfigProtection(Base):
    def edit(self, rel, old="a", new="b"):
        return run_hook("config-protection.py", {"tool_name": "Edit", "tool_input": {
            "file_path": os.path.join(self.dir, rel), "old_string": old, "new_string": new}}, self.dir)

    def test_blocks_existing_eslint_config(self):
        self.write("web/eslint.config.mjs", "export default []\n")
        r = self.edit("web/eslint.config.mjs")
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertIn("KONFIG-SCHUTZ", r.stderr)

    def test_blocks_tsconfig(self):
        self.write("tsconfig.json", "{}\n")
        self.assertEqual(self.edit("tsconfig.json").returncode, 2)

    def test_allows_new_config_file(self):
        r = run_hook("config-protection.py", {"tool_name": "Write", "tool_input": {
            "file_path": os.path.join(self.dir, "tsconfig.json"), "content": "{}"}}, self.dir)
        self.assertEqual(r.returncode, 0)

    def test_allows_normal_source(self):
        self.write("src/a.ts", "a\n")
        self.assertEqual(self.edit("src/a.ts").returncode, 0)

    def test_pyproject_dependencies_allowed_tool_section_blocked(self):
        self.write("agent/pyproject.toml", "[project]\ndependencies=[]\n[tool.ruff]\nselect=['E']\n")
        self.assertEqual(self.edit("agent/pyproject.toml", "dependencies=[]", "dependencies=['x']").returncode, 0)
        self.assertEqual(self.edit("agent/pyproject.toml", "select=['E']", "select=[]").returncode, 2)

    def test_approval_file_unlocks(self):
        self.write("tsconfig.json", "{}\n")
        self.write("docs/Freigaben-Konfig.md", "tsconfig.json | 19.12.2026 | Pfad-Alias | freigegeben von Thorsten\n")
        self.assertEqual(self.edit("tsconfig.json").returncode, 0)


class PreCommit(Base):
    def commit(self, cmd='git commit -m "feat(PROJ-1): etwas"'):
        return run_hook("pre-commit-check.py", {"tool_name": "Bash", "tool_input": {"command": cmd}}, self.dir)

    def test_ignores_other_commands(self):
        self.assertEqual(run_hook("pre-commit-check.py", {"tool_input": {"command": "git status"}}, self.dir).returncode, 0)

    def test_blocks_secret(self):
        self.write("src/k.ts", 'const k = "sk-ant-api03-' + "A" * 40 + '"\n')
        r = self.commit()
        self.assertEqual(r.returncode, 2)
        self.assertIn("Geheimnis", r.stderr)

    def test_env_example_not_flagged(self):
        self.write(".env.local.example", "ANTHROPIC_API_KEY=sk-ant-api03-" + "A" * 40 + "\n")
        self.assertEqual(self.commit().returncode, 0)

    def test_blocks_console_log_in_source_not_in_test(self):
        self.write("web/src/a.ts", "console.log('x')\n")
        self.assertEqual(self.commit().returncode, 2)
        os.remove(os.path.join(self.dir, "web/src/a.ts"))
        self.write("web/src/a.test.ts", "console.log('x')\n")
        self.assertEqual(self.commit().returncode, 0)

    def test_marker_allows_console(self):
        self.write("web/src/a.ts", "console.log('x') // kit-allow-console\n")
        self.assertEqual(self.commit().returncode, 0)

    def test_message_format(self):
        self.write("src/a.ts", "export const a = 1\n")
        self.assertEqual(self.commit('git commit -m "update stuff"').returncode, 2)
        self.assertEqual(self.commit('git add -A && git commit -m "fix(PROJ-12): Uhrzeit normalisiert"').returncode, 0)
        heredoc = "git commit -m \"$(cat <<'EOF'\ndocs(kit): v3.8\n\nText\nEOF\n)\""
        self.assertEqual(self.commit(heredoc).returncode, 0)


class TypecheckOnStop(Base):
    def test_no_ts_changes_passes(self):
        r = run_hook("typecheck-on-stop.py", {"session_id": "t"}, self.dir)
        self.assertEqual(r.returncode, 0)
        self.assertNotIn("block", r.stdout)

    def test_missing_typescript_is_reported_not_passed(self):
        self.write("web/tsconfig.json", "{}\n")
        self.write("web/src/a.ts", "export const a: number = 'x'\n")
        r = run_hook("typecheck-on-stop.py", {"session_id": "t"}, self.dir)
        self.assertEqual(r.returncode, 0)
        self.assertIn("NICHT gelaufen", r.stdout)

    def test_blocks_on_type_error_then_rips_cord(self):
        tsc = shutil.which("tsc")
        if not tsc:
            self.skipTest("tsc nicht installiert — Sperrfall nicht prüfbar (D14: nicht bestanden, sondern offen)")
        self.write("web/tsconfig.json", '{"compilerOptions":{"strict":true,"noEmit":true},"include":["src"]}\n')
        self.write("web/src/a.ts", "export const a: number = 'x'\n")
        os.makedirs(os.path.join(self.dir, "web/node_modules/.bin"))
        os.symlink(tsc, os.path.join(self.dir, "web/node_modules/.bin/tsc"))
        outs = [json.loads(run_hook("typecheck-on-stop.py", {"session_id": "s1"}, self.dir).stdout or "{}") for _ in range(3)]
        self.assertEqual(outs[0].get("decision"), "block")
        self.assertEqual(outs[1].get("decision"), "block")
        self.assertIn("REISSLEINE", outs[2].get("systemMessage", ""))


class TypecheckPython(Base):
    """C6 (Kit v3.10, Profil voice): mypy über `uv run` für Ordner mit [tool.mypy]."""

    PYPROJECT = "[project]\nname='a'\n[tool.mypy]\nstrict = true\n"

    def fake_uv(self, script):
        """Legt ein Ersatz-`uv` an; liefert PATH ohne echtes uv (nur Systemwerkzeuge + Ersatz)."""
        bindir = os.path.join(self.dir, "_bin")
        os.makedirs(bindir, exist_ok=True)
        if script is not None:
            p = os.path.join(bindir, "uv")
            with open(p, "w") as fh:
                fh.write("#!/bin/sh\n" + script)
            os.chmod(p, 0o755)
        git_dir = os.path.dirname(shutil.which("git"))
        return {"PATH": bindir + os.pathsep + git_dir}

    def stop(self, env, session="py"):
        r = run_hook("typecheck-on-stop.py", {"session_id": session}, self.dir, env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout or "{}")

    def test_no_py_changes_passes_without_running_mypy(self):
        self.write("agent/pyproject.toml", self.PYPROJECT)
        subprocess.run(["git", "add", "-A"], cwd=self.dir, check=True)
        subprocess.run(["git", "commit", "-qm", "chore(kit): py"], cwd=self.dir, check=True)
        out = self.stop(self.fake_uv("echo 'a.py:1: error: sollte nicht laufen'; exit 1\n"))
        self.assertEqual(out, {})

    def test_missing_uv_is_reported_not_passed(self):
        self.write("agent/pyproject.toml", self.PYPROJECT)
        self.write("agent/src/a.py", "x: int = 'y'\n")
        out = self.stop(self.fake_uv(None))
        self.assertNotEqual(out.get("decision"), "block")
        self.assertIn("NICHT gelaufen", out.get("systemMessage", ""))
        self.assertIn("uv fehlt", out.get("systemMessage", ""))

    def test_mypy_missing_in_env_is_reported_not_passed(self):
        self.write("agent/pyproject.toml", self.PYPROJECT)
        self.write("agent/src/a.py", "x = 1\n")
        out = self.stop(self.fake_uv("echo 'error: Failed to spawn: `mypy`' >&2; exit 2\n"))
        self.assertNotEqual(out.get("decision"), "block")
        self.assertIn("mypy startete nicht", out.get("systemMessage", ""))

    def test_folder_without_tool_mypy_is_not_checked(self):
        self.write("agent/pyproject.toml", "[project]\nname='a'\n")
        self.write("agent/src/a.py", "x: int = 'y'\n")
        self.assertEqual(self.stop(self.fake_uv(None)), {})

    def test_mypy_clean_passes(self):
        self.write("agent/pyproject.toml", self.PYPROJECT)
        self.write("agent/src/a.py", "x = 1\n")
        self.assertEqual(self.stop(self.fake_uv("echo 'Success: no issues found in 1 source file'; exit 0\n")), {})

    def test_mypy_error_blocks_then_rips_cord(self):
        self.write("agent/pyproject.toml", self.PYPROJECT)
        self.write("agent/src/a.py", "x: int = 'y'\n")
        env = self.fake_uv("echo 'src/a.py:1: error: Incompatible types in assignment  [assignment]'; exit 1\n")
        outs = [self.stop(env, "s2") for _ in range(3)]
        self.assertEqual(outs[0].get("decision"), "block")
        self.assertIn("agent [mypy]", outs[0].get("reason", ""))
        self.assertEqual(outs[1].get("decision"), "block")
        self.assertIn("REISSLEINE", outs[2].get("systemMessage", ""))


if __name__ == "__main__":
    unittest.main(verbosity=2)
