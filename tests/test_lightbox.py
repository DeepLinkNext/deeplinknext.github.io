"""The gallery must work without the third-party runtime CDN."""

import hashlib
import unittest
from pathlib import Path


class LightboxTests(unittest.TestCase):
    def test_published_files_match_glightbox_331(self):
        folder = (
            Path(__file__).resolve().parents[1] / "docs/assets/vendor/glightbox-3.3.1"
        )
        expected = {
            "glightbox.min.css": "6d3f62d4d17969f9c70e9438cf671004725019e868123f2ebc295a006f8d5d2d",
            "glightbox.min.js": "c67c59cdf980793b0216c9de9c6ebf688418838822af1e50b09439e3aa289ff3",
            "LICENSE.txt": "41555b530e2e4e65cc9956cf581f69942fd29fac9400e76b136f504f49e157f4",
        }
        for name, digest in expected.items():
            self.assertEqual(
                hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest
            )
