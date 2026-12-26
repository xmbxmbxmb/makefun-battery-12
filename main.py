# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'At 12% I stopped being a phone and became a countdown with notifications, so yes, I chose violence and dimmed your whole life.'
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-battery-12.
# Revision alpha for makefun-battery-12.
# Revision beta for makefun-battery-12.
# Revision beta for makefun-battery-12.
