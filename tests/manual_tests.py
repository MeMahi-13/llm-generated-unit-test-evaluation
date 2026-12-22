"""Researcher-written tests. Checklist per function: one typical case,
one boundary, one invalid or empty case. Written from the docstrings.
"""
from src import subjects as S


def test_clamp_typical():
    assert S.clamp(5, 0, 10) == 5


def test_clamp_low_boundary():
    assert S.clamp(0, 0, 10) == 0


def test_clamp_below():
    assert S.clamp(-1, 0, 10) == 0


def test_safe_div_typical():
    assert S.safe_div(10, 2) == 5


def test_safe_div_zero():
    try:
        S.safe_div(1, 0)
        raise AssertionError("expected ZeroDivisionError")
    except ZeroDivisionError:
        pass


def test_safe_div_identity():
    assert S.safe_div(1, 1) == 1


def test_grade_typical():
    assert S.grade(85) == "B"


def test_grade_boundary_zero():
    assert S.grade(0) == "F"


def test_grade_invalid():
    try:
        S.grade(-1)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_is_palindrome_typical():
    assert S.is_palindrome("racecar") is True


def test_is_palindrome_case():
    assert S.is_palindrome("RaceCar") is True


def test_is_palindrome_no():
    assert S.is_palindrome("hello") is False


def test_normalize_ws_typical():
    assert S.normalize_ws("a  b") == "a b"


def test_normalize_ws_strip():
    assert S.normalize_ws("  hi  ") == "hi"


def test_normalize_ws_empty():
    assert S.normalize_ws("") == ""


def test_unique_sorted_typical():
    assert S.unique_sorted([3, 1, 2]) == [1, 2, 3]


def test_unique_sorted_dups():
    assert S.unique_sorted([3, 1, 3]) == [1, 3]


def test_unique_sorted_empty():
    assert S.unique_sorted([]) == []


def test_second_largest_typical():
    assert S.second_largest([1, 3, 2]) == 2


def test_second_largest_short():
    assert S.second_largest([4]) is None


def test_second_largest_empty():
    assert S.second_largest([]) is None


def test_discount_typical():
    assert S.discount_price(100, 10, False) == 90.0


def test_discount_zero_pct():
    assert S.discount_price(50, 0, False) == 50.0


def test_discount_negative_price():
    try:
        S.discount_price(-1, 10, False)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_count_vowels_typical():
    assert S.count_vowels("hello") == 2


def test_count_vowels_case():
    assert S.count_vowels("Ae") == 2


def test_count_vowels_empty():
    assert S.count_vowels("") == 0


def test_in_range_typical():
    assert S.in_range_count([1, 5, 10], 1, 10) == 3


def test_in_range_none():
    assert S.in_range_count([1, 2], 5, 9) == 0


def test_in_range_empty():
    assert S.in_range_count([], 0, 1) == 0


MANUAL = {
    "clamp": [test_clamp_typical, test_clamp_low_boundary, test_clamp_below],
    "safe_div": [test_safe_div_typical, test_safe_div_zero, test_safe_div_identity],
    "grade": [test_grade_typical, test_grade_boundary_zero, test_grade_invalid],
    "is_palindrome": [test_is_palindrome_typical, test_is_palindrome_case, test_is_palindrome_no],
    "normalize_ws": [test_normalize_ws_typical, test_normalize_ws_strip, test_normalize_ws_empty],
    "unique_sorted": [test_unique_sorted_typical, test_unique_sorted_dups, test_unique_sorted_empty],
    "second_largest": [test_second_largest_typical, test_second_largest_short, test_second_largest_empty],
    "discount_price": [test_discount_typical, test_discount_zero_pct, test_discount_negative_price],
    "count_vowels": [test_count_vowels_typical, test_count_vowels_case, test_count_vowels_empty],
    "in_range_count": [test_in_range_typical, test_in_range_none, test_in_range_empty],
}
