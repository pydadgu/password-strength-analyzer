
import unittest
from analyzer import analyze_password


class TestPasswordAnalyzer(unittest.TestCase):

    def test_empty_password(self):
        score, strength, _ = analyze_password("")
        self.assertEqual(score, 0)
        self.assertEqual(strength, "WEAK")

    def test_common_password(self):
        score, strength, _ = analyze_password("123456")
        self.assertEqual(strength, "WEAK")

    def test_predictable_password(self):
        score, strength, _ = analyze_password(
            "CyberSecurity2026"
        )
        self.assertEqual(strength, "WEAK")

    def test_repeated_pattern(self):
        score, strength, _ = analyze_password(
            "abcabcabcabc"
        )
        self.assertLessEqual(score, 35)

    def test_reverse_sequence(self):
        score, strength, _ = analyze_password(
            "9876543210"
        )
        self.assertLessEqual(score, 45)

    def test_strong_passphrase(self):
        score, strength, _ = analyze_password(
            "forest marble comet velvet"
        )
        self.assertEqual(strength, "STRONG")

    def test_very_strong_password(self):
        score, strength, _ = analyze_password(
            "K9#mT2@vL8$xR4!p"
        )
        self.assertEqual(strength, "VERY STRONG")

    def test_score_range(self):
        score, _, _ = analyze_password("Example123!")
        self.assertTrue(0 <= score <= 100)


if __name__ == "__main__":
    unittest.main()
