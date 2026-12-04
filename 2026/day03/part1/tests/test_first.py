from pathlib import Path
import pytest
import first

CASES = sorted((Path(__file__).parent / "cases").glob("*.in"))

solve = getattr(first, "solve", None)
pytestmark = pytest.mark.skipif(solve is None, reason="first.solve() pas encore écrit")


@pytest.mark.parametrize("case", CASES, ids=lambda p: p.stem)
def test_solve_fichiers(case):
    lines = case.read_text().splitlines()
    expected = int(case.with_suffix(".out").read_text().strip())
    assert solve(lines) == expected
