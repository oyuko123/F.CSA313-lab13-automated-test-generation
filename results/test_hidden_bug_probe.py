import pytest
from hypothesis import given, strategies as st

from calc import total_score


@given(lab=st.integers(min_value=41, max_value=50))
def test_lab_above_specified_maximum_must_raise_value_error(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)
