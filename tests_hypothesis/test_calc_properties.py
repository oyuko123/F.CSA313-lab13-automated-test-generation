import pytest
from hypothesis import example, given, strategies as st

from calc import letter_grade, gpa, scholarship, total_score


# 1. Гаралтын олонлог: letter_grade зөвхөн зөвшөөрөгдсөн үнэлгээ буцаана.
@given(score=st.floats(
    min_value=0,
    max_value=100,
    allow_nan=False,
    allow_infinity=False
))
def test_letter_grade_returns_valid_grade(score):
    assert letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Алдааны нөхцөл: 0-100 хязгаараас гадуурх оноо ValueError үүсгэнэ.
@given(score=st.one_of(
    st.integers(max_value=-1),
    st.integers(min_value=101)
))
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# 3. Инвариант: GPA үргэлж 0-4 хооронд байна.
@given(scores=st.lists(
    st.floats(
        min_value=0,
        max_value=100,
        allow_nan=False,
        allow_infinity=False
    ),
    min_size=1,
    max_size=30
))
def test_gpa_is_between_zero_and_four(scores):
    result = gpa(scores)
    assert 0 <= result <= 4


# 4. Metamorphic property: онооны дараалал өөрчлөгдсөн ч GPA өөрчлөгдөхгүй.
@given(scores=st.lists(
    st.floats(
        min_value=0,
        max_value=100,
        allow_nan=False,
        allow_infinity=False
    ),
    min_size=1,
    max_size=30
))
def test_gpa_is_independent_of_score_order(scores):
    assert gpa(scores) == gpa(list(reversed(scores)))


# 5. Алдааны нөхцөл: хоосон жагсаалт GPA тооцоход ValueError үүсгэнэ.
def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        gpa([])


# 6. Гаралтын олонлог: тэтгэлгийн хэмжээ зөвшөөрөгдсөн утгуудын нэг байна.
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    credits=st.integers(min_value=0, max_value=100)
)
def test_scholarship_returns_valid_amount(gpa_val, credits):
    result = scholarship(gpa_val, credits, False)
    assert result in {0, 50, 70, 100}


# 7. Инвариант: сахилгын зөрчилтэй бол тэтгэлэг үргэлж 0 байна.
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    credits=st.integers(min_value=0, max_value=100)
)
def test_scholarship_is_zero_when_violation_exists(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


# 8. Monotonic property: GPA нэмэгдэхэд тэтгэлгийн хэмжээ буурахгүй.
@given(
    first=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    second=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    credits=st.integers(min_value=0, max_value=100)
)
def test_scholarship_is_monotonic_with_gpa(first, second, credits):
    lower = min(first, second)
    higher = max(first, second)

    assert scholarship(lower, credits, False) <= scholarship(
        higher, credits, False
    )


# 9. Алдааны нөхцөл: GPA болон кредитийн буруу утгыг хориглоно.
@given(
    gpa_val=st.one_of(
        st.floats(max_value=-0.01, allow_nan=False, allow_infinity=False),
        st.floats(min_value=4.01, allow_nan=False, allow_infinity=False)
    )
)
def test_scholarship_rejects_invalid_gpa(gpa_val):
    with pytest.raises(ValueError):
        scholarship(gpa_val, 15, False)


@given(credits=st.integers(max_value=-1))
def test_scholarship_rejects_negative_credits(credits):
    with pytest.raises(ValueError):
        scholarship(3.5, credits, False)


# 10. Инвариант: зөвшөөрөгдсөн оноонуудын нийлбэрийг буцаана.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30)
)
@example(att=10, lab=40, quiz1=10, quiz2=10, exam=30)
def test_total_score_equals_sum_of_components(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


# 11. Алдааны нөхцөл: нийт онооны бүрэлдэхүүн тус бүр өөрийн хязгаарт байна.
@given(att=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_invalid_attendance(att):
    if att < 0 or att > 10:
        with pytest.raises(ValueError):
            total_score(att, 20, 5, 5, 15)
    else:
        assert total_score(att, 20, 5, 5, 15) == att + 45


# 12. Лабораторийн онооны дээд хил 40 гэдгийг мөн шалгана.
@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_invalid_lab(lab):
    if lab < 0 or lab > 40:
        with pytest.raises(ValueError):
            total_score(5, lab, 5, 5, 15)
    else:
        assert total_score(5, lab, 5, 5, 15) == lab + 30


# 13. Алдааны нөхцөл: хоёр quiz-ийн хязгаарыг тус тус шалгана.
@pytest.mark.parametrize("quiz_index", [0, 1])
@given(quiz=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_invalid_quiz(quiz, quiz_index):
    quizzes = [5, 5]
    quizzes[quiz_index] = quiz

    if quiz < 0 or quiz > 10:
        with pytest.raises(ValueError):
            total_score(5, 20, *quizzes, 15)
    else:
        assert total_score(5, 20, *quizzes, 15) == sum([5, 20, *quizzes, 15])


# 14. Алдааны нөхцөл: шалгалтын онооны хязгаарыг шалгана.
@given(exam=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_invalid_exam(exam):
    if exam < 0 or exam > 30:
        with pytest.raises(ValueError):
            total_score(5, 20, 5, 5, exam)
    else:
        assert total_score(5, 20, 5, 5, exam) == exam + 35
