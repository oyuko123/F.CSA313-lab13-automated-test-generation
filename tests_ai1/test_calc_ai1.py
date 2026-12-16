import pytest

from calc import letter_grade, gpa, scholarship, total_score


# 1. Үнэлгээ тооцоолох тестүүд
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_values(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# 2. Голч дүн тооцоолох тестүүд
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([95, 85, 75, 65, 30], 2.0),
        ([90, 89.99], 3.5),
    ],
)
def test_gpa_calculation(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        gpa([])


# 3. Тэтгэлэг тооцоолох тестүүд
@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.79, 15, 70),
        (3.8, 14, 70),
        (3.4, 12, 70),
        (3.39, 12, 50),
        (3.4, 11, 50),
        (3.0, 0, 50),
        (2.99, 20, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


def test_scholarship_violation():
    assert scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.1, 12),
        (4.1, 12),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# 4. Нийт оноо тооцоолох тестүүд
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (7, 33, 8, 9, 21, 78),
    ],
)
def test_total_score_calculation(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        (5, 20, -1, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(args):
    with pytest.raises(ValueError):
        total_score(*args)


# 5. Нуугдсан алдааг илрүүлэх тусгай тест
def test_total_score_lab_41_should_raise_value_error():
    with pytest.raises(ValueError):
        total_score(0, 41, 0, 0, 0)
