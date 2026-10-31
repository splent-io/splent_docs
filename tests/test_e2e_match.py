"""The e2e matcher ignores values that legitimately differ between runs."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "e2e"))

import match  # noqa: E402


def test_python_patch_level_is_volatile():
    docs = match.normalise("  Python         3.13.16")
    run = match.normalise("  Python         3.13.15")
    assert docs == run == "Python 3.13.<patch>"


def test_other_versions_keep_their_patch_level():
    assert match.normalise("  CLI            1.26.1") == "CLI 1.26.1"
    assert match.normalise("Framework 1.15.2 ✔ compatible") == "Framework 1.15.2 ✔ compatible"


def test_version_block_matches_across_patch_levels():
    expected = "  Python         3.13.16\n  Product        (not selected)\n"
    output = "  Python         3.13.15\n  Product        (not selected)\n"
    assert match.check(expected, output) is None


def test_a_features_released_version_is_volatile():
    docs = match.normalise("  splent-io/splent_feature_auth@v1.19.4")
    run = match.normalise("  splent-io/splent_feature_auth@v1.27.0")
    assert docs == run == "splent-io/splent_feature_auth@v<version>"


def test_a_cloned_features_version_is_volatile():
    assert match.normalise("✓ auth v1.19.4 cloned") == match.normalise(
        "✓ auth v1.27.0 cloned"
    )

