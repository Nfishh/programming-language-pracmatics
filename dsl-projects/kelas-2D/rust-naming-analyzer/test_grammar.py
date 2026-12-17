from pathlib import Path
from lark import Lark

ROOT = Path(__file__).parent
parser = Lark.open(str(ROOT / "grammar.lark"), parser="lalr")

passed = 0
failed = 0

for path in sorted((ROOT / "test_cases/valid").glob("*.rna")):
    try:
        parser.parse(path.read_text(encoding="utf-8"))
        print(f"PASS valid: {path.relative_to(ROOT)}")
        passed += 1
    except Exception as exc:
        print(f"FAIL valid: {path.relative_to(ROOT)}: {exc}")
        failed += 1

for path in sorted((ROOT / "test_cases/invalid/syntax").glob("*.rna")):
    try:
        parser.parse(path.read_text(encoding="utf-8"))
        print(f"FAIL syntax-invalid accepted: {path.relative_to(ROOT)}")
        failed += 1
    except Exception:
        print(f"PASS rejected syntax: {path.relative_to(ROOT)}")
        passed += 1

for path in sorted((ROOT / "test_cases/invalid/semantic").glob("*.rna")):
    try:
        parser.parse(path.read_text(encoding="utf-8"))
        print(f"PASS syntax valid (semantic test): {path.relative_to(ROOT)}")
        passed += 1
    except Exception as exc:
        print(f"FAIL semantic fixture should parse: {path.relative_to(ROOT)}: {exc}")
        failed += 1

print(f"\nSummary: {passed} passed, {failed} failed")
raise SystemExit(1 if failed else 0)
