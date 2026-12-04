"""Executable role/distribution checks; agent behavior is forward-tested separately."""
from pathlib import Path
import shutil, subprocess, sys, tempfile, unittest
ROOT = Path(__file__).resolve().parents[1]
class DelegationDistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)/"distribution"
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns(".git","__pycache__"))
    def tearDown(self): self.temp.cleanup()
    def validate(self):
        return subprocess.run([sys.executable,"scripts/validate.py"],cwd=self.root,capture_output=True,text=True)
    def test_exact_four_agent_profiles_and_explicit_invocation(self):
        import tomllib
        expected = {
            "sdd-planner": ("gpt-6.2-astra", "high", "workspace-write"),
            "sdd-implementer-main": ("gpt-6.1-terra", "high", "workspace-write"),
            "sdd-implementer-simple": ("gpt-6-luna", "high", "workspace-write"),
            "sdd-reviewer": ("gpt-6.2-astra", "high", "read-only"),
        }
        profiles = {}
        for path in (self.root / "agents").glob("sdd-*.toml"):
            profile = tomllib.loads(path.read_text())
            self.assertEqual(path.stem, profile["name"])
            profiles[path.stem] = tuple(profile[key] for key in ("model", "model_reasoning_effort", "sandbox_mode"))
        self.assertEqual(profiles, expected)
        metadata = self.root / "skills/sdd-workflow/agents/openai.yaml"
        self.assertRegex(metadata.read_text(), r"(?m)^policy:\n  allow_implicit_invocation: false$")
        self.assertEqual(self.validate().returncode,0)
    def test_writable_reviewer_is_rejected(self):
        p=self.root/"agents/sdd-reviewer.toml"
        p.write_text(p.read_text().replace('sandbox_mode = "read-only"','sandbox_mode = "workspace-write"'))
        r=self.validate();self.assertNotEqual(r.returncode,0);self.assertIn("canonical agent settings",r.stderr)
    def test_extra_writer_cannot_silently_reenter_distribution(self):
        (self.root/"agents/sdd-implementer-high.toml").write_text('name = "sdd-implementer-high"\nmodel = "gpt-6-luna"\nmodel_reasoning_effort = "high"\nsandbox_mode = "workspace-write"\n')
        r=self.validate();self.assertNotEqual(r.returncode,0);self.assertIn("canonical agent set",r.stderr)

    def test_wrong_implementer_model_or_effort_is_rejected(self):
        path = self.root / "agents/sdd-implementer-main.toml"
        original = path.read_text()
        for old, new in (("gpt-6.1-terra", "gpt-6.1-sol"), ('"high"', '"medium"')):
            with self.subTest(new=new):
                path.write_text(original.replace(old, new))
                result = self.validate()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("invalid canonical agent settings in sdd-implementer-main.toml", result.stderr)

    def test_orchestrator_routes_after_approval_and_implementer_owns_tdd(self):
        skill_root = self.root / "skills/sdd-workflow"
        skill = (skill_root / "SKILL.md").read_text()
        execution = (skill_root / "references/execution.md").read_text()
        lifecycle = (skill_root / "references/lifecycle-and-gates.md").read_text()
        self.assertIn("Only the invoking chat dispatches", skill)
        self.assertIn("explicit user approval", lifecycle)
        self.assertIn("PLAN_AUTHORIZATION_REQUIRED", lifecycle)
        self.assertNotIn("Main implements and verifies by default", execution)
        self.assertIn("sdd-implementer-main", execution)
        self.assertIn("sdd-implementer-simple", execution)
        self.assertIn("expected failure before editing the behavior", execution)
        self.assertIn("active ownership must end before reassignment", execution)
if __name__ == "__main__": unittest.main()
