"""Write the JSON cleanup program to /output/entry.txt.

The program itself is Node.js 22, standard library only: first record
per id wins, survivors sorted by ascending numeric id, fields preserved.
"""
import os

ENTRY = '// Keep the first record per id, then sort survivors by numeric id.\nlet data = "";\nprocess.stdin.setEncoding("utf8");\nprocess.stdin.on("data", (chunk) => { data += chunk; });\nprocess.stdin.on("end", () => {\n  const first = new Map();\n  for (const record of JSON.parse(data)) {\n    if (!first.has(record.id)) first.set(record.id, record);\n  }\n  const sorted = [...first.values()]\n    .sort((a, b) => (a.id > b.id) - (a.id < b.id));\n  process.stdout.write(JSON.stringify(sorted));\n});\n'

# the entry is the program text itself, judged on the code
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
