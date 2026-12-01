"""Focused tests for the starter Thai conversation rules."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from bot.modules import thai


class ThaiConversationTests(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("สวัสดี", thai.respond("สวัสดีครับ", {}))

    def test_common_unspaced_greeting(self):
        self.assertIn("สวัสดี", thai.respond("หวัดดี", {}))

    def test_name_question(self):
        self.assertIn("PyBot", thai.respond("คุณชื่ออะไร", {}))

    def test_thanks(self):
        self.assertIn("ยินดี", thai.respond("ขอบคุณมากนะ", {}))

    def test_farewell(self):
        self.assertIn("คุยกันใหม่", thai.respond("ลาก่อนนะ", {}))

    def test_unknown_thai_is_not_claimed(self):
        self.assertIsNone(thai.respond("วันนี้อากาศเป็นอย่างไร", {}))

    def test_empty_input(self):
        self.assertIsNone(thai.respond("", {}))


if __name__ == "__main__":
    unittest.main()
