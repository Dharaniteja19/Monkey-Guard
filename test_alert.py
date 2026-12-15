import unittest
from unittest.mock import Mock
from Final_detect import Alert, target_ids


class LabelTests(unittest.TestCase):
    def test_bundled_model(self):
        names = {0: "monkey 2 - v2 2024-05-12 1-49am"}
        self.assertEqual(target_ids(names, "monkey"), [0])
        self.assertEqual(target_ids(names, "person"), [])

    def test_exact_match_first(self):
        names = ["monkey 2 - v2 2024-05-12 1-49am", "Monkey"]
        self.assertEqual(target_ids(names, " MONKEY "), [1])
        self.assertEqual(target_ids(["person", "monkeypox"], "monkey"), [])
        self.assertEqual(target_ids(["person"], "person"), [0])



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
