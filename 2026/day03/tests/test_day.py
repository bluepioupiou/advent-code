from pathlib import Path
import pytest
from second import solve, square_corners

CASES = sorted((Path(__file__).parent / "cases").glob("*.in"))


@pytest.mark.parametrize("case", CASES, ids=lambda p: p.stem)
def test_solve_fichiers(case):
    lines = case.read_text().splitlines()
    expected = int(case.with_suffix(".out").read_text().strip())
    assert solve(lines) == expected


# Petits cas inline, plus lisibles qu'un fichier pour 3 lignes
@pytest.mark.parametrize("grid, expected", [
    (["..", ".."], 0),
    (["##", "##"], 1),
    ([".#.", "#.#", ".#."], 1),   # carré tourné à 45°
])
def test_solve_inline(grid, expected):
    assert solve(grid) == expected


def test_square_corners_sans_rotation():
    assert square_corners(0, 0, 1, 0) == ((0, 1), (1, 1), (1, 0))