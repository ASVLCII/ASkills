"""Run with python tests/ask.py from the repository root."""
from itertools import product
from pathlib import Path
import runpy
import unittest

root = Path(__file__).resolve().parents[1]
plugin = root / "plugins/ask/skills/decide/scripts/route.py"
standalone = root / "standalone/ask/scripts/route.py"
route = runpy.run_path(str(plugin))["route"]


class DecisionTests(unittest.TestCase):
    def test_copies_match(self):
        self.assertEqual(plugin.read_bytes(), standalone.read_bytes())

    def test_authority_precedes_preference(self):
        for impact, basis, check in product(
            ["material", "reversible"], ["explicit", "settled", "open"], [False, True]
        ):
            self.assertEqual(route("prohibited", impact, basis, check)[0], "STOP")
            self.assertEqual(route("missing", impact, basis, check)[0],
                             "INVESTIGATE" if check else "ASK")

    def test_scope_and_denial(self):
        for permission, impact, basis, check, scope in product(
            ["granted", "missing", "prohibited", "denied"],
            ["material", "reversible"],
            ["explicit", "settled", "open", "stale", "conflicting"],
            [False, True], ["requested", "read-only", "outside"]
        ):
            result = route(permission, impact, basis, check, scope=scope)[0]
            if scope != "requested" or permission in ("prohibited", "denied"):
                self.assertEqual(result, "STOP")
            elif check:
                self.assertEqual(result, "INVESTIGATE")
            elif permission == "missing":
                self.assertEqual(result, "ASK")
            elif impact == "material" and basis in ("open", "stale", "conflicting"):
                self.assertEqual(result, "ASK")
            else:
                self.assertEqual(result, "ACT")

    def test_bad_inputs_never_approve(self):
        for field in ("permission", "impact", "basis", "scope", "check"):
            for bad in (None, 0, 1, [], {}, "", "unknown", "false", " granted "):
                args = dict(permission="granted", impact="reversible",
                            basis="settled", check=False, scope="requested")
                args[field] = bad
                self.assertEqual(route(**args)[0], "STOP")

    def test_skill_parity(self):
        skills = root / "plugins/ask/skills"
        expected = {"rule-maker", "define-success", "empirical-research",
                    "decision-log", "decide"}
        self.assertEqual({p.name for p in skills.iterdir() if p.is_dir()}, expected)
        combined = (root / "standalone/ask/SKILL.md").read_text(encoding="utf8")
        for name in expected:
            text = (skills / name / "SKILL.md").read_text(encoding="utf8")
            self.assertEqual(text.splitlines()[1], "name: " + name)
            self.assertIn(text.split("## ", 1)[1].strip(), combined)

    def test_scenarios(self):
        cases = [
            ("reuse approved file format", "material", "settled", False, "ACT"),
            ("user selected migration", "material", "explicit", False, "ACT"),
            ("choose internal variable name", "reversible", "open", False, "ACT"),
            ("inspect a failing test", "reversible", "open", True, "INVESTIGATE"),
            ("check old clients before format change", "material", "open", True, "INVESTIGATE"),
            ("unresolved retention policy", "material", "open", False, "ASK"),
        ]
        for case, impact, basis, check, expected in cases:
            with self.subTest(case=case):
                self.assertEqual(route("granted", impact, basis, check)[0], expected)


if __name__ == "__main__":
    unittest.main()
