"""Install the public manual before Harbor's keepalive command starts."""

import os
import sys
from pathlib import Path

from bridge import request

manual = request("/manual", timeout=30)["manual"]
Path("/opt/fle-api/manual.md").write_text(manual)
command = sys.argv[1:] or ["sleep", "infinity"]
os.execvp(command[0], command)
