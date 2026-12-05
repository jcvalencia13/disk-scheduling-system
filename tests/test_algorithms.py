import unittest
from disk_algorithms import fcfs, sstf, scan, validate_input

class DiskSchedulingTests(unittest.TestCase):
    def test_fcfs_sample(self):
        self.assertEqual(fcfs(53, [98,183,37,122,14,124,65,67])["total_movement"], 640)
    def test_sstf_sample(self):
        self.assertEqual(sstf(53, [98,183,37,122,14,124,65,67])["total_movement"], 236)
    def test_scan_right_sample(self):
        self.assertEqual(scan(53, [98,183,37,122,14,124,65,67], 0, 199, "right")["total_movement"], 354)
    def test_invalid_cylinder(self):
        with self.assertRaises(ValueError):
            validate_input(50, [205], 0, 199, "right")

if __name__ == "__main__":
    unittest.main()
