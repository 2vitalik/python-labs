"""🌱 → ☘️ and 📎 → 🌳 wherever the two emoji are the base coins (T414): the site's texts and comments, the catalog, the
ludopedia. The dictionaries themselves (catalog.js, taskline.py), site.js and the ludopedia scripts are edited by hand;
📎 as «a file» (lessons, ods) and 🌱 as grass or a game's state are not in the lists. Run from the repo root:
python3 .dev/grading/.t/T414--green-coins/swap.py [--write]"""
import sys
from pathlib import Path

LEAF, TREE = "☘️", "🌳"
CODE = """app/vue/src/taskTips.js app/vue/src/codeScan.js app/vue/src/grade.js app/vue/src/components/GameTotals.vue
app/vue/src/components/TaskCoinPick.vue app/vue/src/components/GradePace.vue app/vue/src/components/CodeScanSum.vue
app/api/grading.py app/api/pace.py app/api/scan/judge_prompt.py app/api/tests/smoke_grading.py app/api/tests/smoke_tiers.py
app/api/tests/smoke_moments.py app/api/tests/smoke_teacher_edit.py data/catalog/tasks.yaml""".split()
LUDO = [p for p in Path("data/ludopedia").rglob("*") if p.suffix in (".md", ".yaml") and p.is_file()]

write, files, hits = "--write" in sys.argv, 0, {"🌱": 0, "📎": 0}
for path in [Path(p) for p in CODE] + LUDO:
    text = path.read_text()
    if "🌱" not in text and "📎" not in text:
        continue
    files += 1
    for e in hits:
        hits[e] += text.count(e)
    if write:
        path.write_text(text.replace("🌱", LEAF).replace("📎", TREE))
print(f"{'замінено' if write else 'буде замінено'}: {files} файлів · 🌱 {hits['🌱']} · 📎 {hits['📎']}")
