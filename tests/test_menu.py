import pytest

from conference_app.menu import read_choice


def test_valid_choice():
    assert read_choice("1", 3) == 1


@pytest.mark.parametrize("text", ["", "abc", "0", "4"])
def test_invalid_choice(text):
    with pytest.raises(ValueError):
        read_choice(text, 3)
