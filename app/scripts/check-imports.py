import os
import re

ROOT = os.path.abspath("src/content/docs")
bad = []
for dirpath, _, files in os.walk(ROOT):
    for name in files:
        if not name.endswith(".mdx"):
            continue
        path = os.path.join(dirpath, name)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for match in re.finditer(r"from '([^']*i18n/shared/[^']*)'", text):
            target = os.path.normpath(os.path.join(dirpath, match.group(1)))
            if not os.path.exists(target):
                bad.append((path.replace(ROOT, ""), match.group(1)))

print("BAD", len(bad))
for item in bad[:10]:
    print(item)
