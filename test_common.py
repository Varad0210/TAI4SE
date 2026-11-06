"""Unit tests for the FL logic. Run: python3 test_common.py

These exist because the scoring code is the one thing you cannot debug by
staring at a trajectory. If the diff parser is off by one, every number you
present is wrong and looks plausible.
"""

from common import (
    Location,
    parse_patch_locations,
    predictions_from_report,
    predictions_from_diff,
    score,
    norm_path,
    build_prompt,
)

PASS = FAIL = 0


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  ok   {name}")
    else:
        FAIL += 1
        print(f"  FAIL {name}")


# --------------------------------------------------------------------- diff
SIMPLE = """diff --git a/src/calc.py b/src/calc.py
--- a/src/calc.py
+++ b/src/calc.py
@@ -10,7 +10,7 @@ def divide(a, b):
     if b == 0:
         raise ValueError("no")
-    return a / b
+    return a // b
     # trailing
"""

MULTI = """--- a/pkg/one.py
+++ b/pkg/one.py
@@ -5,3 +5,4 @@
 x = 1
-y = 2
+y = 3
+z = 4
--- a/pkg/two.py
+++ b/pkg/two.py
@@ -100,2 +101,2 @@
-bad = True
+bad = False
"""

PURE_ADD = """--- a/m.py
+++ b/m.py
@@ -20,0 +21,2 @@
+def guard():
+    return None
"""

print("parse_patch_locations")
locs = parse_patch_locations(SIMPLE)
check("one file", len(locs) == 1 and locs[0].file == "src/calc.py")
# hunk starts at old line 10: ' if b==0'=10, ' raise'=11, '-return a/b'=12
check("pre-fix line 12", locs[0].start_line == 12 and locs[0].end_line == 12)

locs = parse_patch_locations(MULTI)
files = sorted(l.file for l in locs)
check("two files", files == ["pkg/one.py", "pkg/two.py"])
one = [l for l in locs if l.file == "pkg/one.py"][0]
check("one.py hits line 6", one.start_line <= 6 <= one.end_line)
two = [l for l in locs if l.file == "pkg/two.py"][0]
check("two.py hits line 100", two.start_line <= 100 <= two.end_line)

locs = parse_patch_locations(PURE_ADD)
check("pure addition produces a span", len(locs) == 1 and locs[0].file == "m.py")

check("empty patch -> no locations", parse_patch_locations("") == [])

# ---------------------------------------------------------------- norm_path
print("\nnorm_path")
check("strips a/", norm_path("a/src/x.py") == "src/x.py")
check("strips ./", norm_path("./src/x.py") == "src/x.py")
check("strips /testbed/", norm_path("/testbed/django/core/x.py") == "django/core/x.py")
check("leaves clean path", norm_path("src/x.py") == "src/x.py")

# ------------------------------------------------------------------- report
print("\npredictions_from_report")
good = '{"locations":[{"file":"src/calc.py","function":"divide","start_line":12,"end_line":12}],"reasoning":"x"}'
p, err = predictions_from_report(good)
check("clean json parses", err is None and len(p) == 1 and p[0].start_line == 12)

fenced = "Here you go:\n```json\n" + good + "\n```\n"
p, err = predictions_from_report(fenced)
check("markdown-fenced json parses", err is None and len(p) == 1)

prose = "I think the bug is here. " + good
p, err = predictions_from_report(prose)
check("leading prose tolerated", err is None and len(p) == 1)

p, err = predictions_from_report("{not json")
check("malformed -> invalid_json", err is not None and err.startswith("invalid_json"))

p, err = predictions_from_report(None)
check("absent -> missing", err == "missing")

p, err = predictions_from_report('{"locations": []}')
check("empty list -> empty_locations", err == "empty_locations")

p, err = predictions_from_report('{"locations":[{"file":"repo/src/a.py","start_line":5,"end_line":1}]}')
check("reversed line range fixed", p[0].start_line == 1 and p[0].end_line == 5)

# --------------------------------------------------------------------- diff pred
print("\npredictions_from_diff")
with_test = SIMPLE + """--- a/tests/test_calc.py
+++ b/tests/test_calc.py
@@ -1,2 +1,3 @@
 import calc
+def test_new(): pass
"""
p = predictions_from_diff(with_test)
check("test files excluded", [l.file for l in p] == ["src/calc.py"])
check("no diff -> empty", predictions_from_diff("") == [])

# -------------------------------------------------------------------- score
print("\nscore")
gold = [Location("src/calc.py", 12, 12)]

perfect = [Location("src/calc.py", 12, 12)]
s = score(gold, perfect)
check("perfect file_acc@1", s["file_acc@1"] is True)
check("perfect line_acc@1", s["line_acc@1"] is True)
check("perfect mrr 1.0", s["mrr_file"] == 1.0)

right_file_wrong_line = [Location("src/calc.py", 400, 410)]
s = score(gold, right_file_wrong_line)
check("right file counts", s["file_acc@1"] is True)
check("wrong line does not", s["line_acc@1"] is False)

near_miss = [Location("src/calc.py", 15, 16)]  # 3 lines off, tolerance 5
s = score(gold, near_miss)
check("within tolerance counts", s["line_acc@1"] is True)

ranked = [Location("other/z.py", 1, 5), Location("src/calc.py", 12, 12)]
s = score(gold, ranked)
check("rank 2: acc@1 false", s["file_acc@1"] is False)
check("rank 2: acc@3 true", s["file_acc@3"] is True)
check("rank 2: mrr 0.5", s["mrr_file"] == 0.5)

two_gold = [Location("a.py", 1, 5), Location("b.py", 10, 12)]
s = score(two_gold, [Location("a.py", 2, 3)])
check("partial: file_acc@1 true", s["file_acc@1"] is True)
check("partial: file_all@1 false", s["file_all@1"] is False)
s = score(two_gold, [Location("a.py", 2, 3), Location("b.py", 11, 11)])
check("both found: file_all@3 true", s["file_all@3"] is True)

s = score(gold, [])
check("no prediction scores zero", s["file_acc@1"] is False and s["mrr_file"] == 0.0)

print("\npaths_match")
from common import paths_match
check("exact", paths_match("a/b/c.py", "a/b/c.py"))
check("workspace-absolute vs relative",
      paths_match("/workspace/bug/pkg/agent.py", "pkg/agent.py"))
check("diff a/ prefix", paths_match("a/src/x.py", "src/x.py"))
check("different files do not match", not paths_match("src/a.py", "src/b.py"))
check("partial segment does not match", not paths_match("src/foo.py", "src/foofoo.py"))
check("same basename different dir does not match",
      not paths_match("one/util.py", "two/other/util.py"))

print("\nscore: repo-prefix robustness")
s2 = score([Location("sympy/core/mul.py", 120, 124)],
           [Location("sympy/core/mul.py", 121, 123)])
check("swebench-style path scores a hit", s2["file_acc@1"] and s2["line_acc@1"])
s2 = score([Location("pkg/agent.py", 88, 90)],
           [Location("/workspace/bug/pkg/agent.py", 88, 90)])
check("absolute container path scores a hit", s2["file_acc@1"] and s2["line_acc@1"])

# ------------------------------------------------------------------- prompt
print("\nbuild_prompt")
pr = build_prompt("/workspace/repo", "Something is broken", "/workspace/fault_report.json")
check("mentions report path", "/workspace/fault_report.json" in pr)
check("no repro section when absent", "reproduce the failure" not in pr)
pr = build_prompt("/w", "bug", "/w/r.json", repro_cmd="bash run_repro.sh", repro_output="Traceback...")
check("repro section present", "bash run_repro.sh" in pr and "Traceback" in pr)
pr = build_prompt("/w", "x" * 50000, "/w/r.json")
check("long report truncated", len(pr) < 20000 and "elided" in pr)

print(f"\n{PASS} passed, {FAIL} failed")
raise SystemExit(1 if FAIL else 0)
