import unittest
from unittest.mock import Mock
from Final_detect import Alert


class AlertTests(unittest.TestCase):
    def test_reset_and_early_exit(self):
        sound = Mock()
        alarm = Alert(sound)
        for t in (0, 4, 5, 6, 10):
            alarm.update(t != 5, t)
        sound.play.assert_not_called()
        alarm.update(True, 11)
        sound.play.assert_called_once_with(loops=-1, maxtime=25000)
        alarm.update(False, 14)
        sound.stop.assert_called_once()

    def test_timeout_and_rearm(self):
        sound = Mock()
        alarm = Alert(sound)
        for t in (0, 5, 29):
            alarm.update(True, t)
        sound.stop.assert_not_called()
        for t in (30, 31, 60):
            alarm.update(True, t)
        sound.stop.assert_called_once()
        self.assertEqual(sound.play.call_count, 1)
        alarm.update(False, 61)
        alarm.update(True, 62)
        alarm.update(True, 67)
        self.assertEqual(sound.play.call_count, 2)


if __name__ == "__main__":
    unittest.main()
