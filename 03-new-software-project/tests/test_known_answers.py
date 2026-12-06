"""Tests against known answers from SPEC.md [V4].

Write these with the expected values from SPEC.md *before* the code exists.
An agent may add tests here; it must never weaken them.
"""
import pytest


@pytest.mark.skip(reason="Replace with a real known-answer test from SPEC.md")
def test_known_answer():
    expected = ...  # from SPEC.md "Known answers"
    result = ...    # call your code on data/test/
    assert result == expected
