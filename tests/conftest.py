import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent  # Go up 2 levels from current file
sys.path.insert(0, str(project_root))
