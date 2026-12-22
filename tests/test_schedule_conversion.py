import unittest

from c_settings_adapter import settings

settings.no_logger_file = True

import utils


class ScheduleConversionTests(unittest.TestCase):
    def test_readback_payloads_round_trip(self):
        samples = (
            (bytes.fromhex("28b8ffffffffffff"), "05:00-23:00,na-na,na-na,na-na"),
            (bytes.fromhex("20a0ffffffffffff"), "04:00-20:00,na-na,na-na,na-na"),
        )
        for raw, text in samples:
            with self.subTest(text=text):
                self.assertEqual(utils.schedvdens2str(raw), text)
                self.assertEqual(utils.schedvdens2bytes(text, len(raw)), raw)

    def test_partial_schedule_is_padded_with_na(self):
        encoded = utils.schedvdens2bytes("7:00-9:00", 8)
        self.assertEqual(encoded, bytes.fromhex("3848ffffffffffff"))
        self.assertEqual(
            utils.schedvdens2str(encoded),
            "07:00-09:00,na-na,na-na,na-na",
        )

    def test_empty_schedule_clears_periods(self):
        self.assertEqual(utils.schedvdens2bytes("", 8), b"\xff" * 8)

    def test_invalid_schedule_is_rejected(self):
        invalid_values = (
            "25:00-26:00",
            "05:05-06:00",
            "05:00",
            "05:00-06:00,na-na,na-na,na-na,na-na",
        )
        for value in invalid_values:
            with self.subTest(value=value):
                self.assertIsNone(utils.schedvdens2bytes(value, 8))


if __name__ == "__main__":
    unittest.main()
