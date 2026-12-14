
import unittest

from modules.page_replacement import (
    fifo,
    lru,
    optimal,
    clock
)


class TestPageReplacement(unittest.TestCase):

    def setUp(self):
        # This reference string will be used in our tests.
        self.pages = [1, 2, 3, 1, 2, 4]
        self.frames = 3

    def test_fifo(self):
        result = fifo(self.pages, self.frames)

        self.assertEqual(result["total_hits"], 2)
        self.assertEqual(result["total_faults"], 4)
        self.assertEqual(result["fault_rate"], 4 / 6)

    def test_lru(self):
        result = lru(self.pages, self.frames)

        self.assertEqual(result["total_hits"], 2)
        self.assertEqual(result["total_faults"], 4)
        self.assertEqual(result["fault_rate"], 4 / 6)

    def test_optimal(self):
        result = optimal(self.pages, self.frames)

        self.assertEqual(result["total_hits"], 2)
        self.assertEqual(result["total_faults"], 4)
        self.assertEqual(result["fault_rate"], 4 / 6)

    def test_clock(self):
        result = clock(self.pages, self.frames)

        self.assertEqual(result["total_hits"], 2)
        self.assertEqual(result["total_faults"], 4)
        self.assertEqual(result["fault_rate"], 4 / 6)

    def test_invalid_frame_count(self):
        with self.assertRaises(ValueError):
            fifo(self.pages, 0)

    def test_empty_reference_string(self):
        result = fifo([], self.frames)

        self.assertEqual(result["total_hits"], 0)
        self.assertEqual(result["total_faults"], 0)
        self.assertEqual(result["fault_rate"], 0)


if __name__ == "__main__":
    unittest.main()
