import sys
from pathlib import Path

# Rend la solution de cette partie (et utils.py à la racine du repo) importables par les tests
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2]))
