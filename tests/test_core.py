
import unittest

from quiz_engine import get_quiz, calculate_result
from progression import calculate_level, calculate_progress, add_xp
from lessons import get_lessons, get_lesson, get_all_lessons
from translations import get_translation
from certificates import (
    generate_certificate_id,
    create_certificate_data,
    validate_certificate
)


class TestCyberLab(unittest.TestCase):

    def test_quiz_result(self):
        questions = get_quiz("linux")
        answers = [0, 1, 0, 1, 0]
        result = calculate_result(questions, answers)

        self.assertEqual(result["percentage"], 100)
        self.assertTrue(result["passed"])

    def test_progression_level(self):
        self.assertEqual(calculate_level(150), 2)
        self.assertEqual(calculate_progress(150), 50)

    def test_add_xp(self):
        result = add_xp(50, "lesson")
        self.assertEqual(result["total_xp"], 100)
        self.assertEqual(result["level"], 2)

    def test_lessons_exist(self):
        self.assertTrue(get_lessons("linux"))

    def test_get_lesson(self):
        lesson = get_lesson("linux", "linux_01")
        self.assertIsNotNone(lesson)

    def test_all_lessons(self):
        self.assertTrue(get_all_lessons())

    def test_translations(self):
        self.assertIsInstance(get_translation("ar"), dict)

    def test_certificate_id(self):
        certificate_id = generate_certificate_id()
        self.assertTrue(certificate_id)

    def test_certificate_validation(self):
        certificate_id = generate_certificate_id()

        certificate = create_certificate_data(
            "Student",
            "Linux Fundamentals",
            certificate_id
        )

        self.assertTrue(validate_certificate(certificate))


if __name__ == "__main__":
    unittest.main()
