import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("resolve_spec", Path(__file__).parents[1] / "scripts/resolve_free_call_spec.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ResolveSpecTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs/free-calls").mkdir(parents=True)
        (self.root / "docs/free-calls/a.json").write_text("{}")
        (self.root / "docs/free-calls/b.json").write_text("{}")
        (self.root / module.CANONICAL).write_text("docs/free-calls/a.json\n")
        (self.root / "CURRENT-BATCH").write_text("docs/free-calls/b.json\n")

    def test_wrong_root_pointer_fire_stops(self):
        with self.assertRaisesRegex(ValueError, "Unused root"):
            module.resolve(self.root, event="push", changed=["CURRENT-BATCH", "docs/free-calls/fired/new.md"])

    def test_canonical_pointer_is_used(self):
        self.assertEqual(module.resolve(self.root, event="push", changed=[module.CANONICAL]),
                         "docs/free-calls/a.json")

    def test_intentional_same_spec_refire_is_allowed(self):
        self.assertEqual(module.resolve(self.root, event="push", changed=["docs/free-calls/fired/again.md"]),
                         "docs/free-calls/a.json")

    def test_manual_explicit_spec_is_used(self):
        self.assertEqual(module.resolve(self.root, "docs/free-calls/b.json", event="workflow_dispatch"),
                         "docs/free-calls/b.json")

    def test_missing_explicit_spec_does_not_fall_back(self):
        with self.assertRaises(ValueError):
            module.resolve(self.root, "missing.json")

    def test_multiline_and_outside_paths_are_refused(self):
        for path in ["docs/free-calls/a.json\nOTHER=value", "../outside.json"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                module.resolve(self.root, path)
