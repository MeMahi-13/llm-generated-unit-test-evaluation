"""Ten small Python subjects. Behavior is defined by the docstrings."""


def clamp(n, lo, hi):
    """Return n limited to [lo, hi]. If lo > hi, the bounds are swapped."""
    if lo > hi:
        lo, hi = hi, lo
    if n < lo:
        return lo
    if n > hi:
        return hi
    return n


def safe_div(a, b):
    """Return a / b. Raise ZeroDivisionError if b == 0."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def grade(score):
    """Letter grade for a score in 0..100 inclusive. Raise ValueError otherwise.
    A >= 90, B >= 80, C >= 70, D >= 60, else F.
    """
    if score < 0 or score > 100:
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


def is_palindrome(s):
    """True if s is a palindrome, ignoring case and non-alphanumeric characters."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def normalize_ws(s):
    """Strip ends and collapse any internal whitespace run to a single space."""
    return " ".join(s.split())


def unique_sorted(xs):
    """Return the unique items of xs in ascending order."""
    return sorted(set(xs))


def second_largest(xs):
    """Return the second largest unique value, or None if there are fewer than two."""
    uniq = sorted(set(xs), reverse=True)
    if len(uniq) < 2:
        return None
    return uniq[1]


def discount_price(price, pct, vip=False):
    """Price after a percent discount. pct is clamped to 0..50.
    VIP adds 5 points. Total discount is capped at 90. Raise ValueError if price < 0.
    Result is rounded to 2 decimals.
    """
    if price < 0:
        raise ValueError("price")
    pct = max(0.0, min(float(pct), 50.0))
    off = pct + (5.0 if vip else 0.0)
    off = min(off, 90.0)
    return round(price * (1.0 - off / 100.0), 2)


def count_vowels(s):
    """Count a, e, i, o, u, case-insensitive. y is not a vowel."""
    return sum(1 for ch in s.lower() if ch in "aeiou")


def in_range_count(xs, lo, hi):
    """Count items x where lo <= x <= hi."""
    return sum(1 for x in xs if lo <= x <= hi)
