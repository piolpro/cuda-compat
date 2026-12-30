import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cuda_compat.core import assess, cuda_tag_version, parse_version

class CudaTests(unittest.TestCase):
    def test_versions(self):
        self.assertEqual(parse_version("560.35.03"), (560, 35, 3))
        self.assertEqual(cuda_tag_version("cu124"), (12, 4, 0))

    def test_old_driver_error(self):
        report = assess(driver="525.0", cuda="12.4")
        self.assertFalse(report["ok"])
        self.assertEqual(report["findings"][0]["rule"], "CC003")

    def test_cpu_torch_error(self):
        self.assertFalse(assess(torch_version="2.5.1", torch_cuda="cpu")["ok"])

    def test_version_alone_is_not_evidence_of_cpu_build(self):
        report = assess(torch_version="2.5.1")
        self.assertTrue(report["ok"])
        self.assertEqual(report["findings"][0]["rule"], "CC007")

if __name__ == "__main__":
    unittest.main()
