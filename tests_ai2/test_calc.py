"""pytest suite for calc.py, written from the documented specification only."""
import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (30, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid_and_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ------------------------------------------------------------------------ gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([95, 85, 75, 65, 30], 2.0),  # (4+3+2+1+0)/5
        ([90, 89.99], 3.5),           # A and B at the 90 boundary
        ([100, 0], 2.0),              # A and F
    ],
)
def test_gpa_average_of_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


# ---------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 20, 100),
        (3.8, 15, 100),   # both lower bounds of the 100 tier
        (3.79, 15, 70),   # gpa just below 3.8
        (3.8, 14, 70),    # credits just below 15
        (3.4, 12, 70),    # both lower bounds of the 70 tier
        (3.39, 12, 50),   # gpa just below 3.4
        (3.4, 11, 50),    # credits just below 12
        (3.0, 0, 50),     # lower bound of the 50 tier
        (2.99, 20, 0),    # just below 3.0
        (0, 0, 0),        # lowest valid input
    ],
)
def test_scholarship_tiers_without_violation(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


def test_scholarship_violation_gives_zero_even_for_top_student():
    assert scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 12),  # gpa below 0
        (4.01, 12),   # gpa above 4
        (3.5, -1),    # negative credits
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ---------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((7, 33, 8, 9, 21), 78),
        ((10, 40, 10, 10, 30), 100),
    ],
)
def test_total_score_valid_sums(args, expected):
    result = total_score(*args)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),   # attendance max
        ((0, 40, 0, 0, 0), 40),   # lab max
        ((0, 0, 10, 0, 0), 10),   # quiz1 max
        ((0, 0, 0, 10, 0), 10),   # quiz2 max
        ((0, 0, 0, 0, 30), 30),   # exam max
    ],
)
def test_total_score_each_component_accepts_its_maximum(args, expected):
    assert total_score(*args) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),   # attendance below 0
        (11, 0, 0, 0, 0),   # attendance above 10
        (0, -1, 0, 0, 0),   # lab below 0
        (0, 0, -1, 0, 0),   # quiz1 below 0
        (0, 0, 11, 0, 0),   # quiz1 above 10
        (0, 0, 0, -1, 0),   # quiz2 below 0
        (0, 0, 0, 11, 0),   # quiz2 above 10
        (0, 0, 0, 0, -1),   # exam below 0
        (0, 0, 0, 0, 31),   # exam above 30
    ],
)
def test_total_score_out_of_range_component_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


def test_total_score_lab_above_40_raises_EXPECTED_FAIL_SEEDED_BUG():
    """EXPECTED TO FAIL against the current calc.py (seeded bug).

    The specification says lab is 0-40, so 41 must raise ValueError.
    The implementation wrongly accepts lab values above 40.
    The expectation is intentionally NOT adjusted to match the faulty code.
    """
    with pytest.raises(ValueError):
        total_score(0, 41, 0, 0, 0)
