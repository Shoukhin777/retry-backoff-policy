# Created and owned by Shoukhin.
import unittest
from tool import delay

class Tests(unittest.TestCase):
    def test_exponential(self):
        self.assertEqual([delay(i,1,5)["delay_seconds"] for i in range(1,6)],[1,2,4,5,5])
    def test_huge_attempt(self):
        self.assertEqual(delay(10**100,1,60)["delay_seconds"],60)
    def test_full_jitter(self):
        self.assertEqual(delay(3,1,10,"full",.25)["delay_seconds"],1)
    def test_equal_jitter(self):
        self.assertEqual(delay(3,1,10,"equal",.5)["delay_seconds"],3)
    def test_retry_after(self):
        r=delay(2,1,10,retry_after=20)
        self.assertEqual(r["delay_seconds"],20)
        self.assertTrue(r["retry_after_exceeds_cap"])
    def test_small_numbers(self):
        self.assertEqual(delay(2,1e-300,1e300)["delay_seconds"],2e-300)
    def test_invalid(self):
        for args in [(0,1,2),(True,1,2),(1,0,2),(1,2,1),(1,float("inf"),2),(1,1,2,"unknown"),(1,1,2,"full",1.1)]:
            with self.subTest(args=args), self.assertRaises(ValueError): delay(*args)
