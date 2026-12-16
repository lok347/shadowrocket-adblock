import copy
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import weekly_release as release


class WeeklyReleaseTests(unittest.TestCase):
    def test_preparation_and_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = "#!name=AdBlock_lok.20261211\n#!desc=old\n[Rule]\nDOMAIN-SUFFIX,guard.example,DIRECT\nDOMAIN-SUFFIX,old.example,REJECT\n\n[URL Rewrite]\nkeep\n[MITM]\nkeep\n"
            (root / "Shadowrocket-AdBlock.sgmodule").write_text(old)
            (root / "README.md").write_text("当前稳定版本：**AdBlock_lok.20261211**\n2026-12-11 稳定版发布：old\nShadowrocket-AdBlock-lok.20261211.sgmodule\n")
            (root / "CHANGELOG.md").write_text("# Changelog\n")
            record = {"counts": {"guard_conflicts": 0, "source_exception_conflicts": 0, "ready_for_review": 1},
                      "candidates": [{"domain": "new.example", "decision": "candidate_only_unverified"}],
                      "sources": {"easylist_china": {"head_commit": "a", "base_commit": "b"}}}
            rules = "DOMAIN-SUFFIX,new.example\n"
            writes = release.prepare(root, "2026-12-16", copy.deepcopy(record), rules, "")
            fixed = writes[root / "Shadowrocket-AdBlock.sgmodule"]
            self.assertEqual(fixed, writes[root / "Shadowrocket-AdBlock-lok.20261216.sgmodule"])
            self.assertIn("DOMAIN-SUFFIX,new.example,REJECT", fixed)
            self.assertEqual(fixed.split("[URL Rewrite]")[1], old.split("[URL Rewrite]")[1])
            self.assertEqual((root / "Shadowrocket-AdBlock.sgmodule").read_text(), old)
            for key in ("removed_still_rejected_locally", "new_exceptions_affecting_local_reject", "awa_removed_rules"):
                bad = copy.deepcopy(record)
                bad[key] = ["risk.example"]
                with self.assertRaises(RuntimeError):
                    release.prepare(root, "2026-12-16", bad, rules, "")
            bad = copy.deepcopy(record)
            bad["counts"]["guard_conflicts"] = 1
            with self.assertRaises(RuntimeError):
                release.prepare(root, "2026-12-16", bad, rules, "")
            with self.assertRaises(RuntimeError):
                release.prepare(root, "2026-12-16", copy.deepcopy(record), "DOMAIN-SUFFIX,other.example\n", "")


if __name__ == "__main__":
    unittest.main()
