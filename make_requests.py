"""Reads a list of problems and writes check-run requests of at most 50 annotations."""
import json
import pathlib
import sys

problems = json.load(open(sys.argv[1]))
out = pathlib.Path(sys.argv[2])
out.mkdir()
annotations = [
    {
        "path": p["path"],
        "start_line": p["line"],
        "end_line": p["line"],
        "annotation_level": "failure" if p["severity"] == "error" else "warning",
        "title": p["rule"],
        "message": p["message"],
    }
    for p in problems
]
output = {"title": f"{len(problems)} problems", "summary": f"{len(problems)} problems were sent."}
parts = [annotations[i : i + 50] for i in range(0, len(annotations), 50)] or [[]]
for number, part in enumerate(parts, 1):
    body = {"status": "in_progress", "output": {**output, "annotations": part}}
    if number == 1:
        body["name"] = "sample-check"
    if number == len(parts):
        body["status"] = "completed"
        body["conclusion"] = "failure" if problems else "success"
    (out / f"{number:03}.json").write_text(json.dumps(body))
