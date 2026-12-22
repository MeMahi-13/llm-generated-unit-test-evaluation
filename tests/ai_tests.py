"""LLM arm for this pilot.

Generated in this session from subjects.py docstrings and source only,
using the frozen prompt in PROMPT.txt. This is not a ChatGPT or Gemini
transcript. Replace this file with those outputs and re-run before
treating the numbers as the paper result.

Prompt rules that were followed: typical case, each boundary named in
the docstring, an empty or invalid case, and one extra smoke check.
"""
from src import subjects as S


def test_ai_clamp_typical():
    assert S.clamp(5, 0, 10) == 5


def test_ai_clamp_ends():
    assert S.clamp(0, 0, 10) == 0
    assert S.clamp(10, 0, 10) == 10


def test_ai_clamp_outside():
    assert S.clamp(-5, 0, 10) == 0
    assert S.clamp(15, 0, 10) == 10


def test_ai_clamp_swapped_bounds():
    assert S.clamp(5, 10, 0) == 5


def test_ai_clamp_smoke():
    assert S.clamp(1, 0, 2) is not None


def test_ai_safe_div_typical():
    assert S.safe_div(10, 2) == 5.0


def test_ai_safe_div_fraction():
    assert S.safe_div(6, 4) == 1.5


def test_ai_safe_div_zero():
    try:
        S.safe_div(1, 0)
        raise AssertionError("expected ZeroDivisionError")
    except ZeroDivisionError:
        pass


def test_ai_safe_div_smoke():
    assert isinstance(S.safe_div(8, 2), float)


def test_ai_grade_bands():
    assert S.grade(90) == "A"
    assert S.grade(80) == "B"
    assert S.grade(70) == "C"
    assert S.grade(60) == "D"
    assert S.grade(59) == "F"


def test_ai_grade_ends():
    assert S.grade(0) == "F"
    assert S.grade(100) == "A"


def test_ai_grade_invalid():
    try:
        S.grade(101)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_ai_grade_smoke():
    assert isinstance(S.grade(85), str)


def test_ai_palindrome_simple():
    assert S.is_palindrome("racecar") is True


def test_ai_palindrome_case():
    assert S.is_palindrome("RaceCar") is True


def test_ai_palindrome_punct():
    assert S.is_palindrome("A man, a plan, a canal: Panama") is True


def test_ai_palindrome_no():
    assert S.is_palindrome("hello") is False


def test_ai_palindrome_smoke():
    assert S.is_palindrome("a") is not None


def test_ai_norm_collapse():
    assert S.normalize_ws("a  b") == "a b"


def test_ai_norm_strip():
    assert S.normalize_ws("  hi  ") == "hi"


def test_ai_norm_tab():
    assert S.normalize_ws("a" + chr(9) + "b") == "a b"


def test_ai_norm_newline():
    assert S.normalize_ws("a" + chr(10) + chr(10) + "b") == "a b"


def test_ai_norm_smoke():
    assert isinstance(S.normalize_ws("a b"), str)


def test_ai_unique_typical():
    assert S.unique_sorted([3, 1, 3]) == [1, 3]


def test_ai_unique_sorted_already():
    assert S.unique_sorted([1, 2, 2]) == [1, 2]


def test_ai_unique_empty():
    assert S.unique_sorted([]) == []


def test_ai_unique_smoke():
    assert isinstance(S.unique_sorted([2, 1]), list)


def test_ai_second_typical():
    assert S.second_largest([1, 3, 2]) == 2


def test_ai_second_dups():
    assert S.second_largest([5, 5, 1]) == 1


def test_ai_second_short():
    assert S.second_largest([4]) is None


def test_ai_second_smoke():
    assert S.second_largest([9, 8, 7]) is not None


def test_ai_discount_typical():
    assert S.discount_price(100, 10, False) == 90.0


def test_ai_discount_vip():
    assert S.discount_price(100, 10, True) == 85.0


def test_ai_discount_pct_cap():
    assert S.discount_price(100, 80, False) == 50.0


def test_ai_discount_negative():
    try:
        S.discount_price(-1, 10)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_ai_discount_smoke():
    assert S.discount_price(10, 0, False) >= 0


def test_ai_vowels_lower():
    assert S.count_vowels("hello") == 2


def test_ai_vowels_case():
    assert S.count_vowels("AeIoU") == 5


def test_ai_vowels_y():
    assert S.count_vowels("rhythm") == 0


def test_ai_vowels_empty():
    assert S.count_vowels("") == 0


def test_ai_vowels_smoke():
    assert S.count_vowels("xyz") >= 0


def test_ai_range_inclusive():
    assert S.in_range_count([1, 5, 10], 1, 10) == 3


def test_ai_range_exclude_outside():
    assert S.in_range_count([0, 2, 4], 1, 3) == 1


def test_ai_range_empty():
    assert S.in_range_count([], 0, 1) == 0


def test_ai_range_smoke():
    assert S.in_range_count([1], 0, 5) is not None


AI = {
    "clamp": [test_ai_clamp_typical, test_ai_clamp_ends, test_ai_clamp_outside, test_ai_clamp_swapped_bounds, test_ai_clamp_smoke],
    "safe_div": [test_ai_safe_div_typical, test_ai_safe_div_fraction, test_ai_safe_div_zero, test_ai_safe_div_smoke],
    "grade": [test_ai_grade_bands, test_ai_grade_ends, test_ai_grade_invalid, test_ai_grade_smoke],
    "is_palindrome": [test_ai_palindrome_simple, test_ai_palindrome_case, test_ai_palindrome_punct, test_ai_palindrome_no, test_ai_palindrome_smoke],
    "normalize_ws": [test_ai_norm_collapse, test_ai_norm_strip, test_ai_norm_tab, test_ai_norm_newline, test_ai_norm_smoke],
    "unique_sorted": [test_ai_unique_typical, test_ai_unique_sorted_already, test_ai_unique_empty, test_ai_unique_smoke],
    "second_largest": [test_ai_second_typical, test_ai_second_dups, test_ai_second_short, test_ai_second_smoke],
    "discount_price": [test_ai_discount_typical, test_ai_discount_vip, test_ai_discount_pct_cap, test_ai_discount_negative, test_ai_discount_smoke],
    "count_vowels": [test_ai_vowels_lower, test_ai_vowels_case, test_ai_vowels_y, test_ai_vowels_empty, test_ai_vowels_smoke],
    "in_range_count": [test_ai_range_inclusive, test_ai_range_exclude_outside, test_ai_range_empty, test_ai_range_smoke],
}
