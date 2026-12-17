import tempfile, unittest
from pathlib import Path
from inventory import diff
class T(unittest.TestCase):
    def test_identical_and_diff(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d)/"a", Path(d)/"b"; a.mkdir(); b.mkdir()
            (a/"x.txt").write_text("hello"); (b/"x.txt").write_text("hello")
            self.assertTrue(diff(a,b,True)["identical"])
            (b/"y.txt").write_text("extra")
            r = diff(a,b); self.assertFalse(r["identical"]); self.assertEqual(r["only_b"],["y.txt"])
            (a/"x.txt").write_text("HELLO")
            self.assertEqual(diff(a,b,True)["hash_diff"],["x.txt"])
if __name__ == "__main__": unittest.main()
