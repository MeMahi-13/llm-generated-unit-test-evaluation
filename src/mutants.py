"""Two mutants per subject.

M1 weakens the first behavioral check (relational or constant change).
M2 removes the second stated requirement.
Operators are fixed in advance; they are not chosen after looking at test results.
"""
from src import subjects as S


def clamp_m1(n, lo, hi):
    # ROR: do not swap inverted bounds
    if n < lo:
        return lo
    if n > hi:
        return hi
    return n


def clamp_m2(n, lo, hi):
    # delete upper clamp
    if lo > hi:
        lo, hi = hi, lo
    if n < lo:
        return lo
    return n


def safe_div_m1(a, b):
    # CRP: zero-check uses 1 instead of 0
    if b == 1:
        raise ZeroDivisionError("division by zero")
    return a / b


def safe_div_m2(a, b):
    # AOR: true division replaced by floor division
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a // b


def grade_m1(score):
    # ROR: lower bound becomes exclusive of 0
    if score <= 0 or score > 100:
        raise ValueError("score out of range")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def grade_m2(score):
    # ROR on the A threshold: 90 is no longer an A
    if score < 0 or score > 100:
        raise ValueError("score out of range")
    if score > 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def is_palindrome_m1(s):
    # delete case folding
    cleaned = "".join(ch for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome_m2(s):
    # delete non-alphanumeric filter
    cleaned = s.lower()
    return cleaned == cleaned[::-1]


def normalize_ws_m1(s):
    # split on a single space only, so tabs and newlines survive
    return " ".join(s.split(" "))


def normalize_ws_m2(s):
    # strip only; internal runs remain
    return s.strip()


def unique_sorted_m1(xs):
    # delete uniqueness
    return sorted(xs)


def unique_sorted_m2(xs):
    # sort descending
    return sorted(set(xs), reverse=True)


def second_largest_m1(xs):
    # delete uniqueness before ranking
    ordered = sorted(xs, reverse=True)
    if len(ordered) < 2:
        return None
    return ordered[1]


def second_largest_m2(xs):
    # return the largest instead of the second largest
    uniq = sorted(set(xs), reverse=True)
    if len(uniq) < 1:
        return None
    return uniq[0]


def discount_price_m1(price, pct, vip=False):
    # delete the 0..50 clamp
    if price < 0:
        raise ValueError("price")
    off = float(pct) + (5.0 if vip else 0.0)
    off = min(off, 90.0)
    return round(price * (1.0 - off / 100.0), 2)


def discount_price_m2(price, pct, vip=False):
    # delete the VIP bonus
    if price < 0:
        raise ValueError("price")
    pct = max(0.0, min(float(pct), 50.0))
    off = min(pct, 90.0)
    return round(price * (1.0 - off / 100.0), 2)


def count_vowels_m1(s):
    # delete case folding
    return sum(1 for ch in s if ch in "aeiou")


def count_vowels_m2(s):
    # y incorrectly treated as a vowel
    return sum(1 for ch in s.lower() if ch in "aeiouy")


def in_range_count_m1(xs, lo, hi):
    # exclude both endpoints
    return sum(1 for x in xs if lo < x < hi)


def in_range_count_m2(xs, lo, hi):
    # exclude the upper endpoint
    return sum(1 for x in xs if lo <= x < hi)


MUTANTS = {
    "clamp": [("m1_no_bound_swap", clamp_m1), ("m2_no_upper_clamp", clamp_m2)],
    "safe_div": [("m1_zero_check_is_one", safe_div_m1), ("m2_floor_div", safe_div_m2)],
    "grade": [("m1_zero_invalid", grade_m1), ("m2_ninety_not_a", grade_m2)],
    "is_palindrome": [("m1_case_sensitive", is_palindrome_m1), ("m2_keep_punctuation", is_palindrome_m2)],
    "normalize_ws": [("m1_split_space_only", normalize_ws_m1), ("m2_strip_only", normalize_ws_m2)],
    "unique_sorted": [("m1_keep_duplicates", unique_sorted_m1), ("m2_descending", unique_sorted_m2)],
    "second_largest": [("m1_no_unique", second_largest_m1), ("m2_returns_largest", second_largest_m2)],
    "discount_price": [("m1_pct_not_clamped", discount_price_m1), ("m2_no_vip", discount_price_m2)],
    "count_vowels": [("m1_case_sensitive", count_vowels_m1), ("m2_y_is_vowel", count_vowels_m2)],
    "in_range_count": [("m1_exclude_ends", in_range_count_m1), ("m2_exclude_hi", in_range_count_m2)],
}

# Inputs used only to drop equivalent mutants. Not a test suite and not scored.
POOLS = {
    "clamp": [(5, 0, 10), (-1, 0, 10), (11, 0, 10), (0, 0, 10), (10, 0, 10), (5, 10, 0), (10, 10, 0)],
    "safe_div": [(10, 2), (1, 1), (6, 4), (0, 5), (7, 2)],
    "grade": [0, 59, 60, 70, 80, 89, 90, 100, 101, -1],
    "is_palindrome": ["racecar", "RaceCar", "A man, a plan, a canal: Panama", "hello", "a", ""],
    "normalize_ws": ["a  b", "  hi  ", "a\tb", "a\n\nb", "a b", ""],
    "unique_sorted": [[3, 1, 3], [1, 2], [], [2, 2, 2], [5, 1, 4]],
    "second_largest": [[1, 3, 2], [5, 5, 1], [4], [], [9, 8, 9, 1]],
    "discount_price": [(100, 10, False), (100, 10, True), (100, 80, False), (50, 0, True), (0, 10, False)],
    "count_vowels": ["aeiou", "AeIoU", "xyz", "y", "rhythm", "", "HELLO"],
    "in_range_count": [([1, 5, 10], 1, 10), ([1, 5, 10], 1, 9), ([], 0, 1), ([0, 2, 4], 1, 3)],
}
