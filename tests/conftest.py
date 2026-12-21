# Put the project root on sys.path so tests can `import quizscript` and `import main`.
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
