import importlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


app = importlib.import_module("File replacement")


class PreferencesTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.path = Path(temporary.name) / "config.cfg"

    def test_saves_preferences_and_reads_them_back(self):
        app.Preferences(keep_backup=False, limit_history=True, include_skills=True).save(self.path)

        self.assertIn("backup_history = 100", self.path.read_text(encoding="utf-8"))
        self.assertEqual(
            app.Preferences.load(self.path),
            app.Preferences(keep_backup=False, limit_history=True, include_skills=True),
        )

    def test_missing_or_malformed_config_uses_safe_defaults(self):
        defaults = app.Preferences(keep_backup=True, limit_history=False, include_skills=False)
        self.assertEqual(app.Preferences.load(self.path), defaults)
        self.path.write_text("[broken", encoding="utf-8")
        self.assertEqual(app.Preferences.load(self.path), defaults)

    def test_first_launch_creates_default_config_and_later_launch_keeps_preferences(self):
        self.assertEqual(app.Preferences.load_or_create(self.path), app.Preferences())
        self.assertTrue(self.path.is_file())
        self.assertIn("include_skills = false", self.path.read_text(encoding="utf-8"))

        customized = app.Preferences(keep_backup=False, limit_history=True, include_skills=True)
        customized.save(self.path)
        self.assertEqual(app.Preferences.load_or_create(self.path), customized)

    def test_invalid_values_fall_back_individually(self):
        self.path.write_text(
            "[preferences]\nkeep_backup=invalid\nbackup_history=200\ninclude_skills=on\n",
            encoding="utf-8",
        )

        self.assertEqual(
            app.Preferences.load(self.path),
            app.Preferences(keep_backup=True, limit_history=False, include_skills=True),
        )


class InstructionFilesTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name) / "home"
        self.repository = self.home / "thư mục dự án"
        self.repository.mkdir(parents=True)
        self.files = app.InstructionFiles(self.repository, self.home)

    @staticmethod
    def write(path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def test_replaces_only_selected_agent_and_restores_original_bytes(self):
        gemini = Path(".gemini/GEMINI.md")
        claude = Path(".claude/CLAUDE.md")
        original = "Xin chào\r\n".encode("utf-8")
        self.write(self.repository / gemini, b"New Gemini\n")
        self.write(self.repository / claude, b"New Claude\n")
        self.write(self.home / gemini, original)
        self.write(self.home / claude, b"Original Claude\n")

        self.assertEqual(self.files.replace(["Gemini CLI"]), {"Gemini CLI": None})
        self.assertEqual((self.home / gemini).read_bytes(), b"New Gemini\n")
        self.assertEqual((self.home / claude).read_bytes(), b"Original Claude\n")

        reopened = app.InstructionFiles(self.repository, self.home)
        snapshot, = reopened.backups()
        self.assertEqual(snapshot.parent, (self.repository / ".backup").resolve())
        self.assertEqual(reopened.restore(["Gemini CLI"], snapshot), {"Gemini CLI": None})
        self.assertEqual((self.home / gemini).read_bytes(), original)

    def test_clean_install_creates_the_five_requested_paths(self):
        agent_paths = {
            "Gemini CLI": ".gemini/GEMINI.md",
            "Claude Code": ".claude/CLAUDE.md",
            "Codex": ".codex/AGENTS.md",
            "OpenCode": ".config/opencode/AGENTS.md",
            "GitHub Copilot": ".copilot/copilot-instructions.md",
        }
        for name, path in agent_paths.items():
            self.write(self.repository / path, name.encode())

        self.assertEqual(self.files.replace(agent_paths), dict.fromkeys(agent_paths))
        for name, path in agent_paths.items():
            with self.subTest(agent=name):
                self.assertEqual((self.home / path).read_bytes(), name.encode())
        self.assertEqual(self.files.backups(), [])

    def test_replacing_without_backup_overwrites_existing_file(self):
        path = Path(".codex/AGENTS.md")
        self.write(self.repository / path, b"new")
        self.write(self.home / path, b"old")

        self.assertEqual(self.files.replace(["Codex"], backup=False), {"Codex": None})
        self.assertEqual((self.home / path).read_bytes(), b"new")
        self.assertEqual(self.files.backups(), [])

    def test_missing_source_preserves_original_and_other_agent_still_installs(self):
        self.write(self.home / ".codex/AGENTS.md", b"keep")
        self.write(self.repository / ".gemini/GEMINI.md", b"new")

        results = self.files.replace(["Codex", "Gemini CLI"])

        self.assertIn("Repository file is missing", results["Codex"])
        self.assertIsNone(results["Gemini CLI"])
        self.assertEqual((self.home / ".codex/AGENTS.md").read_bytes(), b"keep")
        self.assertEqual((self.home / ".gemini/GEMINI.md").read_bytes(), b"new")

    def test_directory_at_destination_is_preserved(self):
        path = Path(".claude/CLAUDE.md")
        self.write(self.repository / path, b"new")
        (self.home / path).mkdir(parents=True)

        results = self.files.replace(["Claude Code"])

        self.assertIn("Expected a regular file", results["Claude Code"])
        self.assertTrue((self.home / path).is_dir())

    def test_unwritable_backup_path_prevents_overwrite(self):
        path = Path(".codex/AGENTS.md")
        self.write(self.repository / path, b"new")
        self.write(self.home / path, b"old")
        self.write(self.repository / ".backup", b"blocking file")

        results = self.files.replace(["Codex"])

        self.assertIsNotNone(results["Codex"])
        self.assertEqual((self.home / path).read_bytes(), b"old")

    def test_failed_final_write_preserves_original_and_cleans_temporary_file(self):
        path = Path(".codex/AGENTS.md")
        destination = (self.home / path).resolve()
        self.write(self.repository / path, b"new")
        self.write(destination, b"old")
        original_replace = Path.replace

        def fail_for_global_file(source, target):
            if target == destination:
                raise PermissionError("Global file is locked")
            return original_replace(source, target)

        with patch.object(Path, "replace", fail_for_global_file):
            results = self.files.replace(["Codex"])

        self.assertIn("Global file is locked", results["Codex"])
        self.assertEqual(destination.read_bytes(), b"old")
        self.assertEqual(list(destination.parent.iterdir()), [destination])
        self.assertEqual(len(self.files.backups()), 1)

    def test_backup_history_keeps_earlier_copies_and_can_recreate_deleted_file(self):
        path = Path(".codex/AGENTS.md")
        self.write(self.repository / path, b"first update")
        self.write(self.home / path, b"original")
        self.files.replace(["Codex"])
        older, = self.files.backups()
        self.write(self.repository / path, b"second update")
        self.files.replace(["Codex"])
        (self.home / path).unlink()

        newer, previous = self.files.backups()
        self.assertEqual(previous, older)
        self.assertEqual(self.files.restore(["Codex"], newer), {"Codex": None})
        self.assertEqual((self.home / path).read_bytes(), b"first update")
        self.assertEqual(self.files.restore(["Codex"], previous), {"Codex": None})
        self.assertEqual((self.home / path).read_bytes(), b"original")

    def test_unlimited_history_and_limit_preserve_the_newest_100_repository_backups(self):
        path = Path(".codex/AGENTS.md")
        self.write(self.repository / path, b"replacement")
        unrelated = self.repository / ".backup" / "another-tool" / path
        self.write(unrelated, b"unrelated backup")
        previous = self.home / ".ai-readme-global/backups/2025-06-15 12-00-00.000000-previous"
        self.write(previous / path, b"legacy backup")
        for version in range(101):
            self.write(self.home / path, f"version {version}".encode())
            self.assertEqual(self.files.replace(["Codex"]), {"Codex": None})

        history = self.files.backups()
        self.assertEqual(len(history), 102)
        self.assertEqual((history[0] / path).read_bytes(), b"version 100")

        self.files.keep_latest_backups()

        self.assertEqual(self.files.backups(), history[:100] + history[-1:])
        self.assertFalse(history[-2].exists())
        self.assertEqual(unrelated.read_bytes(), b"unrelated backup")
        self.assertEqual(self.files.restore(["Codex"], previous.resolve()), {"Codex": None})
        self.assertEqual((self.home / path).read_bytes(), b"legacy backup")

    def test_restoring_agent_missing_from_backup_preserves_current_file(self):
        codex = Path(".codex/AGENTS.md")
        copilot = Path(".copilot/copilot-instructions.md")
        self.write(self.repository / codex, b"new")
        self.write(self.home / codex, b"old")
        self.write(self.home / copilot, b"keep")
        self.files.replace(["Codex"])
        snapshot, = self.files.backups()

        results = self.files.restore(["Codex", "GitHub Copilot"], snapshot)

        self.assertIsNone(results["Codex"])
        self.assertIn("does not contain", results["GitHub Copilot"])
        self.assertEqual((self.home / codex).read_bytes(), b"old")
        self.assertEqual((self.home / copilot).read_bytes(), b"keep")

    def test_source_and_destination_that_are_the_same_file_are_preserved(self):
        path = Path(".codex/AGENTS.md")
        self.write(self.home / path, b"keep")
        files = app.InstructionFiles(self.home, self.home)

        results = files.replace(["Codex"])

        self.assertIn("refer to the same file", results["Codex"])
        self.assertEqual((self.home / path).read_bytes(), b"keep")
        self.assertEqual(files.backups(), [])

    def test_no_selection_changes_nothing(self):
        self.assertEqual(self.files.replace([]), {})
        self.assertEqual(self.files.backups(), [])

    def test_skill_copy_uses_selected_agents_global_paths_and_copies_resources(self):
        paths = {
            "Claude Code": Path(".claude/skills"),
            "Codex": Path(".agents/skills"),
            "Gemini CLI": Path(".gemini/skills"),
            "OpenCode": Path(".config/opencode/skills"),
        }
        for relative in paths.values():
            self.write(self.repository / relative / "review/SKILL.md", b"instructions")
            self.write(self.repository / relative / "review/references/example.txt", b"resource")

        selected = ["Claude Code", "Codex", "Gemini CLI"]
        self.assertEqual(self.files.copy_skills(selected), (3, 0, {}))
        for agent in selected:
            with self.subTest(agent=agent):
                installed = self.home / paths[agent] / "review"
                self.assertEqual((installed / "SKILL.md").read_bytes(), b"instructions")
                self.assertEqual((installed / "references/example.txt").read_bytes(), b"resource")
        self.assertFalse((self.home / paths["OpenCode"]).exists())

    def test_opencode_copies_grouped_and_flat_skills_but_preserves_local_copies(self):
        relative = Path(".config/opencode/skills")
        source = self.repository / relative
        installed = self.home / relative
        self.write(source / "tools/relist/SKILL.md", b"new")
        self.write(source / "review.md", b"flat skill")
        self.write(source / "tools/extra/SKILL.md", b"new skill")
        self.write(source / "tools/unrelated.txt", b"unrelated")
        self.write(installed / "tools/relist/SKILL.md", b"local copy")

        self.assertEqual(self.files.copy_skills(["OpenCode"]), (2, 1, {}))
        self.assertEqual(self.files.copy_skills(["OpenCode"]), (0, 3, {}))
        self.assertEqual((installed / "tools/relist/SKILL.md").read_bytes(), b"local copy")
        self.assertEqual((installed / "tools/extra/SKILL.md").read_bytes(), b"new skill")
        self.assertEqual((installed / "review.md").read_bytes(), b"flat skill")
        self.assertFalse((installed / "tools/unrelated.txt").exists())

    def test_empty_or_unsupported_skill_sources_do_not_create_global_folders(self):
        (self.repository / ".gemini/skills").mkdir(parents=True)
        self.write(self.repository / ".copilot/skills/review/SKILL.md", b"outside requested agents")

        self.assertEqual(self.files.copy_skills(["Gemini CLI", "Claude Code", "GitHub Copilot"]), (0, 0, {}))
        self.assertFalse((self.home / ".gemini").exists())
        self.assertFalse((self.home / ".claude").exists())
        self.assertFalse((self.home / ".copilot").exists())


if __name__ == "__main__":
    unittest.main()
