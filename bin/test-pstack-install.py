import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="pstack-install-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "source checkout"
        (self.repo / "bin").mkdir(parents=True)
        shutil.copy2(Path(__file__).with_name("pstack-install"), self.repo / "bin/pstack-install")
        self.skill = self.repo / "skills/how"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: how\ndescription: Explain code\n---\n")
        (self.skill / "references/prompt.md").write_text("Read the source.\n")
        self.config = self.root / "agent config"
        self.target = self.config / "skills"
        self.codex_target = self.root / "codex skills"
        (self.target / "unrelated").mkdir(parents=True)
        (self.target / "unrelated/keep").write_bytes(b"untouched\x00")

    def run_installer(self, *args, expected=0, agent="claude"):
        result = subprocess.run(
            ["/bin/bash", str(self.repo / "bin/pstack-install"), *args, "--agent", agent],
            env={**os.environ, "CLAUDE_CONFIG_DIR": str(self.config),
                 "PSTACK_CODEX_SKILLS_DIR": str(self.codex_target)},
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def assert_unrelated(self):
        self.assertEqual((self.target / "unrelated/keep").read_bytes(), b"untouched\x00")

    def test_copy_conflict_force_and_uninstall(self):
        self.run_installer("install")
        self.assertEqual((self.target / "how/references/prompt.md").read_bytes(),
                         (self.skill / "references/prompt.md").read_bytes())
        (self.target / "how/local-edit").write_text("old copy")
        self.run_installer("install", expected=1)
        self.assertTrue((self.target / "how/local-edit").exists())
        self.run_installer("install", "--force")
        self.assertFalse((self.target / "how/local-edit").exists())
        self.assertIn("1 installed, 0 missing", self.run_installer("status"))
        self.run_installer("uninstall")
        self.assertFalse((self.target / "how").exists())
        self.assert_unrelated()

    def test_dry_run_does_not_write(self):
        self.assertIn("would copy 1", self.run_installer("install", "--dry-run"))
        self.assertFalse((self.target / "how").exists())
        self.run_installer("install")
        self.assertIn("would remove 1", self.run_installer("uninstall", "--dry-run"))
        self.assertTrue((self.target / "how/SKILL.md").exists())
        self.assert_unrelated()

    def test_broken_skill_symlink_is_a_conflict(self):
        (self.target / "how").symlink_to(self.root / "missing")
        self.run_installer("install", expected=1)
        self.run_installer("install", "--force")
        self.assertFalse((self.target / "how").is_symlink())
        self.assertTrue((self.target / "how/SKILL.md").exists())
        self.assert_unrelated()

    def test_source_alias_is_rejected_before_deleting(self):
        shutil.rmtree(self.target)
        self.target.symlink_to(self.repo / "skills", target_is_directory=True)
        for args in [("install", "--force"), ("uninstall",)]:
            self.assertIn("refusing target", self.run_installer(*args, expected=2))
            self.assertTrue((self.skill / "SKILL.md").exists())

    def test_missing_command_is_not_an_install(self):
        self.run_installer(expected=2)
        self.assertFalse((self.target / "how").exists())

    def test_new_target_inside_source_is_rejected_before_creation(self):
        self.config = self.skill / "new-agent-config"
        self.assertIn("refusing target", self.run_installer("install", expected=2))
        self.assertFalse(self.config.exists())

    def test_codex_replacement_is_scoped_to_its_target(self):
        self.run_installer("install", "--dry-run", agent="codex")
        self.assertFalse(self.codex_target.exists())
        self.run_installer("install", agent="codex")
        installed = self.codex_target / "how"
        (installed / "old-file").write_text("stale")
        self.run_installer("install", expected=1, agent="codex")
        self.run_installer("install", "--force", agent="codex")
        self.assertFalse((installed / "old-file").exists())
        self.assertEqual((installed / "SKILL.md").read_bytes(), (self.skill / "SKILL.md").read_bytes())
        self.assertIn("1 installed, 0 missing", self.run_installer("status", agent="codex"))
        self.assertFalse((self.target / "how").exists())
        self.assert_unrelated()
        self.run_installer("uninstall", agent="codex")
        self.assertFalse(installed.exists())

    def test_dependencies_are_excluded_and_executable_modes_preserved(self):
        deps = self.skill / "scripts/node_modules/package"
        deps.mkdir(parents=True)
        (deps / "index.js").write_text("development dependency")
        script = self.skill / "scripts/helper"
        script.write_text("#!/usr/bin/env node\n")
        script.chmod(0o755)
        self.run_installer("install")
        self.assertFalse((self.target / "how/scripts/node_modules").exists())
        self.assertTrue(os.access(self.target / "how/scripts/helper", os.X_OK))


if __name__ == "__main__":
    unittest.main()
