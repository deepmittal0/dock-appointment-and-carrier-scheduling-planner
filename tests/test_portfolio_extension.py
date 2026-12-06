import unittest
from dock_scheduler import Booking, overlap, reschedule
class TestDock(unittest.TestCase):
    def test_overlap(self): self.assertEqual(overlap(Booking("A","D",0,60),Booking("B","D",40,80)),20)
    def test_touch(self): self.assertEqual(overlap(Booking("A","D",0,60),Booking("B","D",60,80)),0)
    def test_other_dock(self): self.assertEqual(overlap(Booking("A","D",0,60),Booking("B","E",0,60)),0)
    def test_empty(self): self.assertEqual(reschedule([]),[])
    def test_shift(self): self.assertEqual(reschedule([Booking("A","D",0,60),Booking("B","D",40,80)])[1].start,60)
    def test_invalid(self):
        with self.assertRaises(ValueError): Booking("A","D",60,60)
