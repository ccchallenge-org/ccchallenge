"""Backward-compatible citation-key suffix allocation.

The first paper uses the base key, followed by b through z, then aa, ab,
and so on. Existing keys are never renamed by this allocator.
"""
from itertools import count, product
from string import ascii_lowercase


def citation_suffix(base: str, key: str) -> str | None:
    """Return the recognized suffix, or None for a different key family."""
    if not key.startswith(base):
        return None
    suffix = key[len(base):]
    if suffix == "" or all(c in ascii_lowercase for c in suffix):
        return suffix
    return None


def next_citation_key(base: str, suffixes: set[str]) -> str | None:
    """Suggest the first unused key when a conflict exists."""
    if not suffixes:
        return None
    if "" not in suffixes:
        return base
    for suffix in ascii_lowercase[1:]:
        if suffix not in suffixes:
            return base + suffix
    for length in count(2):
        for letters in product(ascii_lowercase, repeat=length):
            suffix = "".join(letters)
            if suffix not in suffixes:
                return base + suffix
