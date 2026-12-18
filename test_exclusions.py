import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

EXCLUSIONS = Path(__file__).with_name("sync-exclusions.txt")
MUSIC = "00. All Music Playlists Revamped LOCAL/VGM - Full"
EXCLUDED = f"{MUSIC}/Super Smash Bros Ultimate OST.mp3"
OPUS = f"{MUSIC}/Super Smash Bros. Ultimate Music OST Soundtrack.opus"
NEIGHBOR = f"{MUSIC}/Super Smash Bros Brawl OST.opus"


@unittest.skipUnless(shutil.which("rsync"), "rsync not available")
class ExclusionsTest(unittest.TestCase):
    def test_exact_file_excluded_neighbors_not(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d) / "onefive", Path(d) / "onetb"
            for rel in (EXCLUDED, OPUS, NEIGHBOR, "_TEMP/scratch.txt",
                        f"{MUSIC}/.DS_Store"):
                p = src / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("x")
            dst.mkdir()
            out = subprocess.run(
                ["rsync", "-rn", "--modify-window=2", "--out-format=%n",
                 f"--exclude-from={EXCLUSIONS}",
                 f"{src}/", f"{dst}/"],
                capture_output=True, text=True, check=True).stdout
            self.assertNotIn("Super Smash Bros Ultimate OST.mp3", out)
            self.assertIn("Super Smash Bros. Ultimate Music OST Soundtrack.opus", out)
            self.assertIn("Super Smash Bros Brawl OST.opus", out)
            self.assertNotIn("scratch.txt", out)
            self.assertNotIn(".DS_Store", out)
            # Dry-run: nothing was actually copied.
            self.assertEqual(list(dst.rglob("*")), [])


if __name__ == "__main__":
    unittest.main()
