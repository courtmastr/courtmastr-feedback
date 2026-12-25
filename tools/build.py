"""Checks the test case tables and writes test-cases.csv, the results sheet testers import into Excel or Google Sheets."""
import csv, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
LOGINS = {"new user", "signed out", "scorekeeper PIN", "check-in PIN"} | set(re.findall(r"^\| `([a-z0-9-]+)` \|", (root / "TESTING.md").read_text(), re.M))
rows, seen, errors = [], set(), []
for path in sorted((root / "test-cases").glob("*.md")):
    area = section = ""
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.startswith("# "):
            area = line[2:].strip()
        elif line.startswith("## "):
            section = line[3:].strip()
        match = re.match(r"^\| ([A-Z]+-\d{2,3}) \|", line)
        if not match:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        where = f"{path.name}:{number}"
        if len(cells) != 5 or not all(cells):
            errors.append(f"{where} has {len(cells)} cells or a blank cell")
            continue
        case_id, priority, login, steps, expected = cells
        if case_id in seen:
            errors.append(f"{where} repeats {case_id}")
        seen.add(case_id)
        if priority not in {"P1", "P2", "P3"}:
            errors.append(f"{where} has priority {priority}")
        for name in re.split(r", then |, | and | or ", login.replace("`", "")):
            if name.strip() not in LOGINS:
                errors.append(f"{where} has unknown login '{name}'")
        plain = [re.sub(r"\s*<br>\s*", "\n", c).replace("`", "").replace("\\", "") for c in (steps, expected)]
        rows.append([case_id, priority, area, section, login.replace("`", ""), *plain, "", "", "", "", "", ""])
if errors:
    sys.exit("\n".join(errors))
with open(root / "test-cases.csv", "w", newline="", encoding="utf-8-sig") as out:
    writer = csv.writer(out)
    writer.writerow(["ID", "Priority", "Area", "Feature", "Login", "Steps", "What should happen", "Result (Pass, Fail, Blocked, Skipped)", "Bug link", "Tester", "Date", "Device and browser", "Notes"])
    writer.writerows(rows)
print(f"{len(rows)} test cases:", ", ".join(f"{p} {sum(r[1] == p for r in rows)}" for p in ("P1", "P2", "P3")))

# courtmastr-for-ai.md: every page of modules/ in one file, for people who ask an AI chat about the app.
def for_ai(path):
    text = path.read_text().split("\n---\n")[0]
    text = re.sub(r"^(!\[.*|Do you want to ask an AI chat.*)\n+", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\((?!http)[^)]+\)", r"\1", text)
    return re.sub(r"^#", "##", text, flags=re.M).strip()
modules = root / "modules"
pages = [modules / "README.md", *sorted(modules.glob("[0-9]*.md"))]
intro = "# CourtMastr: the full guide in one file\n\nThis file explains the CourtMastr badminton tournament app to a tester or an AI assistant. It describes what the app should do. If the answer is not in this file, say so and do not guess. It is made from the pages in the `modules` folder by `tools/build.py`. Do not edit it by hand."
(root / "courtmastr-for-ai.md").write_text("\n\n".join([intro, *map(for_ai, pages)]) + "\n")
print(f"courtmastr-for-ai.md: {len(pages)} pages")
