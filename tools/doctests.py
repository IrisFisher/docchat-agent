"""Run verbose doctests and return their output, including failures."""
import doctest
from pathlib import Path
from tools.safe import is_path_safe
import subprocess
import sys

def doctests(path):
    r"""Run doctests and return their result or a readable error.
    """
    if not is_path_safe(path):
        return 'Unsafe path'
    try:
        return(subprocess.run([sys.executable, "-m", "doctest", "--verbose", path], capture_output = True))
    except (OSError):
        return 'Cannot find file'