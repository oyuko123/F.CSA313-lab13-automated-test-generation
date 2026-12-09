#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_3 = calc_.letter_grade(score=80)
    assert var_3 == "B"


def test_1():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_40 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_40 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-636.43)


def test_2():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    var_0 = calc_.scholarship(
        gpa_val=True,
        credits=2408.82,
        has_violation=b"\xf8\xe0\r\xb4\x98\x01\xd9:\xf7\xd6$:",
    )
    assert var_0 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"J\x9f\xee6Jj@\x15\x02\xe6)M\xdd\x8cG\x83I\x81")


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(att=-4520.59, lab=bool, quiz1=str, quiz2=2408.82, exam=list)


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=2408.82, credits=set(), has_violation=lambda *args, **kwargs: []
        )


def test_8():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_9():
    var_4 = set
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-139, quiz1=var_4, quiz2=var_4, exam=var_4)


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2455.77, credits=None, has_violation=b"3Pr\x8d")


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2675.31,
            lab=2544,
            quiz1=1088.53,
            quiz2=b"\xff\xd5\x802\xc8\x0e\xe0\xd8\\i\xdf\xc3\xb7\x92",
            exam=None,
        )


def test_12():
    var_0 = calc_.scholarship(
        gpa_val=True,
        credits=2408.82,
        has_violation=b"\xf8\xe0\r\xb4\x98\x01\xd9:\xf7\xd6$:",
    )
    assert var_0 == 0
    var_48 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=-2194.06, exam=var_48
        )


def test_13():
    var_50 = calc_.scholarship(gpa_val=False, credits=False, has_violation=[-1471])
    assert var_50 == 0
    var_54 = calc_.scholarship(gpa_val=var_50, credits=var_50, has_violation=[])
    assert var_54 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'\x08b"8%^\xf5\xc93d?')


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"D\x91\x82?\x07\x8e")


def test_16():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-677, has_violation="")


def test_17():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_40 = b"\xe5=_"
    var_47 = lambda *args, **kwargs: 178
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=506, quiz1=var_40, quiz2=[], exam=var_47)


def test_18():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_40 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_40 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_40, lab=var_0, quiz1=var_0, quiz2=676, exam=var_40)


def test_19():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_0, quiz1=-1974, quiz2=b"c?\xc1\x94", exam=var_0
        )


def test_20():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=742.34,
            quiz2=var_0,
            exam=lambda *args, **kwargs: False,
        )


def test_21():
    var_0 = calc_.gpa(scores=b"\x14")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_40 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_40 == 0
    var_46 = calc_.total_score(
        att=var_0, lab=True, quiz1=var_40, quiz2=var_0, exam=var_0
    )
    assert var_46 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_46, quiz1=var_40, quiz2=var_46, exam=-1627)


def test_22():
    var_0 = True
    var_59 = 180
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_59)


def test_23():
    var_0 = 3
    var_73 = {}
    var_74 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_73)
    assert var_74 == 50
