import os
import re

HEADER_PATTERN = re.compile(r"^//\s*(Title|Category|Date|Description):\s*(.+)$", re.IGNORECASE)

def parse_kql_metadata(filepath):
    meta = {"title": os.path.basename(filepath), "category": "Hunting", "date": "", "description": ""}
    with open(filepath, "r", encoding="utf-8") as f:
        for _ in range(15):  # Read first 15 lines
            line = f.readline()
            if not line:
                break
            match = HEADER_PATTERN.match(line.strip())
            if match:
                key, val = match.group(1).lower(), match.group(2).strip()
                meta[key] = val
    return meta

rows = []
for root, _, files in os.walk("."):
    if ".git" in root:
        continue
    for file in sorted(files):
        if file.endswith(".kql"):
            full_path = os.path.join(root, file)
            rel_path = full_path.replace("\\", "/").lstrip("./")
            meta = parse_kql_metadata(full_path)
            rows.append(f"| {meta['date']} | {meta['category']} | **{meta['title']}** | {meta['description']} | [Query](./{rel_path}) |")

table = "| Date | Category | Title | Description | Link |\n| :--- | :--- | :--- | :--- | :--- |\n" + "\n".join(rows)

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

updated = re.sub(
    r"(<!-- KQL_TABLE_START -->).*?(<!-- KQL_TABLE_END -->)",
    f"\\1\n{table}\n\\2",
    content,
    flags=re.DOTALL,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(updated)
