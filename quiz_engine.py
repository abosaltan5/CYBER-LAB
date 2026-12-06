import random
from quizzes import QUIZZES


def get_quiz(quiz_key, count=None):
    quiz = QUIZZES.get(quiz_key)

    if not quiz:
        return None

    questions = quiz.get("questions", [])

    if count is None:
        return questions.copy()

    count = max(1, min(count, len(questions)))

    return random.sample(questions, count)


def check_answer(question, selected_answer):
    if not isinstance(selected_answer, int):
        return False

    return selected_answer == question.get("answer")


def calculate_result(questions, answers):
    total = len(questions)
    correct = 0
    results = []

    for index, question in enumerate(questions):
        selected = answers[index] if index < len(answers) else -1
        is_correct = check_answer(question, selected)

        if is_correct:
            correct += 1

        results.append({
            "question": question.get("question_ar", ""),
            "correct": is_correct,
            "correct_answer": question.get("answer")
        })

    percentage = round((correct / total) * 100) if total else 0

    return {
        "total": total,
        "correct": correct,
        "incorrect": total - correct,
        "percentage": percentage,
        "passed": percentage >= 70,
        "details": results
    }
