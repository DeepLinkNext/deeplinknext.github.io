"""Exercise production source plus single-fault variants without network access."""

import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
guard = runpy.run_path(str(ROOT / "scripts/check_site_freshness.py"))
check = guard["check"]


class SiteFreshnessTests(unittest.TestCase):
    def test_current_sources(self):
        for path in guard["REQUIRED"]:
            with self.subTest(path=path):
                self.assertEqual(
                    check(path, (ROOT / path).read_text(encoding="utf-8")), []
                )

    def test_history_and_plans_are_allowed(self):
        text = "R9 2026.11.19.9.post1 · R11.1 离线工具 · R12 尚未发布 · R12 will compare two replicas"
        self.assertEqual(check("history", text), [])

    def test_no_premature_promotion(self):
        for claim in (
            "R12 已正式发布",
            "R12 has been released",
            "R11.1 推理引擎",
            "推理稳定版为 R11.1",
            "R10 is stable for inference",
        ):
            with self.subTest(claim=claim):
                self.assertTrue(check("current", claim))

    def test_rejects_placeholders_without_echoing_lines(self):
        issues = check("current", "Heading\nG-XXXXXXXXXX do-not-echo")
        self.assertEqual(issues, ["current:2: placeholder analytics ID"])

    def reject_edits(self, path, edits):
        source = (ROOT / path).read_text(encoding="utf-8")
        for before, after in edits:
            with self.subTest(path=path, before=before):
                changed = source.replace(before, after)
                self.assertNotEqual(source, changed)
                self.assertTrue(check(path, changed))

    def test_rejects_moved_docs_and_spurious_release_lookup(self):
        for endpoint in (
            "https://github.com/DeepLinkNext/DLRL/blob/main/RUNS.md",
            "https://github.com/DeepLinkNext/DLRL/blob/main/BW1000.md",
            "https://api.github.com/repos/DeepLinkNext/deeplinknext.github.io/releases/latest",
        ):
            with self.subTest(endpoint=endpoint):
                self.assertTrue(check("current", endpoint))

    def test_guide_and_installation_agree(self):
        self.reject_edits(
            guard["INSTALL"],
            [
                ("--engine-version " + guard["ENGINE"], "--engine-version latest"),
                ("engine/versions/" + guard["ENGINE"], "engine/versions/2026.11.19.9"),
                (
                    guard["TOOLKIT"],
                    "https://github.com/DeepLinkNext/DLEngine/releases/latest",
                ),
                ("sha256sum -c", "cat"),
                (
                    "tools/r11_1.py c24 r11-c24-screen-v1.json",
                    "tools/r11_1.py c24 other.json",
                ),
            ],
        )

    def test_reports_stay_pinned_to_the_right_comparisons(self):
        self.reject_edits(
            guard["INSTALL"],
            [
                ("?release=r11#results", "?release=r8#results"),
                ("reports/controller-r11-", "reports/controller-r8-"),
                ("reports/r11-isolated-", "reports/r11-35b-"),
                ("reports/r11-35b-", "reports/r11-isolated-"),
            ],
        )
